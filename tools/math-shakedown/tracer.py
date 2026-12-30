"""Runs a texish engine and says where it drew every glyph and rule.

Cairo writes positions to a PDF in thousandths of an em and leaves out shifts smaller than three of them, so a
PDF is too coarse. The engine is run instead with the tracing library that comes with Cairo, which writes down
each call with its numbers as they are and the glyphs by their index in the font. A two-level macOS program does
not take a library put in front of another, so a copy of the program is pointed at libraries that hand on the
tracing calls first and Cairo's own after. Nothing is compiled: this is done by the linker."""

import base64
import hashlib
import os
import re
import shutil
import subprocess
import sys

CAIRO = "/opt/homebrew/opt/cairo/lib"
FREETYPE = "/opt/homebrew/opt/freetype/lib/libfreetype.6.dylib"

# The calls the tracer has not enough knowledge of the font for.
UNTRACED = ["_cairo_ft_font_face_create_for_ft_face", "_cairo_scaled_font_create"]


def _run(*command):
    done = subprocess.run(command, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if done.returncode != 0:
        sys.exit(f"{' '.join(command)}\n{done.stderr}")
    return done.stdout.strip()


def traced(engine, cache):
    """A copy of `engine` that traces, made once for each engine."""
    engine = os.path.realpath(engine)
    stat = os.stat(engine)
    library = os.stat(os.path.realpath(f"{CAIRO}/libcairo.2.dylib"))
    key = hashlib.sha1(f"{engine} {stat.st_size} {stat.st_mtime_ns} {library.st_mtime_ns}".encode()).hexdigest()
    home = os.path.join(cache, key[:12])
    program = os.path.join(home, os.path.basename(engine))
    if os.path.exists(os.path.join(home, "done")):
        return program
    os.makedirs(home, exist_ok=True)
    sdk = _run("xcrun", "--show-sdk-path")
    machine, system = _run("uname", "-m"), _run("sw_vers", "-productVersion").split(".")[0] + ".0"

    def link(name, *arguments):
        out = os.path.join(home, name)
        _run("xcrun", "ld", "-w", "-dylib", "-arch", machine, "-platform_version", "macos", system, system,
             "-syslibroot", sdk, "-lSystem", "-o", out, "-install_name", out, *arguments)
        _run("codesign", "-f", "-s", "-", out)
        return out

    names = os.path.join(home, "untraced.txt")
    with open(names, "w") as f:
        f.write("\n".join(UNTRACED) + "\n")
    direct = link("direct.dylib", f"{CAIRO}/libcairo.2.dylib", "-reexported_symbols_list", names)

    # The tracer looks for the real calls in the libraries it is linked to, of which this takes one's place.
    real = link("real.dylib", "-reexport_library", f"{CAIRO}/libcairo.2.dylib", "-reexport_library", FREETYPE,
                "-reexport_library", f"{sdk}/usr/lib/libz.1.tbd")
    tracer = os.path.join(home, "tracer.dylib")
    shutil.copyfile(f"{CAIRO}/cairo/libcairo-trace.dylib", tracer)
    _run("install_name_tool", "-id", tracer, "-change", "/usr/lib/libz.1.dylib", real, tracer)
    _run("codesign", "-f", "-s", "-", tracer)

    # named by its place beside the program, since there is no room in the program for a long name
    link("front.dylib", "-reexport_library", direct, "-reexport_library", tracer,
                 "-reexport_library", f"{CAIRO}/libcairo.2.dylib")

    shutil.copyfile(engine, program)
    os.chmod(program, 0o755)
    _run("install_name_tool", "-change", f"{CAIRO}/libcairo.2.dylib", "@loader_path/front.dylib", program)
    _run("codesign", "-f", "-s", "-", program)
    open(os.path.join(home, "done"), "w").close()
    return program


def run(program, home, source, trace, output, paper="60x12"):
    """Runs a traced engine; what it wrote to its error output, or None where all went well."""
    environment = dict(os.environ, TEXISHHOME=home, CAIRO_TRACE_LINE_INFO="0")
    descriptor = os.open(trace, os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
    environment["CAIRO_TRACE_FD"] = str(descriptor)
    done = subprocess.run([program, "-p", paper, "-o", output, source], env=environment,
                          capture_output=True, stdin=subprocess.DEVNULL, pass_fds=[descriptor])
    os.close(descriptor)
    if done.returncode == 0:
        return None
    return (done.stdout + done.stderr).decode("utf-8", "replace")


TOKEN = re.compile(rb"<~(?P<a85>[^~]*)~>|<(?P<hex>[0-9a-fA-F]*)>|(?P<number>-?[0-9.]+(?:e-?[0-9]+)?)|(?P<bracket>[\[\]])")
ESCAPE = re.compile(rb"\\([0-7]{3}|.)", re.S)
ESCAPED = {b"n": b"\n", b"r": b"\r", b"t": b"\t", b"b": b"\b", b"f": b"\f"}


def _text(raw):
    def one(m):
        e = m.group(1)
        return bytes([int(e, 8) & 255]) if len(e) == 3 else ESCAPED.get(e, e)
    return ESCAPE.sub(one, raw).decode("utf-8", "replace")


def _glyphs(array):
    """The runs of an array of glyphs: a place and the glyphs that stand one after another from it."""
    runs, numbers, depth = [], [], 0
    for token in TOKEN.finditer(array):
        kind = token.lastgroup
        value = token.group(kind)
        if kind == "bracket":
            depth += 1 if value == b"[" else -1
            if value == b"[" and depth == 2:
                runs.append((numbers[-2], numbers[-1], []))
        elif kind == "number":
            if depth == 2:
                runs[-1][2].append(int(value))
            else:
                numbers.append(float(value))
        else:
            data = base64.a85decode(value) if kind == "a85" else bytes.fromhex(value.decode())
            runs.append((numbers[-2], numbers[-1], list(data)))
    return runs


SHOW = re.compile(rb"^(?:\((?P<text>.*?)(?<!\\)\))?(?P<array>\[.*?\])(?:  \[ (?P<clusters>[0-9 ]*)\] //\w+ show-text-glyphs| show-glyphs)$", re.S)
WORDS = re.compile(rb"^(?P<x>\S+) (?P<y>\S+) m \((?P<text>.*)\) show-text$", re.S)
BOX = re.compile(rb"^(?:n )?(\S+) (\S+) (\S+) (\S+) rectangle$")
IGNORED = re.compile(rb"^(paint|save|restore|fill|n|/.*|null set-font-face|//\w+ set-fill-rule|1 1 scale)$")


def words_key(char, math, apart=False):
    """What stands for a glyph of the text font. The upright letters of the math font are the same as those of
    the text font, and a trace does not name its fonts, so it is the glyph the math font has for the character;
    where that has none, "t" and the character. The letters of a math font of another design are `apart` from them, and are
    never taken for one another."""
    return ("t", chr(char)) if apart else math.char_to_glyph.get(char, ("t", chr(char)))


def pages(trace, math, words, stand_in=None):
    """The pages of a trace: for each its items, in points, with y down as they were drawn.

    An item is ("g", key, x, y, size) or ("r", x, y, width, height). A `stand_in` is the font that has what `math` lacks,
    where that is of another design than `words`; the key of a glyph of it is "s" and its number."""
    with open(trace, "rb") as f:
        data = f.read()

    # each surface is a rendering of the whole document, and the last is the one kept
    data = data[data.rfind(b"  surface % "):]
    result, items, size, white, pending = [], [], 0.0, False, b""
    for line in data.split(b"\n"):
        line = pending + line
        pending = b""
        if line.startswith((b"(", b"[")) and not line.endswith((b"show-glyphs", b"show-text-glyphs")):
            pending = line + b"\n"
            continue
        if line in (b"show-page", b"exch show-page"):
            result.append(items)
            items = []
        elif line.endswith(b" set-font-size"):
            size = float(line.split()[0])
        elif line.endswith(b" set-source-rgba"):
            white = line.startswith(b"1 1 1 1")
        elif m := BOX.match(line):
            if not white:
                items.append(("r", *map(float, m.groups())))
        elif m := SHOW.match(line):
            text = _text(m["text"]) if m["text"] is not None else None
            runs = _glyphs(m["array"])
            flat = [g for run in runs for g in run[2]]
            # a form of a character for scripts is of the math font as the character is, and so is a larger form or a
            # piece of one, whatever its text, where the text font has no such glyph; and so is every form of a character
            # that the text font has not
            def is_math(c, g):
                larger = g in math.variant_of and g not in words.glyph_to_char
                alone = ord(c) in math.char_to_glyph and ord(c) not in words.char_to_glyph
                return larger or alone or math.char_to_glyph.get(ord(c)) in (g, math.base_of.get(g, g))
            def is_stand_in(c, g):
                return ord(c) not in words.char_to_glyph and ord(c) in stand_in.char_to_glyph
            is_words = text is not None and not all(map(is_math, text, flat))
            is_other = is_words and stand_in is not None and all(map(is_stand_in, text, flat))
            font = stand_in if is_other else words if is_words else math
            if is_other:
                keys = [("s", g) for g in flat]
            elif is_words:
                keys = [words_key(words.glyph_to_char.get(g, g), math, stand_in is not None) for g in flat]
            else:
                keys = flat
            i = 0
            for x, y, glyphs in runs:
                for g in glyphs:
                    items.append(("g", keys[i], x, y, size))
                    x += font.advance(g) * size
                    i += 1
        elif m := WORDS.match(line):
            x, y = float(m["x"]), float(m["y"])
            for c in _text(m["text"]):
                items.append(("g", words_key(ord(c), math, stand_in is not None), x, y, size))
                x += words.advance(words.char_to_glyph.get(ord(c), 0)) * size
        elif line.endswith((b" stroke", b"stroke", b" lineto", b" l", b" c", b" h", b"matrix", b"translate", b"transform")):
            items.append(("?", line.decode("latin-1")))
    return result

#!/usr/bin/env python3
"""Compares how texish sets texts in a face with how HarfBuzz does, glyph by glyph.

    compare.py --engine PATH --home DIR             every text in its faces
    compare.py ... --only 'hebrew.*ezra' --show     some of them, every difference listed
    compare.py ... --face ezra --rtl --word 'אָֽ'     one word, every glyph listed
    compare.py --self-test ...                      that a glyph moved or changed is seen

README.md says what is measured and how."""

import argparse
import collections
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "math-shakedown"))
import tracer  # noqa: E402
from fonts import Font  # noqa: E402

# A text, the name of a face for a document, its file, and whether it is read from the right.
JOBS = [
    ("hebrew-genesis-1", "ezra", "EzraSIL/SILEOT.ttf", True),
    ("hebrew-genesis-1", "hebrew", "NotoSerifHebrew/NotoSerifHebrew-Regular.ttf", True),
    ("arabic-genesis-1", "arabic", "NotoNaskhArabic/NotoNaskhArabic-Regular.ttf", True),
    ("arabic-genesis-1", "amiri", "Amiri/Amiri-Regular.ttf", True),
    ("greek-genesis-1", "gentium", "GentiumPlus-6.200/GentiumPlus-Regular.ttf", False),
    ("greek-genesis-1", "ebgaramond", "EB_Garamond/static/EBGaramond-Regular.ttf", False),
    ("greek-genesis-1", "noto", "NotoSerif/NotoSerif-Regular.ttf", False),
    ("devanagari-hindi", "devanagari", "NotoSerifDevanagari/NotoSerifDevanagari-Regular.ttf", False),
    ("devanagari-marathi", "devanagari", "NotoSerifDevanagari/NotoSerifDevanagari-Regular.ttf", False),
    ("devanagari-sanskrit", "devanagari", "NotoSerifDevanagari/NotoSerifDevanagari-Regular.ttf", False),
    ("bengali", "bengali", "NotoSerifBengali/NotoSerifBengali-Regular.ttf", False),
    ("gujarati", "gujarati", "NotoSerifGujarati/NotoSerifGujarati-Regular.ttf", False),
    ("gurmukhi", "gurmukhi", "NotoSerifGurmukhi/NotoSerifGurmukhi-Regular.ttf", False),
    ("kannada", "kannada", "NotoSerifKannada/NotoSerifKannada-Regular.ttf", False),
    ("telugu", "telugu", "NotoSerifTelugu/NotoSerifTelugu-Regular.ttf", False),
    ("tamil", "tamil", "NotoSerifTamil/NotoSerifTamil-Regular.ttf", False),
]
SIZE = 100
# What a document would read as something else than itself.
SPECIAL = set("\\{}$%#&~^_")
Set = collections.namedtuple("Set", "glyphs width")


def words_of(text):
    """The words of a text and how often each is in it, in the order they are met."""
    with open(os.path.join(HERE, "texts", text + ".txt"), encoding="utf-8") as f:
        return collections.Counter(f.read().split())


def with_harfbuzz(words, file, rtl, folder):
    """The glyphs of each word: (glyph, x, y), y up, from its left edge, in units of the font."""
    path = os.path.join(folder, "words.txt")
    with open(path, "w", encoding="utf-8") as f:
        # hyphens side by side are a dash in a document
        f.write("\n".join(w.replace("---", "\u2014").replace("--", "\u2013") for w in words) + "\n")
    done = subprocess.run(
        ["hb-shape", f"--text-file={path}", "--output-format=json", "--no-glyph-names", "--language=und",
         f"--direction={'rtl' if rtl else 'ltr'}", file], capture_output=True, text=True)
    lines = done.stdout.strip().split("\n")
    if done.returncode or len(lines) != len(words):
        sys.exit(f"hb-shape failed on {file}: {done.stderr}")
    result = []
    for line in lines:
        pen, glyphs = 0, []
        for g in json.loads(line):
            glyphs.append((g["g"], float(pen + g.get("dx", 0)), float(g.get("dy", 0))))
            pen += g["ax"]
        result.append(Set(glyphs, float(pen)))
    return result


def drawn(trace, font):
    """The pages of a trace: the glyphs and the upright bars of each, in points, y down."""
    with open(trace, "rb") as f:
        data = f.read()
    # each surface is a rendering of the whole document, and the last is the one kept
    data = data[data.rfind(b"  surface % "):]
    result, glyphs, bars, size, pending = [], [], [], 0.0, b""
    for line in data.split(b"\n"):
        line = pending + line
        pending = b""
        if line.startswith((b"(", b"[")) and not line.endswith((b"show-glyphs", b"show-text-glyphs")):
            pending = line + b"\n"
        elif line in (b"show-page", b"exch show-page"):
            result.append((glyphs, bars))
            glyphs, bars = [], []
        elif line.endswith(b" set-font-size"):
            size = float(line.split()[0])
        elif m := tracer.BOX.match(line):
            bars.append(tuple(map(float, m.groups())))
        elif m := tracer.SHOW.match(line):
            for x, y, run in tracer._glyphs(m["array"]):
                for g in run:
                    glyphs.append((g, x, y))
                    x += font.advance(g) * size
        elif line.endswith(b" show-text"):
            sys.exit("the trace has text in a font that is not the one compared")
    return result


def with_texish(words, face, font, rtl, folder, engine, home):
    """As with_harfbuzz. A word stands on a page of its own between two bars, which say where it begins and ends."""
    source, trace = os.path.join(folder, "words.texish"), os.path.join(folder, "words.trace")
    bar = r"\vrule[width=1, height=9, depth=0]"
    with open(source, "w", encoding="utf-8") as f:
        f.write(f"\\setmainfont{{{face}}}\\fontsize{{{SIZE}}}\n")
        for word in words:
            inside = f"\\rtl\\hbox[order=line]{{{word}}}" if rtl else f"\\hbox{{{word}}}"
            f.write(f"\\noindent\\hbox{{{bar}{{{inside}}}{bar}}}\\vfill\\newpage\n")
    error = tracer.run(engine, home, source, trace, os.path.join(folder, "words.pdf"))
    if error is not None:
        sys.exit(f"{engine} failed:\n{error}")
    pages = [page for page in drawn(trace, font) if page[1]]
    if len(pages) != len(words):
        sys.exit(f"{engine} made {len(pages)} pages of {len(words)} words")
    result = []
    for glyphs, bars in pages:
        left, right = min(bars), max(bars)
        start, foot = left[0] + left[2], left[1] + left[3]
        scale = font.units / SIZE
        result.append(Set([(g, (x - start) * scale, (foot - y) * scale) for g, x, y in glyphs],
                          (right[0] - start) * scale))
    return result


def differences(ours, theirs, blank, tolerance):
    """What differs in a word: a list of (glyph, what). The glyphs of one number are paired from the left."""
    def groups(items):
        found = collections.defaultdict(list)
        for g, x, y in items:
            if g not in blank:
                found[g].append((x, y))
        return found

    a, b, result = groups(ours.glyphs), groups(theirs.glyphs), []
    for g in sorted(set(a) | set(b)):
        mine, its = sorted(a[g]), sorted(b[g])
        for (x, y), (u, v) in zip(mine, its):
            if abs(x - u) > tolerance or abs(y - v) > tolerance:
                result.append((g, f"{x - u:+.0f},{y - v:+.0f}"))
        result += [(g, "extra")] * (len(mine) - len(its)) + [(g, "missing")] * (len(its) - len(mine))
    if abs(ours.width - theirs.width) > tolerance:
        result.append((None, f"width {ours.width - theirs.width:+.0f}"))
    return result


def listed(word, font):
    return "  ".join(f"{font.describe(g)} {x:.0f},{y:.0f}" for g, x, y in sorted(word.glyphs, key=lambda i: i[1])) \
        + f"  | {word.width:.0f}"


def main():
    options = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    options.add_argument("--engine", required=True, help="a built texish")
    options.add_argument("--home", required=True, help="the folder with its fonts and packages")
    options.add_argument("--only", help="only those whose text and face match this expression")
    options.add_argument("--show", action="store_true", help="list each word that differs")
    options.add_argument("--face", help="the name of a face, for --word")
    options.add_argument("--rtl", action="store_true", help="the word is read from the right")
    options.add_argument("--word", action="append", help="set this and not the texts")
    options.add_argument("--tolerance", type=float, default=0.6, help="in units of the font (0.6)")
    options.add_argument("--self-test", action="store_true")
    options.add_argument("--cache", default=os.path.expanduser("~/Library/Caches/texish-shakedown"))
    given = options.parse_args()

    engine = tracer.traced(given.engine, given.cache)
    fonts = os.path.join(given.home, "fonts")
    jobs = [(t, f, os.path.join(fonts, file), r) for t, f, file, r in JOBS]
    if given.word:
        file = next(file for _, face, file, _ in jobs if face == given.face)
        jobs = [(None, given.face, file, given.rtl)]
    failed = False
    print(f"{'text':22} {'face':11} {'words':>6} {'glyphs':>7} {'differ':>7}  words that differ")
    for text, face, file, rtl in jobs:
        if text and given.only and not re.search(given.only, f"{text} {face}"):
            continue
        count = collections.Counter(given.word) if given.word else words_of(text)
        words = [w for w in count if not SPECIAL & set(w)]
        font = Font(file)
        # what draws nothing may be left out or put in: spaces, joiners and marks of direction
        blank = {font.char_to_glyph.get(c) for c in (0x20, 0xA0, 0x34F, 0x200B, 0x200C, 0x200D, 0x200E, 0x200F)}
        with tempfile.TemporaryDirectory() as folder:
            theirs = with_harfbuzz(words, file, rtl, folder)
            ours = with_texish(words, face, font, rtl, folder, engine, given.home)
        if given.self_test:
            word = next(w for w in ours if w.glyphs)
            g, x, y = word.glyphs[0]
            word.glyphs[0] = (g, x + 1.0, y)
            other = next(w for w in reversed(ours) if w.glyphs)
            other.glyphs[-1] = (other.glyphs[-1][0] + 1, *other.glyphs[-1][1:])
        glyphs = wrong = bad = 0
        kinds = collections.Counter()
        for word, mine, its in zip(words, ours, theirs):
            glyphs += count[word] * sum(1 for g in its.glyphs if g[0] not in blank)
            found = differences(mine, its, blank, given.tolerance)
            wrong += count[word] * sum(1 for g, _ in found if g is not None)
            bad += count[word] if found else 0
            if found:
                kinds.update({(font.describe(g) if g is not None else "", what): count[word] for g, what in found})
            if found and given.show or given.word:
                print(f"\n{word}  {' '.join(f'U+{ord(c):04X}' for c in word)}")
                print("  texish    " + listed(mine, font))
                print("  HarfBuzz  " + listed(its, font))
                print("  " + ("; ".join(f"{font.describe(g) if g is not None else ''} {w}" for g, w in found) or "same"))
        print(f"{text or '':22} {face:11} {sum(count[w] for w in words):6} {glyphs:7} {wrong:7}  {bad}")
        if given.show:
            for (g, what), n in kinds.most_common(12):
                print(f"    {n:4}  {g} {what}")
        failed = failed or bad > 0
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

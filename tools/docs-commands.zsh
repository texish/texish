#!/bin/zsh
# Compares the commands and settings that the engine knows with the pages of docs/reference.
#
#   tools/docs-commands.zsh [--write] <engine>
#
# What the engine knows is asked of the engine: every word between quotes in its source is tried as a command, and those
# that mean something there are its commands. The symbols of formulas are those of texish/math/symbols.avin, and the settings
# those of texish/engine/parameters.avin and texish/typeset/known_variables.avin.
#
# Each command has to be on a page of docs/reference as `\name`, and each setting by its name, in a piece of code. What is
# not is printed, and so is a name that stands in docs/reference/commands.md and is known no more. That page is the list of
# all of them with the page that has each, which --write makes anew. Exit status: 0 nothing missing, 1 something, 2 usage.
exec python3 - "${0:A:h:h}" "$@" <<'END'
import glob, os, re, subprocess, sys, tempfile

repo, args = sys.argv[1], sys.argv[2:]
write = args[:1] == ["--write"]
if write: args = args[1:]
if len(args) != 1:
    print("usage: tools/docs-commands.zsh [--write] <engine>", file=sys.stderr); sys.exit(2)
engine, reference = os.path.abspath(args[0]), os.path.join(repo, "docs", "reference")
def read(*parts): return open(os.path.join(repo, *parts), encoding="utf-8").read()

# the commands
tried = set("'`^\"=.~,:;!/@|-+*<>()[]&%$#_{}")
for file in glob.glob(repo + "/texish/**/*.avin", recursive=True):
    for quoted in re.findall(r'"((?:[^"\\\n]|\\.)*)"', open(file, encoding="utf-8").read()):
        tried.update(re.findall(r"[A-Za-z]+", quoted))
# some names are put together in the source, as `hfil` and `vfil`, `bigl`, `overbrace`
words = [word for word in tried if word.isalpha()]
tried |= {part + word for word in words for part in "hv"} | {word + part for word in words for part in ("l", "r", "m", "brace", "set")}
ordered = sorted(tried)
source = "".join(f"\\ifx\\{name}\\notacommandatall\\else\\message{{KNOWN {i}}}\\fi\n" for i, name in enumerate(ordered))
with tempfile.TemporaryDirectory() as place:
    with open(place + "/names.texish", "w") as file: file.write(source + "x\n")
    done = subprocess.run([engine, "-o", "names.pdf", "names.texish"], cwd=place, stdin=subprocess.DEVNULL, capture_output=True, text=True)
if done.returncode:
    print(done.stdout + done.stderr, file=sys.stderr); sys.exit(2)
commands = [ordered[int(i)] for i in re.findall(r"KNOWN (\d+)", done.stdout + done.stderr)]

# the symbols of formulas
text = read("texish", "math", "symbols.avin")
def table(name): return re.search(r"^(?:private )?val %s: .*?\{\n(.*?)\n\}" % name, text, re.S | re.M)[1]
symbols = {name for group in ("ordinary", "binary", "relations", "largeOperators", "openers", "closers", "dots", "punctuation", "spaced")
           for name in re.findall(r'^  "([^"]+)":', table(group), re.M)}
symbols |= {name for group in ("sideOperators", "limitOperators") for name in re.findall(r'"([^"]+)"', table(group))}
symbols |= set(re.findall(r'name == "(\w+)" then Some\(BinaryName', text))
spaces = set(re.findall(r'^  "([^"]+)":', table("narrowSpaces"), re.M))

# the settings
parameters = re.findall(r'(?:Number|Glue)Param\("(\w+)"\)', read("texish", "engine", "parameters.avin"))
known = read("texish", "typeset", "known_variables.avin")
def listed(name): return dict(re.findall(r'^  "(\w+)": (\w+)', re.search(r"val %s: .*?\{\n(.*?)\n\}" % name, known, re.S)[1], re.M))
kinds = listed("settings") | {p + n: kind for p in ("code", "verbatim") for n, kind in listed("listingSettings").items()}
settings = set(parameters) | set(kinds)
# those that are run, which are defined and not set
macros = {name for name in settings if kinds.get(name) == "TakesMacro"}

# the pages, with nothing left of each but its code
pages = {}
for page in sorted(glob.glob(reference + "/*.md")):
    if os.path.basename(page) in ("README.md", "commands.md"): continue
    whole = open(page, encoding="utf-8").read()
    fenced = "\n".join(re.findall(r"^```.*?^```", whole, re.S | re.M))
    rest = re.sub(r"^```.*?^```", "", whole, flags=re.S | re.M)
    # the first column of a table explains what its code begins with, but for `\set hsize {…}`, which explains the setting,
    # and `\begin{code}`, which explains the environment, where `\begin{name}` explains `\begin`. A `|` in a table is `\|`
    first = "\n".join(code.replace("\\|", "|") for cell in re.findall(r"^\| ((?:[^|\\]|\\.)*) \|", rest, re.M) for code in re.findall(r"`([^`\n]+)`", cell)
                      if not ((held := re.match(r"\\\w+ ([a-z]+)", code)) and held[1] in settings)
                      and not re.match(r"\\(?:begin|end)\{(?!name\})", code))
    # what a table or a sentence says of a name counts before an example in which it stands
    pages[os.path.basename(page)] = (first, "\n".join(a or b for a, b in re.findall(r"``(.+?)``|`([^`\n]+)`", rest)).replace("\\|", "|"), fenced)

def page_of(name, is_command):
    end = r"(?![A-Za-z@])"
    pattern = (r"\\" + re.escape(name) + (end if name[0].isalpha() else "")) if is_command else r"(?<![A-Za-z@\\])" + name + end
    # best is a page whose table has the command alone, then one whose table begins with it, then one that names it
    for part, found in ((0, "^" + pattern + "$"), (0, "^" + pattern), (1, pattern), (2, pattern)):
        # a sign is on the page of signs, though the page of formulas has it in an example
        # and the pages of the language and of projects only use the commands that others explain
        last = "formulas.md" if name in symbols else None
        for page, code in sorted(pages.items(), key=lambda item: (item[0] in ("language.md", "projects.md"), item[0] == last, item[0] == "symbols.md", item[0])):
            if re.search(found, code[part], re.M): return page
    return None

rows, missing = [], []
for name in sorted(set(commands) | symbols | spaces, key=lambda n: (n[0].isalpha(), n.lower(), n)):
    page = page_of(name, True)
    if page: rows.append((f"`\\{name}`" if name != "`" else "`` \\` ``", page))
    elif name not in settings: missing.append(f"\\{name}")
settled, defined = [], []
for name in sorted(settings):
    page = page_of(name, False) or name in macros and page_of(name, True)
    if not page: missing.append(name)
    elif name in macros: defined.append((f"`\\{name}`", page))
    else: settled.append((f"`{name}`", page))

def lists(rows):
    groups = {}
    for shown, page in rows:
        letter = re.search(r"[A-Za-z]", shown)
        groups.setdefault(letter[0].upper() if letter else "Signs", []).append(f"[{shown}]({page})")
    return "\n\n".join(f"**{letter}** " + " · ".join(links) for letter, links in groups.items())
made = f"""# Every command and setting

All that the engine itself knows, each with the page that says what it does. This page is made by `tools/docs-commands.zsh`.
The commands of the packages, as `\\section` and `\\plot`, are on [their pages](README.md#packages).

## Commands

{lists(rows)}

## Settings

These are variables, given a value with `\\set name {{…}}`. Each takes one kind of value, a length, a color, a typeface, and
setting it to anything else is an error.

{lists(settled)}

## Settings that are macros

These hold what is run at their place, and are defined: `\\def headline {{…}}`. To `\\set` one is an error.

{lists(defined)}
"""
index = os.path.join(reference, "commands.md")
for name in missing: print(f"on no page: {name}")
if write: open(index, "w", encoding="utf-8").write(made)
elif not os.path.exists(index) or open(index, encoding="utf-8").read() != made:
    missing.append(""); print("docs/reference/commands.md is not as --write makes it")
print(f"{len(commands)} commands, {len(symbols | spaces)} symbols, {len(settings)} settings")
sys.exit(1 if missing else 0)
END

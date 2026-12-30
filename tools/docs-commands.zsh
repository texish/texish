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
# not is printed, and so is a name that stands in docs/reference/commands.md and is known no more. The names under `former`
# are known, and have another name on the pages: they are in no list. That page is the list of
# all of them with the page that has each, which --write makes anew.
#
# A package that packages/texish.hocon names has its page in its own repository, README.md, and every link to it in docs/ is to
# the version named there. --write corrects them, and a link that is not so is told of. docs/reference/packages/README.md has to
# list every package. The commands of the packages are those that a package defines and its page has; the packages with
# repositories of their own are read through the links in packages/. A page in one of those repositories that leads to texish's
# page of a package that has a repository since is told of too, and --write corrects it there. Exit status: 0 nothing missing, 1 something, 2 usage.
exec python3 - "${0:A:h:h}" "$@" <<'END'
import glob, os, re, subprocess, sys, tempfile

repo, args = sys.argv[1], sys.argv[2:]
write = args[:1] == ["--write"]
if write: args = args[1:]
if len(args) != 1:
    print("usage: tools/docs-commands.zsh [--write] <engine>", file=sys.stderr); sys.exit(2)
engine, reference = os.path.abspath(args[0]), os.path.join(repo, "docs", "reference")
def read(*parts): return open(os.path.join(repo, *parts), encoding="utf-8").read()

# what a page says by another name
former = set("""
    addcontentsline addtohook bold breakaddress columns def downcase eject emshape font fontfeatures foreign gdef hskip image include italic
    italiccorrection landscape language loadfont message mono pdfinfo sans serif sfdefault slanted smallcaps softhyphen
    thelanguage ttdefault typeface upcase use usehook usename verbatimfile vskip
""".split())
formerSettings = set("codefeatures codefont footnoteno monofont monoscale pageno raggedbottom verbatimfeatures verbatimfont".split())

# the commands
tried = set("'`^\"=.~,:;!/@|-+*<>()[]&%$#_{}")
for file in glob.glob(repo + "/texish/**/*.avin", recursive=True):
    for quoted in re.findall(r'"((?:[^"\\\n]|\\.)*)"', open(file, encoding="utf-8").read()):
        tried.update(re.findall(r"[A-Za-z]+", quoted))
# some names are put together in the source, as `hfil` and `vfil`, `bigl`, `overbrace`
words = [word for word in tried if word.isalpha()]
tried |= {part + word for word in words for part in "hv"} | {word + part for word in words for part in ("l", "r", "m", "brace", "set")}
ordered = sorted(tried)
source = "".join(f"\\ifx\\{name}\\notacommandatall\\else\\typeout{{KNOWN {i}}}\\fi\n" for i, name in enumerate(ordered))
with tempfile.TemporaryDirectory() as place:
    with open(place + "/names.texish", "w") as file: file.write(source + "x\n")
    done = subprocess.run([engine, "-o", "names.pdf", "names.texish"], cwd=place, stdin=subprocess.DEVNULL, capture_output=True, text=True)
if done.returncode:
    print(done.stdout + done.stderr, file=sys.stderr); sys.exit(2)
commands = [ordered[int(i)] for i in re.findall(r"KNOWN (\d+)", done.stdout + done.stderr)]
commands = [name for name in commands if name not in former]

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
settings = (set(parameters) | set(kinds)) - formerSettings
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
    # and `\begin{code}`, which explains the environment, where `\begin{name}` explains `\begin`
    first = "\n".join(code for cell in re.findall(r"^\| ((?:[^|\\]|\\.)*) \|", rest, re.M) for code in re.findall(r"`([^`\n]+)`", cell)
                      if not ((held := re.match(r"\\\w+ ([a-z]+)", code)) and held[1] in settings)
                      and not re.match(r"\\(?:begin|end)\{(?!name\})", code)).replace("\\|", "|")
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
    elif name not in settings | formerSettings: missing.append(f"\\{name}")
settled, defined = [], []
for name in sorted(settings):
    page = name in macros and page_of(name, True) or page_of(name, False)
    if not page: missing.append(name)
    elif name in macros: defined.append((f"`\\{name}`", page))
    else: settled.append((f"`{name}`", page))

# the packages, and the links to their pages
apart = dict(re.findall(r'^  ([a-z][\w-]*) = "([^"]+)"', read("packages", "texish.hocon").split("packages {", 1)[1], re.M))
packages = sorted(os.path.basename(file)[:-7] for file in os.listdir(os.path.join(repo, "packages")) if file.endswith(".texish"))
inside = os.path.join(reference, "packages")
def address(name, folder):
    """The link to the page of a package, from a page in `folder`."""
    if name in apart: return f"https://github.com/texish/{name}/blob/v{apart[name]}/README.md"
    return os.path.relpath(os.path.join(inside, name + ".md"), folder)
def linked(text, folder):
    """The text of a page with the links to packages as they have to be."""
    def right(m):
        away = re.fullmatch(r"https://github\.com/texish/([\w-]+)/blob/v[\d.]+/README\.md", m[1])
        place = os.path.normpath(os.path.join(folder, m[1]))
        name = away[1] if away else os.path.basename(place)[:-3] if os.path.dirname(place) == inside else None
        return f"]({address(name, folder)}{m[2] or ''})" if name in packages else m[0]
    return re.sub(r"\]\(([^)#\s]+\.md)(#[^)\s]*)?\)", right, text)
for page in sorted(glob.glob(repo + "/docs/**/*.md", recursive=True)):
    if os.path.basename(page) in ("decisions.md", "commands.md"): continue
    text = open(page, encoding="utf-8").read()
    now = linked(text, os.path.dirname(page))
    if now == text: continue
    if write: open(page, "w", encoding="utf-8").write(now)
    else: missing.append(""); print(f"{os.path.relpath(page, repo)}: a link to a package is not to its page; --write corrects it")
# and the pages in the repositories themselves, which are written before the packages that they lead to have moved
for link in sorted(glob.glob(repo + "/packages/*.texish")):
    page = os.path.join(os.path.dirname(os.path.realpath(link)), "README.md")
    if not os.path.islink(link) or not os.path.isfile(page): continue
    text = open(page, encoding="utf-8").read()
    now = re.sub(r"\]\(https://github\.com/texish/texish/blob/v[\d.]+/docs/reference/packages/([\w-]+)\.md(#[^)\s]*)?\)",
        lambda m: f"]({address(m[1], '')}{m[2] or ''})" if m[1] in apart else m[0], text)
    now = linked(now, os.path.dirname(page))
    if now == text: continue
    if write: open(page, "w", encoding="utf-8").write(now)
    else: missing.append(""); print(f"{os.path.relpath(page, repo)}: a link to a package is not to its page; --write corrects it")
listed = set(re.findall(r"^\| [^|]*\| \[`([\w-]+)`\]", read("docs", "reference", "packages", "README.md"), re.M))
for name in packages:
    if name not in listed: missing.append(name); print(f"not in docs/reference/packages/README.md: {name}")
for name in sorted(listed - set(packages)): missing.append(name); print(f"in docs/reference/packages/README.md, and no package: {name}")

ofpackages = []
for name in packages:
    file = os.path.join(repo, "packages", name + ".texish")
    page = os.path.join(os.path.dirname(os.path.realpath(file)), "README.md") if name in apart else os.path.join(inside, name + ".md")
    if not (os.path.exists(file) and os.path.exists(page)):
        print(f"{name} has a repository of its own, which is not beside this one: git clone https://github.com/texish/{name}", file=sys.stderr); sys.exit(2)
    told = open(page, encoding="utf-8").read()
    code = "\n".join(re.findall(r"^```.*?^```|`[^`\n]+`", told, re.S | re.M))
    own = re.findall(r"^\\(?:def |(?:new|renew|provide)command\{\\|newenvironment\{)([a-z]+)\b", open(file, encoding="utf-8").read(), re.M)
    ofpackages.append((name, [c for c in sorted(set(own)) if re.search(r"\\(?:begin\{)?" + c + r"(?![A-Za-z@])", code)]))

def lists(rows):
    groups = {}
    for shown, page in rows:
        letter = re.search(r"[A-Za-z]", shown)
        groups.setdefault(letter[0].upper() if letter else "Signs", []).append(f"[{shown}]({page})")
    return "\n\n".join(f"**{letter}** " + " · ".join(links) for letter, links in groups.items())
made = f"""# Every command and setting

All that the engine itself knows, each with the page that says what it does. This page is made by `tools/docs-commands.zsh`.
Those of [the packages](#commands-of-the-packages) are at the end.

## Commands

{lists(rows)}

## Settings

These are variables, given a value with `\\set name {{…}}`. Each takes one kind of value, a length, a color, a word, and
setting it to anything else is an error.

{lists(settled)}

## Settings that are macros

These hold what is run at their place, and are replaced: `\\renewcommand{{\\headline}}{{…}}`. To `\\set` one is an error.

{lists(defined)}

## Commands of the packages

What each [package](packages/README.md) defines, on its page. An environment, as `theorem`, is written `\\begin{{theorem}}`.

{chr(10).join(f"**[{name}]({address(name, reference)})** " + " · ".join(f"`{chr(92)}{c}`" for c in found) + chr(10) for name, found in ofpackages if found).rstrip()}
"""
index = os.path.join(reference, "commands.md")
for name in filter(None, missing): print(f"on no page: {name}")
if write: open(index, "w", encoding="utf-8").write(made)
elif not os.path.exists(index) or open(index, encoding="utf-8").read() != made:
    missing.append(""); print("docs/reference/commands.md is not as --write makes it")
print(f"{len(commands)} commands, {len(symbols | spaces)} symbols, {len(settings)} settings")
sys.exit(1 if missing else 0)
END

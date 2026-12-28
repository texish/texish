#!/bin/zsh
# Moves a package out of texish's repository into one of its own, with its history, its page and its tests.
#
#   tools/move-package.zsh [--dry-run] <name> <directory> [<file>=<new name>...]
#
# `tools/move-package.zsh chess ../chess tests/packages/symbols/chess_boards.avin=boards` makes the repository `../chess`,
# whose folder must not be there, on its branch `dev`:
#
#   chess.texish     packages/chess.texish
#   README.md        docs/reference/packages/chess.md, with how the package is added to a project
#   texish.hocon     its manifest, version 1.0.0, with the packages of repositories of their own that it uses
#   LICENSE          texish's
#   tests/           an avin package: its manifest, and the test files named, `tests/chess/boards.avin`. Their imports of what
#                    texish.testing has are written anew; what they use of texish's own tests besides is told of
#   examples/        copies of what the examples of the page read: `docs/reference/files/stations.csv=examples/stations.csv`.
#                    A file that is not of tests/ is copied so, and texish keeps its own
#
# The commits are those of texish that changed one of these files. They are taken from HEAD, so commit first. In texish the
# files are removed, `packages/chess.texish` becomes a link to the repository beside texish's, `packages/texish.hocon` names
# the package, and docs/test-ledger.tsv has the tests by their new names. Nothing of it is committed.
#
# --dry-run makes the repository, leaves texish as it is, and says what would be done there. Either way it names what is left
# to be done by hand: other files that speak of the package.
exec python3 - "${0:A:h:h}" "$@" <<'END_OF_PROGRAM'
import os, re, subprocess, sys

repo, args = sys.argv[1], sys.argv[2:]
dry = args[:1] == ["--dry-run"]
if dry: args = args[1:]
if len(args) < 2 or not all("=" in a for a in args[2:]):
    print("usage: tools/move-package.zsh [--dry-run] <name> <directory> [<file>=<new name>...]", file=sys.stderr); sys.exit(2)
name, target = args[0], os.path.abspath(args[1])
named = [a.split("=", 1) for a in args[2:]]
tests, copied = [n for n in named if n[0].startswith("tests/")], [n for n in named if not n[0].startswith("tests/")]
source, page = f"packages/{name}.texish", f"docs/reference/packages/{name}.md"
def path(*parts): return os.path.join(repo, *parts)
def read(file): return open(file, encoding="utf-8").read()
def write(file, text):
    os.makedirs(os.path.dirname(file), exist_ok=True)
    open(file, "w", encoding="utf-8").write(text)
def run(*command, **more): return subprocess.run(command, check=True, text=True, capture_output=True, **more).stdout
def stop(why): print(f"move-package: {why}", file=sys.stderr); sys.exit(1)

for file in [source, page, *(old for old, _ in named)]:
    if not os.path.isfile(path(file)) or os.path.islink(path(file)): stop(f"there is no {file} to move")
if os.path.lexists(target): stop(f"{target} is there already")
if run("git", "-C", repo, "status", "--porcelain"): stop("there are changes that are not committed")
if not re.search(rf"^\| .*\[`{name}`\]", read(path("docs/reference/packages/README.md")), re.M):
    stop(f"no list of the packages says what {name} is")

# ---- the repository
moved = [(source, f"{name}.texish"), (page, "README.md")] + [(old, f"tests/{name}/{new}.avin") for old, new in tests]
run("git", "clone", "-q", "--no-local", "--no-tags", "--single-branch", repo, target)
filters = [part for old, new in moved for part in ("--path", old, "--path-rename", f"{old}:{new}")]
run("git", "-C", target, "filter-repo", "--quiet", "--force", *filters)
branch = run("git", "-C", target, "branch", "--show-current").strip()
if branch != "dev": run("git", "-C", target, "branch", "-m", "dev")

def field(manifest, key): return re.search(rf'^\s*{key} = "([^"]+)"', read(path(manifest)), re.M)[1]
version, avin = field("avin.hocon", "version"), field("avin.hocon", "avin")
listed = path("packages", "texish.hocon")
apart = dict(re.findall(r'^\s*([a-z][\w-]*) = "([^"]+)"', read(listed).split("packages {", 1)[1], re.M))
text = read(path(source))
code = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("//"))
used = sorted(set(re.findall(r"\\use\{([\w-]+)\}", code)) - {name})
own = [other for other in used if other not in apart]
needs = [other for other in used if other in apart]
what = re.search(rf"^\| [^|]*\| \[`{name}`\][^|]*\| ([^|]+) \|", read(path("docs/reference/packages/README.md")), re.M)[1]
manifest = f'package {{\n  name = "{name}"\n  version = "1.0.0"\n  license = "ISC"\n  texish = "{version}"\n  description = "{what[0].upper() + what[1:]}"\n}}\n'
if needs: manifest += "\npackages {\n" + "".join(f'  {other} = "{apart[other]}"\n' for other in needs) + "}\n"
write(f"{target}/texish.hocon", manifest)
write(f"{target}/LICENSE", read(path("LICENSE")))
write(f"{target}/.gitignore", ".avin/\n.DS_Store\n")

readme = read(f"{target}/README.md")
readme = re.sub(rf"```text\n\\use\{{{name}\}}\n```\n",
    lambda m: m[0] + f"\nIt comes with texish. A project with a manifest names it, with the version that it is set with:\n\n```sh\ntexish add {name}\n```\n", readme, count=1)
# the pages of texish itself are at the version that the package asks for
pages = f"https://github.com/texish/texish/blob/v{version}/docs/reference"
def lead(m):
    place, part = m[1], m[2] or ""
    if place.startswith("../"): return f"]({pages}/{place[3:]}{part})"
    other = place.removesuffix(".md")
    return f"](https://github.com/texish/{other}/blob/v{apart[other]}/README.md{part})" if other in apart else f"]({pages}/packages/{place}{part})"
readme = re.sub(r"\]\((?!https?:|#)([^)#\s]+)(#[^)\s]*)?\)", lead, readme)
if f"texish add {name}" not in readme: stop(f"{page} does not begin with the block \\use{{{name}}}")
write(f"{target}/README.md", readme)

if tests:
    write(f"{target}/tests/avin.hocon", f'''package {{
  name = "{name}-tests"
  version = "1.0.0"
  avin = "{avin}"
}}

dependencies {{
  texish {{ git = "github.com/texish/texish", version = "{version}" }}
}}
''')
def shared(module):
    """What a module of texish's tests has from texish.testing: the name there -> how it is imported."""
    folder, found = path(*module.split(".")), {}
    for file in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not file.endswith(".avin"): continue
        for listed in re.findall(r"^export texish\.testing\.\{(.*?)\}", read(os.path.join(folder, file)), re.M | re.S):
            for item in filter(None, (part.strip() for part in listed.split(","))): found[item.split(" as ")[-1]] = item
    return found
left = []
for old, new in tests:
    file = f"{target}/tests/{name}/{new}.avin"
    text = read(file)
    module = re.match(r"module (\S+)", text)[1]
    body = re.sub(r"^import (?:[^{\n]*\{.*?\}|.*)$|//.*", "", text, flags=re.M)
    wanted = {item for other, item in shared(module).items() if re.search(rf"(?<![\w.]){other}\b", body)}
    def taken(m):
        here, items = shared(m[1]), [part.strip() for part in (m[2] or m[3]).split(",") if part.strip()]
        stay = []
        for item in items:
            first, _, alias = item.partition(" as ")
            if first not in here: stay.append(item); continue
            origin = here[first].split(" as ")[0]
            wanted.add(f"{origin} as {alias or first}" if (alias or first) != origin else origin)
        if stay: left.append(f"tests/{name}/{new}.avin: {', '.join(stay)} of {m[1]}")
        return f"import {m[1]}.{{{', '.join(stay)}}}\n" if stay else ""
    text = re.sub(r"^import (tests(?:\.[a-z_]+)+)\.(?:\{([^}]*)\}|(\w+))\n", taken, text, flags=re.M)
    if wanted:
        line = f"import texish.testing.{{{', '.join(sorted(wanted, key=str.lower))}}}\n"
        imports = list(re.finditer(r"^import [^{\n]*(?:\{[^}]*\})?[^\n]*\n", text, re.M))
        at = imports[-1].end() if imports else None
        # with no import the line follows the comment at the head of the file
        if at is None: at = re.match(r"module \S+\n(?:\n?(?://.*\n)+)?", text).end()
        text = text[:at] + line + text[at:]
    # what the files beside it in texish's tests define, and this one uses
    beside = set()
    for other in os.listdir(path(os.path.dirname(old))):
        if other.endswith(".avin") and f"{os.path.dirname(old)}/{other}" not in {o for o, _ in tests}:
            beside |= set(re.findall(r"^(?:open )?(?:class |data |type |val |def |trait )?([A-Za-z]\w*)(?=[(\[ :])", re.sub(r"^(?:module|import|export|private|impl).*$|//.*", "", read(path(os.path.dirname(old), other)), flags=re.M), re.M))
    beside = sorted(n for n in beside if re.search(rf"(?<![\w.\\]){n}\b", body) and not re.search(rf"^(?:private )?(?:class |data |type |val |def )?{n}\b", text, re.M))
    if beside: left.append(f"tests/{name}/{new}.avin: perhaps {', '.join(beside)}, which files beside it define")
    write(file, re.sub(r"\Amodule \S+", f"module {name}", text))
if tests: subprocess.run(["avin", "fmt", f"{target}/tests"], check=True)
for old, new in copied: write(f"{target}/{new}", read(path(old)))
run("git", "-C", target, "add", "-A")
run("git", "-C", target, "commit", "-q", "-m", f"Make {name} a package of its own")
print(f"{target}: {run('git', '-C', target, 'rev-list', '--count', 'HEAD').strip()} commits")

# ---- texish's own repository
link = os.path.relpath(f"{target}/{name}.texish", path("packages")) if not dry else f"../../{name}/{name}.texish"
if dry:
    for old, _ in moved: print(f"would remove {old}")
    print(f"would link {source} to {link}")
    print(f'would add {name} = "1.0.0" to packages/texish.hocon')
else:
    run("git", "-C", repo, "rm", "-q", *(old for old, _ in moved))
    os.symlink(link, path(source))
    whole = read(listed)
    before, inside = whole.split("packages {\n", 1)
    lines = [line for line in inside.split("\n") if line.startswith("  ")]
    write(listed, before + "packages {\n" + "\n".join(sorted([*lines, f'  {name} = "1.0.0"'])) + "\n}\n")
    ledger = path("docs/test-ledger.tsv")
    rows = read(ledger)
    for old, new in tests: rows = rows.replace(old[len("tests/"):-len(".avin")] + ": ", f"packages/{name}/{new}: ")
    write(ledger, rows)
    run("git", "-C", repo, "add", "-A")

print(f"\nIt uses: {', '.join(own) or 'nothing'} of texish" + (f", and {', '.join(needs)}" if needs else ""))
print("Typefaces it names: " + (", ".join(sorted(set(re.findall(r"\\(?:typeface\{|font )([a-z]+)", code)))) or "none"))
files = [f for f in sorted(os.listdir(path("docs/reference/files"))) if re.search(rf"\b{re.escape(f)}\b", readme) and f"examples/{f}" not in {n for _, n in copied}]
if files: print("The examples of its page read: " + ", ".join(files) + ": give each as docs/reference/files/<file>=examples/<file>")
if left: print("\nIts tests use what is no part of texish.testing:\n" + "".join(f"  {line}\n" for line in left), end="")
print("\nTo be done by hand, where a line is about it:")
found = subprocess.run(["git", "-C", repo, "grep", "-c", "-w", "-e", rf"use{{{name}}}", "-e", rf'"{name}"', "-e", rf"packages/{name}", "--",
    "tests", "texish", "docs", "packaging", "tools", "packages", ":!docs/decisions.md", ":!docs/test-ledger.tsv"], text=True, capture_output=True).stdout
print("".join(f"  {line}\n" for line in found.splitlines() if line.rsplit(":", 1)[0] not in {old for old, _ in moved}), end="")
END_OF_PROGRAM

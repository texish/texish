#!/bin/zsh
# Sets every example of the documentation, each block by itself.
#
#   tools/docs-examples.zsh [--out <directory>] <engine> [<file>...]
#
# Without files it is all pages of docs/reference, docs/styling.md and docs/for-ai-models.md, and the README.md of each package that
# has a repository of its own, which the links in packages/ lead to.
#
#   ```texish         a document, or what can stand in one: no error, no warning
#   ```texish error   a mistake: the engine has to complain. A ```text block that follows it, with nothing but
#                     words between, is the message, and each of its lines has to be in what the engine says.
#
# Any other block is not run. A page in a directory `packages`, and the README.md of a repository, has `\usepackage` of its package put before each
# block that does not have it. A block that only sets variables or defines macros gives no page, and that is no fault. The files that examples
# read, as stations.csv, are in docs/reference/files, which each block is set beside; for a README.md they are in the folder
# `examples` of its repository.
#
# A line for each failure, `file:line: message`, with the line of the block's fence. In a message the line numbers are those of
# the block. --out keeps the pages as images, named after the page and the line. Exit status: 0 all good, 1 a failure, 2 usage.
exec python3 - "${0:A:h:h}" "$@" <<'END'
import concurrent.futures, glob, os, re, shutil, subprocess, sys, tempfile

repo, args = sys.argv[1], sys.argv[2:]
out = None
if args[:1] == ["--out"] and len(args) > 1:
    out, args = os.path.abspath(args[1]), args[2:]
if not args or args[0].startswith("-"):
    print("usage: tools/docs-examples.zsh [--out <directory>] <engine> [<file>...]", file=sys.stderr); sys.exit(2)
engine = shutil.which(args[0]) or os.path.abspath(args[0])
if not os.access(engine, os.X_OK):
    print(f"not a program: {args[0]}", file=sys.stderr); sys.exit(2)
docs = os.path.join(repo, "docs")
pages = [os.path.abspath(a) for a in args[1:]] or sorted(
    glob.glob(docs + "/reference/**/*.md", recursive=True)
    + [p for p in (docs + "/styling.md", docs + "/for-ai-models.md") if os.path.exists(p)]
    + [os.path.join(os.path.dirname(os.path.realpath(p)), "README.md") for p in glob.glob(repo + "/packages/*.texish") if os.path.islink(p)])

def package_of(page):
    """The package that a page is about, if it is about one, and the folder with the files that its examples read."""
    folder, file = os.path.split(page)
    manifest = os.path.join(folder, "texish.hocon")
    if file == "README.md" and os.path.isfile(manifest):
        with open(manifest, encoding="utf-8") as text: named = re.search(r'^\s*name = "([^"]+)"', text.read(), re.M)
        return named and named[1], os.path.join(folder, "examples")
    own = file[:-3] if os.path.basename(folder) == "packages" and file != "README.md" else None
    return own, os.path.join(docs, "reference", "files")

def shorter(page): return os.path.relpath(page) if page.startswith(os.getcwd() + os.sep) else page

def blocks(page):
    """Each fenced block: its line, what stands after the fence, its lines, and whether a heading came before it."""
    found, start, heading = [], None, False
    for number, line in enumerate(open(page, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        fence = re.match(r"( *)(```+)\s*(.*)$", line)
        if start is None:
            if fence: start, indent, ticks, info, body = number, len(fence[1]), fence[2], fence[3].strip(), []
            elif line.startswith("#"): heading = True
        elif fence and fence[2] == ticks and not fence[3]:
            found.append((start, info, body, heading)); start, heading = None, False
        else: body.append(line[min(indent, len(line) - len(line.lstrip(" "))):])
    if start is not None: found.append((start, "unclosed", [], False))
    return found

def said_as_printed(text, shift):
    """The lines of a message, without the name of the program and of the file, and with the block's own line numbers."""
    lines = []
    for line in text.splitlines():
        line = re.sub(r"^(texish|Warning): ", "", line.strip())
        line = re.sub(r"^[^\s:]*\.texish: ", "", line)
        lines.append(re.sub(r"\(line (\d+)", lambda m: f"(line {int(m[1]) - shift}", line))
    return [line for line in lines if line and not line.startswith("wrote ") and line != "^"]

work = tempfile.mkdtemp(prefix="docs-examples.")

def run(job):
    page, line, info, body, message = job
    shown = f"{shorter(page)}:{line}"
    if info == "unclosed": return f"{shown}: the block is not closed"
    package, data = package_of(page)
    source, shift = "\n".join(body) + "\n", 0
    if package and not re.search(r"\\use(package)?\{%s\}" % package, source): source, shift = f"\\usepackage{{{package}}}\n" + source, 1
    name = f"{package or os.path.basename(page)[:-3]}-{line}"
    place = os.path.join(work, str(abs(hash(page))), str(line))
    os.makedirs(place)
    if os.path.isdir(data):
        for file in os.listdir(data): os.symlink(os.path.join(data, file), os.path.join(place, file))
    with open(os.path.join(place, "example.texish"), "w", encoding="utf-8") as file: file.write(source)
    target = ["-t", "png", "-r", "100", "-o", os.path.join(out, name)] if out else ["-o", "example.pdf"]
    try:
        done = subprocess.run([engine, *target, "example.texish"], cwd=place, stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, errors="replace", timeout=50)
    except subprocess.TimeoutExpired: return f"{shown}: not set after 50 seconds"
    said = said_as_printed(done.stdout + "\n" + done.stderr, shift)
    if said == ["the document has no pages"]: said, code = [], 0
    else: code = done.returncode
    shutil.rmtree(place, ignore_errors=True)
    if info == "texish":
        if code or said: return f"{shown}: " + (" | ".join(said[:2]) or f"exit status {code}")
    elif not said: return f"{shown}: marked as an error, and set without a complaint"
    elif message is not None:
        missing = [part for part in said_as_printed("\n".join(message), 0) if part not in said]
        if missing: return f"{shown}: the message is not as printed: {missing[0]} | it is: {' | '.join(said[:2])}"
    return None

jobs, failures = [], []
for page in pages:
    try: found = blocks(page)
    except OSError as problem: failures.append(f"{shorter(page)}: {problem.strerror}"); continue
    for i, (line, info, body, _) in enumerate(found):
        if info not in ("texish", "texish error", "unclosed"):
            if info.startswith("texish"): failures.append(f"{shorter(page)}:{line}: '{info}' is no kind of block; texish or texish error")
            continue
        after = found[i + 1] if info == "texish error" and i + 1 < len(found) else None
        jobs.append((page, line, info, body, after[2] if after and after[1] == "text" and not after[3] else None))
if out: os.makedirs(out, exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(6) as pool:
    failures += [answer for answer in pool.map(run, jobs) if answer]
shutil.rmtree(work, ignore_errors=True)
for failure in failures: print(failure)
print(f"{len(jobs)} examples on {len(pages)} pages, {len(failures)} failed")
sys.exit(1 if failures else 0)
END

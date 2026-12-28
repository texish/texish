#!/usr/bin/env python3
"""The ledger of the reference engine's tests: which of its cases texish's own tests cover.

Usage: test-ledger.py [check | summary | cases SUITE | record] [--reference DIR]

  check     print the totals and the counts of every suite; fail when the ledger is wrong (default)
  summary   write docs/test-ledger.md
  cases     list one suite's cases with their line numbers and states
  record    read rows in short form from standard input and put them in the ledger

The ledger is docs/test-ledger.tsv. Its columns are suite, case, state, where and note. A suite is its
source set and its path below the package, as in `shared/parser/HookTests`. The case is the title, with
the titles it is nested in joined by " / "; `* 12` stands for the 12 cases of the suite that have no row
of their own. The states:

  ported    `where` names the tests that assert what the case asserts
  merged    the same, in tests that hold other cases too
  weaker    `where` names a test that asserts less; the note says what is missing
  missing   its subject is here, and no test has it
  unread    its subject is here, and nobody has compared the two sides yet
  waiting   `where` names what it waits for, one of WAITS
  dropped   it does not apply to this engine; the note says why

A test is named by its file below tests/ and its title: `lang/hooks: a hook ...`. One of a package that has a repository of its
own is named `packages/chess/boards: a board ...`, by the package and its file below tests/chess/ there; the repository is found
by the link in packages/, so it has to be beside that of texish. Several are joined
with " | ".

The short form for `record` is a line `@ SUITE`, then one line per row or rows:

  LINES STATE [WHERE...] [-- NOTE]

LINES is `12,15,20-34` (cases by the line they start on; a range takes every case in it), `rest` (every
case with no row, one row each) or `*` (one row for all those). WHERE for ported, merged and weaker is
`dir/file` followed by function names, and may name several files. `ported` with as many functions as
cases pairs them in order.
"""

import argparse
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "docs" / "test-ledger.tsv"
SUMMARY = ROOT / "docs" / "test-ledger.md"
HEADER = ["suite", "case", "state", "where", "note"]
STATES = ["ported", "merged", "weaker", "missing", "unread", "waiting", "dropped"]
WITH_TESTS = {"ported", "merged", "weaker"}
OPEN = ["weaker", "missing", "unread", "waiting"]
WAITS = {
    "typeset": "the flow, box and register commands",
    "fonts": "the font commands",
    "mathcmds": "the math commands",
    "picturecmds": "the picture commands",
    "tablecmds": "the table commands",
    "codecmds": "the code listing commands",
    "contentcmds": "wrapped figures, colour, links and images",
    "refcmds": "labels, contents, index, passes and arrangements",
    "fontshapes": "small capitals and the other font shape commands",
    "packages": "the packages, set through the typesetting commands",
    "shaping": "OpenType tables, shaping and bidi",
    "commandline": "the command line",
    "backend": "more of the Cairo output",
    "assets": "the bundled fonts and files, and where they are found",
    "unplanned": "no planned item",
}

STRING = r'"""(?:.|\n)*?"""(?!")|"(?:\\.|[^"\\\n])*"'
LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
TOKEN = re.compile(
    r"//[^\n]*|/\*(?:.|\n)*?\*/"
    rf"|(?P<string>[a-zA-Z]*(?:{STRING}))"
    r"|'(?:\\u[0-9a-fA-F]{4}|\\.|[^'\\\n])'"
    r"|(?P<open>[{(\[])|(?P<close>[})\]])"
    r"|(?P<word>[A-Za-z_][A-Za-z_0-9]*|-(?=\s*\{))"
    r"|(?P<space>\s+)|(?P<other>.)"
)


class Case:
    def __init__(self, line, title):
        self.line, self.title = line, title


def scala_cases(text):
    """The cases declared in a test file, in order: a title, then `in`, inside the blocks of its groups.

    `"subject" should "do this" in` is read as a case of the group of its subject.
    """
    cases = []
    groups = []  # for every bracket that is open: the title of the group it holds, or None
    title, start, joining, group, subject = None, 0, False, None, None
    for match in TOKEN.finditer(text):
        kind = match.lastgroup
        if kind is None or kind == "space":
            continue
        token = match.group()
        if kind == "string":
            body = title_text(token)
            if joining:
                title += body
            else:
                title, start = body, text.count("\n", 0, match.start()) + 1
            joining = False
            continue
        if kind == "word" and title is not None and token in ("in", "ignore"):
            names = [name for name in [*groups, subject] if name] + [title]
            cases.append(Case(start, " ".join(" / ".join(names).split())))
        elif kind == "word" and title is not None and token == "-":
            group = title
        elif kind == "word" and token in ("should", "must", "can"):
            subject = subject if title is None else title
        elif kind == "other" and title is not None and token == "+":
            joining = True
            continue
        elif kind == "open":
            groups.append(group)
            group = None
        elif kind == "close" and groups:
            groups.pop()
        title, joining = None, False
    return unique(cases)


def title_text(literal):
    """What a string literal of a title says; the names it interpolates stay as they are written."""
    quote = '"""' if literal.lstrip(LETTERS).startswith('"""') else '"'
    body = literal.lstrip(LETTERS)[len(quote) : -len(quote)]
    return body if quote == '"""' else re.sub(r'\\([\\"])', r"\1", body)


def unique(cases):
    seen = collections.Counter()
    for case in cases:
        seen[case.title] += 1
        if seen[case.title] > 1:
            case.title += f" #{seen[case.title]}"
    return cases


def read_suites(reference):
    suites = {}
    for file in sorted(reference.glob("*/src/test/**/*.scala")):
        parts = file.relative_to(reference).parts
        below = parts[parts.index("texish") + 1 :] if "texish" in parts else parts[4:]
        cases = scala_cases(file.read_text(encoding="utf-8"))
        if cases:
            suites["/".join([parts[0], *below]).removesuffix(".scala")] = cases
    return suites


def read_tests():
    """The tests of texish and of the packages with repositories of their own: file -> {function: title}."""
    tests = {}
    declared = re.compile(
        r'^@test(?:\(\s*(?:raw)?"((?:\\.|[^"\\])*)"[^\n]*(?:\n\s*)?\))?\s*\n(?:@[^\n]*\n)*([A-Za-z_0-9]+)', re.M
    )
    places = [(ROOT / "tests", "")]
    for link in sorted((ROOT / "packages").glob("*.texish")):
        if link.is_symlink():
            if not link.exists():
                sys.exit(f"{link.stem} is not beside texish: git clone https://github.com/texish/{link.stem}")
            places.append((link.resolve().parent / "tests" / link.stem, f"packages/{link.stem}/"))
    for folder, before in places:
        for file in sorted(folder.glob("**/*.avin")):
            found = declared.findall(file.read_text(encoding="utf-8"))
            name = before + file.relative_to(folder).as_posix().removesuffix(".avin")
            tests[name] = {function: title or function for title, function in found}
    return tests


def read_ledger():
    if not LEDGER.exists():
        return []
    lines = LEDGER.read_text(encoding="utf-8").splitlines()
    return [(line.split("\t") + [""] * 5)[:5] for line in lines[1:] if line]


def write_ledger(rows, suites):
    place = {
        (suite, case.title): (index, number)
        for index, (suite, cases) in enumerate(suites.items())
        for number, case in enumerate(cases)
    }
    order = {suite: index for index, suite in enumerate(suites)}
    rows.sort(key=lambda row: place.get((row[0], row[1]), (order.get(row[0], len(order)), 10**6)))
    LEDGER.write_text("".join("\t".join(row).rstrip("\t") + "\n" for row in [HEADER, *rows]), encoding="utf-8")


def star(case):
    match = re.fullmatch(r"\* (\d+)", case)
    return int(match[1]) if match else None


def tally(rows, suites, tests):
    """The count of every state in every suite, and everything that is wrong with the ledger."""
    problems = []
    counts = {suite: collections.Counter() for suite in suites}
    waits = collections.Counter()
    known = {f"{file}: {title}" for file, found in tests.items() for title in found.values()}
    by_suite = collections.defaultdict(list)
    for row in rows:
        by_suite[row[0]].append(row)
    for suite in by_suite.keys() - suites.keys():
        problems.append(f"{suite}: no such suite")
    for suite, cases in suites.items():
        titles = {case.title for case in cases}
        named = [row for row in by_suite[suite] if star(row[1]) is None]
        given = collections.Counter(row[1] for row in named)
        problems += [f"{suite}: no such case: {title}" for title in given if title not in titles]
        problems += [f"{suite}: more than one row: {title}" for title, n in given.items() if n > 1]
        left = [case for case in cases if case.title not in given]
        stars = [row for row in by_suite[suite] if star(row[1]) is not None]
        if len(stars) > 1:
            problems.append(f"{suite}: more than one row for the rest of its cases")
        elif stars and star(stars[0][1]) != len(left):
            problems.append(f"{suite}: the row `{stars[0][1]}` stands for {len(left)} cases")
        elif not stars:
            problems += [f"{suite}: no row for line {case.line}: {case.title}" for case in left]
        for _, case, state, where, note in by_suite[suite]:
            number = star(case) or 1
            if state not in STATES:
                problems.append(f"{suite}: `{state}` is not a state: {case}")
                continue
            counts[suite][state] += number
            if state in WITH_TESTS:
                problems += [
                    f"{suite}: {case}: no such test: {name or '(none given)'}"
                    for name in where.split(" | ")
                    if name not in known
                ]
            if state == "waiting":
                waits[where] += number
                if where not in WAITS:
                    problems.append(f"{suite}: {case}: waits for something unknown: {where}")
            if state in ("weaker", "missing", "dropped") and not note:
                problems.append(f"{suite}: {case}: a {state} case needs a note")
    return counts, waits, problems


def still_open(count):
    return sum(count[state] for state in OPEN)


def totals(counts):
    return sum(counts.values(), collections.Counter())


def check(rows, suites, tests):
    counts, waits, problems = tally(rows, suites, tests)
    width = max(map(len, suites))
    print(f"{'':{width}} " + " ".join(f"{name:>8}" for name in ["cases", *STATES]))
    for suite, count in counts.items():
        numbers = [len(suites[suite])] + [count[state] for state in STATES]
        print(f"{suite:{width}} " + " ".join(f"{number or '':>8}" for number in numbers))
    total = totals(counts)
    cases = sum(map(len, suites.values()))
    print(f"{'total':{width}} " + " ".join(f"{n:>8}" for n in [cases, *(total[state] for state in STATES)]))
    print()
    for name, number in waits.most_common():
        print(f"{number:>6} waiting for {name}: {WAITS.get(name, '?')}")
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        print(f"{len(problems)} problems", file=sys.stderr)
    return 1 if problems else 0


def summary(rows, suites, tests):
    counts, waits, _ = tally(rows, suites, tests)
    total = totals(counts)
    cases = sum(map(len, suites.values()))
    lines = [
        "# The reference engine's tests",
        "",
        "Generated by `tools/test-ledger.py summary` from `test-ledger.tsv`. Do not edit.",
        "",
        f"{cases} cases in {len(suites)} suites; {still_open(total)} are open.",
        "",
        "| State | Cases |",
        "|---|---:|",
        *(f"| {state} | {total[state]} |" for state in STATES),
        "",
        "| Waiting for | Cases |",
        "|---|---:|",
        *(f"| {WAITS.get(name, name)} (`{name}`) | {number} |" for name, number in waits.most_common()),
        "",
        "| Suite | Cases | Open | " + " | ".join(state.capitalize() for state in STATES) + " |",
        "|---|---:|" + "---:|" * (len(STATES) + 1),
    ]
    for suite, count in sorted(counts.items(), key=lambda item: (-still_open(item[1]), item[0])):
        numbers = [len(suites[suite]), still_open(count), *(count[state] for state in STATES)]
        lines.append(f"| {suite} | " + " | ".join(str(number or "") for number in numbers) + " |")
    SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")


def find_tests(words, tests):
    """The full names of the tests given as `dir/file function...`."""
    names, file = [], None
    for word in words:
        if "/" in word:
            file = word
            if file not in tests:
                sys.exit(f"no such test file: {file}")
        elif file is None or word not in tests[file]:
            sys.exit(f"no such test: {file} {word}")
        else:
            names.append(f"{file}: {tests[file][word]}")
    return names


def record(rows, suites, tests, source):
    book = {(row[0], "*" if star(row[1]) else row[1]): row for row in rows}
    suite = None
    for line in filter(None, map(str.strip, source)):
        if line.startswith("@"):
            suite = line[1:].strip()
            if suite not in suites:
                sys.exit(f"no such suite: {suite}")
            continue
        head, _, note = line.partition(" -- ")
        spec, state, *words = head.split()
        cases = suites[suite]
        if spec in ("rest", "*"):
            chosen = [case for case in cases if (suite, case.title) not in book]
        else:
            chosen = []
            for part in spec.split(","):
                low, _, high = part.partition("-")
                found = [case for case in cases if int(low) <= case.line <= int(high or low)]
                if not found:
                    sys.exit(f"{suite}: no case at line {part}")
                chosen += found
        names = find_tests(words, tests) if state in WITH_TESTS else words
        if state in WITH_TESTS and not names:
            sys.exit(f"{suite}: no test given: {line}")
        if spec == "*":
            if chosen:
                book[suite, "*"] = [suite, f"* {len(chosen)}", state, " | ".join(names), note]
            continue
        paired = state == "ported" and len(names) == len(chosen)
        for index, case in enumerate(chosen):
            where = names[index] if paired else " | ".join(names)
            book[suite, case.title] = [suite, case.title, state, where, note]
    for name, cases in suites.items():
        if (name, "*") in book:
            left = sum((name, case.title) not in book for case in cases)
            book[name, "*"][1] = f"* {left}"
            if not left:
                del book[name, "*"]
    write_ledger(list(book.values()), suites)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", nargs="?", default="check", choices=["check", "summary", "cases", "record"])
    parser.add_argument("suite", nargs="?")
    parser.add_argument("--reference", type=pathlib.Path, default=pathlib.Path.home() / "dev" / "texish-old")
    options = parser.parse_args()
    suites = read_suites(options.reference)
    if not suites:
        sys.exit(f"no tests found below {options.reference}")
    rows, tests = read_ledger(), read_tests()
    if options.command == "summary":
        summary(rows, suites, tests)
    elif options.command == "record":
        record(rows, suites, tests, sys.stdin)
    elif options.command == "cases":
        if options.suite not in suites:
            sys.exit(f"no such suite: {options.suite}")
        states = {row[1]: row[2] for row in rows if row[0] == options.suite}
        rest = next((state for case, state in states.items() if star(case)), "-")
        for case in suites[options.suite]:
            print(f"{case.line:>5} {states.get(case.title, rest):<8} {case.title}")
    else:
        return check(rows, suites, tests)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Compares how texish sets the formulas of the corpus with how LuaLaTeX does, glyph by glyph.

    compare.py --engine PATH --home DIR             all of the corpus
    compare.py ... --only '^sqrt' --show            some of it, every glyph and rule listed
    compare.py --self-test                          that a shift of 0.02pt and a changed glyph are seen

README.md says what is measured and how."""

import argparse
import concurrent.futures
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
import time

import tracer
from fonts import Font

HERE = os.path.dirname(os.path.abspath(__file__))
POINT = 65536.0
STYLES = [("inline", r"\textstyle"), ("display", r"\displaystyle")]
SIZES = [10, 20]

# A formula of `corpus/displays` is a whole display, with the environment it is, in a text whose lines are so many times
# as wide as its type is large.
WHOLE, MEASURE = "whole", 30


def corpus(pattern=None, files=None):
    """The formulas, as (subject, name, for TeX, for texish, styles), in the order of the files."""
    result, seen = [], set()
    folder = os.path.join(HERE, "corpus")
    for path in files or sorted(glob.glob(f"{folder}/*.txt")) + sorted(glob.glob(f"{folder}/displays/*.txt")):
        styles = [(WHOLE, "")] if "displays" in path.split(os.sep) else STYLES
        subject = ""
        with open(path) as f:
            for number, line in enumerate(f, 1):
                line = line.rstrip("\n")
                if line.startswith("## "):
                    subject = line[3:]
                if not line.strip() or line.startswith("#"):
                    continue
                name, _, formula = line.partition(" ")
                if name in seen:
                    sys.exit(f"{path}:{number}: there are two formulas called {name}")
                seen.add(name)
                tex, _, other = formula.strip().partition(" ==> ")
                if pattern is None or re.search(pattern, name):
                    result.append((subject, name, tex, other or tex, styles))
    return result


def kpsewhich(name):
    done = subprocess.run(["kpsewhich", name], capture_output=True, text=True)
    return done.stdout.strip()


class Fonts:
    """The math font, which must be one file for both, the one that texish takes for what that lacks, and the text font of
    each: their two releases number the glyphs differently. `chosen` is the file of another math font than Latin Modern
    Math, and `hands` the features of its two alphabets of script letters, by `mathcal` and `mathscr`."""

    def __init__(self, home, chosen=None, hands=None):
        ours = os.path.join(home, "fonts")
        self.math_file = os.path.abspath(chosen or kpsewhich("latinmodern-math.otf"))
        self.chosen, self.hands = chosen is not None, hands or {}
        self.math = Font(self.math_file)
        self.tex_words = Font(kpsewhich("lmroman10-regular.otf"))
        self.words = Font(os.path.join(ours, "LatinModernRoman", "lmroman10-regular.otf"))
        # the math fonts of the Computer Modern family number the letters as the text font does, and draw them so
        a = ord("a")
        self.apart = self.math.char_to_glyph[a] != self.words.char_to_glyph[a]
        other = os.path.join(ours, "NewComputerModernMath", "NewCMMath-Regular.otf")
        self.stand_in = Font(other) if self.apart else None

    def word(self, char):
        """What stands for a character of the text font."""
        return tracer.words_key(char, self.math, self.apart)

    def for_tex(self, features):
        """The commands of unicode-math that choose the font."""
        folder, file = os.path.split(self.math_file)
        path = f"Path={folder}/" if self.chosen else ""
        lines = [rf"\setmathfont{{{file}}}[{','.join(filter(None, [path, features]))}]"]
        for option, ranges in [("mathcal", "cal,bfcal"), ("mathscr", "scr,bfscr")]:
            if option in self.hands:
                more = ",".join(filter(None, [path, features, f"RawFeature=+{self.hands[option]}"]))
                lines.append(rf"\setmathfont{{{file}}}[range={{{ranges}}},{more}]")
        return "".join(lines)

    def for_texish(self):
        """The command of texish that does. Latin Modern Math has no round hand."""
        hands = self.hands if self.chosen else {"mathscr": "none"}
        options = ",".join(f"{option}={feature}" for option, feature in hands.items())
        return f"\\setmathfont{{{self.math_file}}}[{options}]"


# --- LuaLaTeX

LOST = re.compile(r"Missing character: There is no (\S+)")


def set_with_tex(formulas, folder, fonts, script_forms, preamble=""):
    """The places of what LuaLaTeX sets: {(name, style, size): (items, box)}, in points with y up."""
    lines = []
    for size in SIZES:
        lines.append(rf"\fontsize{{{size}}}{{{size * 1.2}}}\selectfont\mathfont")
        for _, name, tex, _, styles in formulas:
            for style, command in styles:
                lines.append(rf"\typeout{{@@ {name} {style} {size}}}")
                if style == WHOLE:
                    lines.append(rf"\whole{{{name} {style} {size}}}{{{size * MEASURE}pt}}{{{tex}}}")
                else:
                    lines.append(rf"\formula{{{name} {style} {size}}}{{{{{command} {tex}}}}}")
    with open(os.path.join(HERE, "formulas.tex")) as f:
        source = f.read()
    out = os.path.join(folder, "tex.dump")
    if os.path.exists(out):
        os.remove(out)
    features = "" if script_forms else "script-features={},sscript-features={}"
    first, second = fonts.math.script_scales()
    sizes = "".join(rf"\DeclareMathSizes{{{size}}}{{{size}}}{{{size * first:g}}}{{{size * second:g}}}" for size in SIZES)
    source = (source.replace("@MATHFONT@", fonts.for_tex(features)).replace("@SIZES@", sizes).replace("@DUMP@", os.path.join(HERE, "dump.lua"))
              .replace("@OUT@", os.path.basename(out)).replace("@PREAMBLE@", preamble)
              .replace("@FORMULAS@", "\n".join(lines)))
    with open(os.path.join(folder, "formulas-run.tex"), "w") as f:
        f.write(source)

    # unicode-math asks for a package that a small TeX Live lacks; none of what it repairs is used here
    if not kpsewhich("lualatex-math.sty"):
        with open(os.path.join(folder, "lualatex-math.sty"), "w") as f:
            f.write("\\ProvidesPackage{lualatex-math}[2026/01/01 empty stand-in]\n")
    subprocess.run(["lualatex", "-interaction=nonstopmode", "formulas-run.tex"], cwd=folder,
                   capture_output=True, stdin=subprocess.DEVNULL)

    failed, lacking, current = {}, {}, None
    with open(os.path.join(folder, "formulas-run.log"), encoding="utf-8", errors="replace") as f:
        for line in f:
            if line.startswith("@@ "):
                current = line[3:].strip()
            elif line.startswith("! "):
                failed.setdefault(current, line[2:].strip())
            elif lost := LOST.match(line):
                lacking.setdefault(current, []).append(lost[1])
    if None in failed or not os.path.exists(out):
        sys.exit(f"LuaLaTeX could not start (see {folder}/formulas-run.log)")

    result, files, items, key = {}, {}, [], None
    with open(out) as f:
        for line in f:
            kind, *rest = line.split(" ", 1)
            values = rest[0].split()
            if kind == "N":
                key, items = (values[0], values[1], int(values[2])), []
            elif kind == "F":
                files[values[0]] = (int(values[1]) / POINT, os.path.basename(values[2]))
            elif kind == "G":
                size, file = files[values[0]]
                glyph = int(values[1])
                if file != os.path.basename(fonts.math_file):
                    char = fonts.tex_words.glyph_to_char.get(glyph) if "lmroman" in file else None
                    glyph = fonts.word(char) if char else ("t", str(glyph))
                items.append(("g", glyph, int(values[2]) / POINT, int(values[3]) / POINT, size))
            elif kind == "R":
                items.append(("r", *(int(v) / POINT for v in values)))
            elif kind == "W":
                box = [int(v) / POINT for v in values]
                result[key] = from_first(items) if key[1] == WHOLE else (items, box)
    for text in failed:
        if text:
            name, style, size = text.split()
            result.pop((name, style, int(size)), None)
    return result, failed, lacking


def from_first(items):
    """A whole display between two lines of a letter each, its places counted from that of the first letter."""
    _, _, x, y, _ = items[0]
    return [("g", i[1], i[2] - x, i[3] - y, i[4]) if i[0] == "g" else ("r", i[1] - x, i[2] - y, *i[3:])
            for i in items], [0.0]


# --- texish

def whole_or_boxed(size, style, command, formula):
    if style != WHOLE:
        return f"\\noindent\\hbox{{A${{{command} {formula}}}$B}}\\vfill\\newpage"
    return (f"\\hsize {size * MEASURE}pt\\setcounter{{equation}}{{0}}\\noindent A{formula}\\noindent B"
            f"\\vfill\\newpage")


def set_with_texish(formulas, folder, fonts, program, home, size):
    """As set_with_tex, for one size. The box is its width alone: a letter after the formula tells it."""
    jobs = [(name, style, whole_or_boxed(size, style, command, texish))
            for _, name, _, texish, styles in formulas for style, command in styles]
    failed = {}
    source, trace = os.path.join(folder, f"{size}.texish"), os.path.join(folder, f"{size}.trace")
    while jobs:
        with open(source, "w") as f:
            f.write(f"\\setmainfont{{lmroman}}\\fontsize{{{size}}}{{{size * 1.2}}}"
                    "\\abovedisplayskip 10pt\\belowdisplayskip 10pt\\parskip 0pt"
                    f"{fonts.for_texish()}\n")
            f.write("\n".join(line for _, _, line in jobs) + "\n")
        error = tracer.run(program, home, source, trace, os.path.join(folder, f"{size}.pdf"))
        if error is None:
            break

        # a document ends at its first error, so what is wrong is taken out and the rest set again
        at = re.search(r"line (\d+)", error)
        if at is None or not 2 <= int(at[1]) <= len(jobs) + 1:
            sys.exit(f"{program} failed:\n{error}")
        name = jobs[int(at[1]) - 2][0]
        failed[name] = error.strip().split("\n")[0].split(".texish: ")[-1]
        jobs = [job for job in jobs if job[0] != name]
    result = {}
    if not jobs:
        return result, failed
    drawn = [page for page in tracer.pages(trace, fonts.math, fonts.words, fonts.stand_in) if page]
    if len(drawn) != len(jobs):
        sys.exit(f"{program} made {len(drawn)} pages of {len(jobs)} formulas")
    marks = tuple(fonts.word(ord(c)) for c in "AB")
    start = fonts.words.advance(fonts.words.char_to_glyph[ord("A")]) * size
    for (name, style, _), page in zip(jobs, drawn):
        first, last = page[0], page[-1]
        if (first[1], last[1]) != marks:
            sys.exit(f"the page of {name} does not begin and end with its marks: {page}")
        whole = style == WHOLE
        x, y = first[2] + (0.0 if whole else start), first[3]
        items = []
        for item in page if whole else page[1:-1]:
            if item[0] == "g":
                items.append(("g", item[1], item[2] - x, y - item[3], item[4]))
            elif item[0] == "r":
                items.append(("r", item[1] - x, y - item[2] - item[4], item[3], item[4]))
            else:
                sys.exit(f"{name}: the trace has something that is no glyph or rule: {item[1]}")
        result[(name, style, size)] = (items, [0.0 if whole else last[2] - x])
    return result, failed


# --- comparing

def assignment(cost):
    """The pairing of rows with columns, no more rows than columns, of least total cost."""
    n, m = len(cost), len(cost[0])
    u, v, row_of, way = [0.0] * (n + 1), [0.0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        row_of[0], j0 = i, 0
        least, used = [float("inf")] * (m + 1), [False] * (m + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = row_of[j0], float("inf"), 0
            for j in range(1, m + 1):
                if not used[j]:
                    c = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if c < least[j]:
                        least[j], way[j] = c, j0
                    if least[j] < delta:
                        delta, j1 = least[j], j
            for j in range(m + 1):
                if used[j]:
                    u[row_of[j]] += delta
                    v[j] -= delta
                else:
                    least[j] -= delta
            j0 = j1
            if row_of[j0] == 0:
                break
        while j0:
            row_of[j0] = row_of[way[j0]]
            j0 = way[j0]
    return [(row_of[j] - 1, j - 1) for j in range(1, m + 1) if row_of[j]]


def pair_up(ours, theirs, distance):
    if not ours or not theirs:
        return []
    if len(ours) <= len(theirs):
        return [(ours[i], theirs[j]) for i, j in assignment([[distance(a, b) for b in theirs] for a in ours])]
    return [(b, a) for a, b in pair_up(theirs, ours, lambda a, b: distance(b, a))]


def describe(item, fonts):
    if item[0] == "r":
        return f"rule {item[3]:.2f}x{item[4]:.2f}"
    key = item[1]
    return f"text {key[1]}" if isinstance(key, tuple) else fonts.math.describe(key)


def joined(items):
    """`items` with upright rules that stand on one another made one: an array may draw its rule row by row."""
    rules = sorted((i for i in items if i[0] == "r"), key=lambda r: (round(r[1], 3), round(r[3], 3), r[2]))
    result = [i for i in items if i[0] != "r"]
    for rule in rules:
        last = result[-1] if result else None
        if (last and last[0] == "r" and abs(last[1] - rule[1]) < 1e-3 and abs(last[3] - rule[3]) < 1e-3
                and -1e-3 < last[2] + last[4] - rule[2] < 0.41 and rule[4] > rule[3]):
            result[-1] = ("r", last[1], last[2], last[3], max(last[4], rule[2] + rule[4] - last[2]))
        else:
            result.append(rule)
    return result


def compare(ours, theirs, fonts):
    """What differs between two settings of a formula: a list of (size, words, item of theirs, item of ours),
    the pairs that were matched, and the difference of the widths.

    Glyphs are matched by their index first. What is left over on both sides is matched by place and size, and is
    the same thing in another form."""
    (our_items, our_box), (their_items, their_box) = ours, theirs
    our_items, their_items = joined(our_items), joined(their_items)
    pairs, spare_ours, spare_theirs = [], [], []

    def near(a, b):
        return sum(abs(p - q) for p, q in zip(a[-3:], b[-3:])) if a[0] == "g" else \
            sum(abs(p - q) for p, q in zip(a[1:], b[1:]))

    def group(items):
        groups = {}
        for item in items:
            groups.setdefault(item[1] if item[0] == "g" else "rule", []).append(item)
        return groups

    a, b = group(our_items), group(their_items)
    for key in list(a) + [k for k in b if k not in a]:
        mine, its = a.get(key, []), b.get(key, [])
        matched = pair_up(mine, its, near)
        pairs += matched
        used_a, used_b = {id(p) for p, _ in matched}, {id(q) for _, q in matched}
        spare_ours += [i for i in mine if id(i) not in used_a]
        spare_theirs += [i for i in its if id(i) not in used_b]
    differences = []
    changed = pair_up([i for i in spare_ours if i[0] == "g"], [i for i in spare_theirs if i[0] == "g"], near)
    for mine, its in changed:
        spare_ours.remove(mine)
        spare_theirs.remove(its)
        pairs.append((mine, its))
        form = fonts.math.base_of.get(its[1]) == mine[1] or fonts.math.base_of.get(mine[1]) == its[1]
        kind = "script form" if form else "other glyph"
        differences.append((0.0 if form else float("inf"), f"{kind}: {describe(its, fonts)} is {describe(mine, fonts)}",
                            its, mine))
    for item in spare_theirs:
        differences.append((float("inf"), f"missing: {describe(item, fonts)}", item, None))
    for item in spare_ours:
        differences.append((float("inf"), f"extra: {describe(item, fonts)}", None, item))
    for mine, its in pairs:
        if its[0] == "g":
            moved = [("dx", mine[2] - its[2]), ("dy", mine[3] - its[3]), ("size", mine[4] - its[4])]
        else:
            moved = [("dx", mine[1] - its[1]), ("dy", mine[2] - its[2]), ("dw", mine[3] - its[3]),
                     ("dh", mine[4] - its[4])]
        most = max(abs(v) for _, v in moved)
        words = " ".join(f"{n}={v:+.3f}" for n, v in moved if abs(v) >= 0.0005)
        differences.append((most, f"{describe(its, fonts)}: {words or 'same'}", its, mine))
    return differences, pairs, our_box[0] - their_box[0]


def place(item):
    return (item[2], item[3]) if item[0] == "g" else (item[1], item[2])


def report(formulas, ours, theirs, fonts, tolerance, show):
    """A record for each setting of each formula, printed as they are made."""
    records = []
    for subject, name, _, _, styles in formulas:
        for size in SIZES:
            for style, _ in styles:
                key = (name, style, size)
                if key not in ours or key not in theirs:
                    continue
                differences, pairs, width = compare(ours[key], theirs[key], fonts)
                worst = max(differences, key=lambda d: d[0], default=(0.0, "nothing set", None, None))
                beyond = [d for d in differences if d[0] > tolerance]
                first = min(beyond, key=lambda d: place(d[2] or d[3]), default=None)
                records.append({
                    "subject": subject, "name": name, "style": style, "size": size,
                    "largest": worst[0], "where": worst[1], "first": first[1] if first else "",
                    "width": width, "same": not beyond and abs(width) <= tolerance,
                    "script_forms": sum(1 for d in differences if d[1].startswith("script form")),
                })
                if show:
                    print(f"\n{name} {style} {size}pt  width {ours[key][1][0]:.3f}, TeX {theirs[key][1][0]:.3f}"
                          f" ({width:+.3f})")
                    for d in sorted(differences, key=lambda d: place(d[2] or d[3])):
                        x, y = place(d[2] or d[3])
                        print(f"  {'*' if d[0] > tolerance else ' '} {x:9.3f} {y:9.3f}  {d[1]}")
    return records


def number(value):
    return "  glyph" if value == float("inf") else f"{value:7.3f}"


def measure(formulas, program, home, folder, fonts, script_forms, preamble=""):
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        tex = pool.submit(set_with_tex, formulas, folder, fonts, script_forms, preamble)
        texish = [pool.submit(set_with_texish, formulas, folder, fonts, program, home, size) for size in SIZES]
        theirs, tex_failed, lacking = tex.result()
        ours, failed = {}, {}
        for one in texish:
            items, errors = one.result()
            ours.update(items)
            failed.update(errors)
    return ours, theirs, failed, tex_failed, lacking


SELF_TEST = r"""
test-same      \bigl(\sqrt{ab}+\frac{x}{y}
test-shift     a2+c ==> a\mathord{\text{\hspace{0.02pt}}}2+c
test-variant   \bigl(x ==> \Bigl(x
test-character x+y ==> x-y
"""


def self_test(program, home, folder, fonts):
    """Sets formulas that are not the same in the two on purpose, and moves glyphs of one that is."""
    path = os.path.join(folder, "self-test.txt")
    with open(path, "w") as f:
        f.write(SELF_TEST)
    formulas = corpus(files=[path])
    ours, theirs, failed, tex_failed, _ = measure(formulas, program, home, folder, fonts, True)
    if failed or tex_failed:
        sys.exit(f"the self-test could not be set: {failed} {tex_failed}")
    checks = []

    def largest(name, change=lambda items: items):
        key = (name, "inline", 10)
        items, box = theirs[key]
        return compare((change(items), box) if name == "test-same" else ours[key], theirs[key], fonts)

    def moved(by):
        def change(items):
            i = max(k for k, item in enumerate(items) if item[0] == "g")
            g = items[i]
            return items[:i] + [("g", g[1], g[2] + by[0], g[3] + by[1], g[4])] + items[i + 1:]
        return change

    def swapped(items):
        i = next(k for k, item in enumerate(items) if item[0] == "g" and item[1] in fonts.math.variant_of)
        g = items[i]
        base = fonts.math.variant_of[g[1]][0]
        return items[:i] + [("g", base, *g[2:])] + items[i + 1:]

    top = lambda result: max(d[0] for d in result[0])
    checks.append(("the same set twice has no difference", top(largest("test-same")) == 0.0))
    for by in [(0.02, 0.0), (0.0, -0.02)]:
        checks.append((f"one glyph moved by {by} is seen as 0.02",
                       abs(top(largest("test-same", moved(by))) - 0.02) < 1e-6))
    checks.append(("another size of a glyph is seen", top(largest("test-same", swapped)) == float("inf")))
    shifted = largest("test-shift")
    two, plus = [next(d for d in shifted[0] if d[2] and d[2][1] == key)
               for key in (fonts.math.char_to_glyph[ord("2")], fonts.math.char_to_glyph[ord("+")])]
    a = next(d for d in shifted[0] if d[2] and d[2][1] == fonts.math.char_to_glyph[0x1D44E])
    checks.append((f"a glyph texish sets 0.02pt further right is seen so ({a[0]:.4f}, then {two[0]:.4f}, {plus[0]:.4f})",
                   a[0] < 1e-4 and abs(two[0] - 0.02) < 1e-4 and abs(plus[0] - 0.02) < 1e-4))
    checks.append(("a larger fence set by texish is seen", top(largest("test-variant")) == float("inf")))
    checks.append(("another character set by texish is seen", top(largest("test-character")) == float("inf")))
    for words, good in checks:
        print(("ok    " if good else "FAILS ") + words)
    return all(good for _, good in checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--engine", default="texish", help="the texish to run (default: the one on PATH)")
    parser.add_argument("--home", default=os.environ.get("TEXISHHOME", "/opt/homebrew/opt/texish/share/texish"),
                        help="its TEXISHHOME, which has the fonts")
    parser.add_argument("--only", metavar="REGEX", help="only the formulas whose name this finds")
    parser.add_argument("--corpus", metavar="FILE", action="append", help="this file of formulas instead of the corpus")
    parser.add_argument("--formula", metavar="TEXT", help="this formula instead of the corpus, all of it shown")
    parser.add_argument("--whole", action="store_true", help="the --formula is a whole display with its environment")
    parser.add_argument("--show", action="store_true", help="list every glyph and rule of each")
    parser.add_argument("--no-script-forms", action="store_true",
                        help="have LuaLaTeX set scripts without the font's forms for them (its ssty feature)")
    parser.add_argument("--math-font", metavar="FILE", help="the font of the formulas instead of Latin Modern Math")
    parser.add_argument("--mathcal", metavar="FEATURE", help="its feature that has the letters of \\mathcal, as ss03")
    parser.add_argument("--mathscr", metavar="FEATURE", help="its feature that has the letters of \\mathscr, as ss01")
    parser.add_argument("--preamble", metavar="FILE",
                        help="TeX code read before the formulas: give LuaLaTeX a fault of texish, and the formulas "
                             "it explains agree")
    parser.add_argument("--tolerance", type=float, default=0.01, help="what counts as a difference, in points")
    parser.add_argument("--out", metavar="FOLDER", help="where to leave the files and results.json")
    parser.add_argument("--self-test", action="store_true")
    options = parser.parse_args()

    began = time.time()
    engine = subprocess.run(["which", options.engine], capture_output=True, text=True).stdout.strip() or options.engine
    folder = os.path.abspath(options.out) if options.out else tempfile.mkdtemp(prefix="math-shakedown-")
    os.makedirs(folder, exist_ok=True)
    program = tracer.traced(engine, os.path.join(tempfile.gettempdir(), "math-shakedown-engines"))
    hands = {name: value for name, value in [("mathcal", options.mathcal), ("mathscr", options.mathscr)] if value}
    if hands and not options.math_font:
        parser.error("--mathcal and --mathscr are of a font that --math-font names")
    fonts = Fonts(options.home, options.math_font, hands)
    if options.self_test:
        sys.exit(0 if self_test(program, options.home, folder, fonts) else 1)
    styles = [(WHOLE, "")] if options.whole else STYLES
    formulas = ([("", "formula", options.formula, options.formula, styles)] if options.formula
                else corpus(options.only, options.corpus))
    preamble = ""
    if options.preamble:
        with open(options.preamble) as f:
            preamble = f.read()
    ours, theirs, failed, tex_failed, lacking = measure(formulas, program, options.home, folder, fonts,
                                               not options.no_script_forms, preamble)
    # where the font has not all the characters texish takes them from another, and there is nothing to compare with
    ours = {key: value for key, value in ours.items() if " ".join(map(str, key)) not in lacking}
    show = options.show or options.formula is not None
    records = report(formulas, ours, theirs, fonts, options.tolerance, show)
    with open(os.path.join(folder, "results.json"), "w") as f:
        json.dump(records, f, indent=0)
    if not show:
        subject = None
        for r in records:
            if r["subject"] != subject:
                subject = r["subject"]
                print(f"\n{subject}")
            if r["same"]:
                continue
            print(f"  {number(r['largest'])}  {r['name']:<24} {r['style']:<8}{r['size']:3}  "
                  f"width {r['width']:+.3f}  {r['where']}" + (f"  FIRST {r['first']}" if r["first"] != r["where"] else ""))
    print()
    for name, why in failed.items():
        print(f"texish cannot set {name}: {why}")
    for text, why in tex_failed.items():
        print(f"LuaLaTeX cannot set {text}: {why}")
    lost = {}
    for text, characters in lacking.items():
        lost.setdefault(text.split()[0], set()).update(characters)
    for name, characters in lost.items():
        print(f"the font has not all of {name}: {' '.join(sorted(characters))}")
    same = sum(r["same"] for r in records)
    print(f"{len(formulas)} formulas, {len(records)} settings compared: {same} the same within "
          f"{options.tolerance}pt, {len(records) - same} not; {time.time() - began:.0f} s; files in {folder}")


if __name__ == "__main__":
    main()

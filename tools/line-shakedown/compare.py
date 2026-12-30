#!/usr/bin/env python3
"""Compares the lines texish breaks paragraphs into with LuaTeX's: the same font, patterns and parameters."""

import argparse
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MEASURES = [1.2, 1.4, 1.6, 1.8, 2.0, 2.5, 3.0, 4.0, 5.0]

# What each way of breaking sets, as (name, value). The names are the same in TeX and in texish, but for those in OURS.
WAYS = {
    "plain": [],
    "whole words": [("hyphenpenalty", "10000")],
    "sloppy": [("tolerance", "9999"), ("emergencystretch", "30pt")],
    "no first pass": [("pretolerance", "-1")],
    "ragged": [("rightskip", "0pt plus 20pt"), ("spaceskip", "3.33pt")],
}

# Ragged as LaTeX's package ragged2e has it. In texish the margin stretches without limit and is weighed as if it did not.
OURS = {"ragged": [("rightskip", "0pt plus 1fil"), ("raggedstretch", "20pt")]}


def cases(paragraphs):
    return [(way, n, measure) for way in WAYS for n in range(len(paragraphs)) for measure in MEASURES]


# Has TeX read the patterns that texish has, as those of a language of its own.
PATTERNS = """
return function(name)
  local file = io.open(name)
  local text = file:read('*a'):gsub('%%[^\\n]*', '')
  file:close()
  local own = lang.new()
  own:patterns(text:match('\\\\patterns%s*(%b{})'):sub(2, -2))
  local words = text:match('\\\\hyphenation%s*(%b{})')
  if words then own:hyphenation(words:sub(2, -2)) end
  tex.count[200] = own:id()
end
"""


def tex_source(paragraphs, font, patterns):
    pages = []
    for way, n, measure in cases(paragraphs):
        sets = "".join(f"\\{name}={value} " for name, value in WAYS[way])
        pages.append(f"\\one{{{measure * 72:.1f}pt}}{{{sets}}}{{{paragraphs[n]}}}")
    return (
        "\\input luaotfload.sty\n"
        "\\outputmode=1 \\pagewidth=600pt \\pageheight=2000pt \\hoffset=-60pt \\voffset=-60pt \\vsize=1800pt\n"
        f"\\font\\body=\"[{font}]:mode=node;+kern;+liga;\" at 10pt\n"
        f"\\directlua{{dofile('patterns.lua')('{patterns}')}}\n"
        "\\nopagenumbers \\raggedbottom \\parindent=0pt \\frenchspacing \\body \\baselineskip=12pt\n"
        "\\tolerance=200 \\pretolerance=100 \\hyphenpenalty=50 \\exhyphenpenalty=50 \\hbadness=10000 \\hfuzz=100pt\n"
        "\\def\\one#1#2#3{{\\language=\\count200 \\lefthyphenmin=2 \\righthyphenmin=3 \\hsize=#1 #2\\noindent #3\\par}\\vfil\\eject}\n"
        + "\n".join(pages) + "\n\\bye\n")


def texish_source(paragraphs):
    pages = []
    for way, n, measure in cases(paragraphs):
        sets = "".join(f"\\{name}={value} " for name, value in OURS.get(way, WAYS[way]))
        pages.append(f"{{\\set hsize {{{measure * 72:.1f}}}{sets}\\noindent {paragraphs[n]}\\par}}\\newpage")
    return ("\\set paperwidth {600}\\set paperheight {2000}\\set vsize {1800}\\raggedbottom"
            "\\setmainfont{lmroman}\\fontsize{10}\\set frenchspacing {1}\\set hbadness {10000}\\selectlanguage{en-us}\n"
            + "\n".join(pages) + "\n")


def lines_of(pdf):
    """The lines of each page, without their spaces, which a reader of PDFs has to guess."""
    text = subprocess.run(["pdftotext", "-raw", pdf, "-"], capture_output=True, text=True, check=True).stdout
    pages = text.split("\f")[:-1]
    ligatures = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl", "’": "'", "\u00ad": "-", "‐": "-"}
    clean = lambda line: re.sub(r"\s", "", "".join(ligatures.get(c, c) for c in line))
    return [[clean(line) for line in page.split("\n") if line.strip()] for page in pages]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", default="texish", help="the texish to run")
    parser.add_argument("--home", help="its TEXISHHOME")
    parser.add_argument("--font", required=True, help="lmroman10-regular.otf, as that texish has it")
    parser.add_argument("--corpus", default=os.path.join(HERE, "corpus.txt"))
    parser.add_argument("--show", action="store_true", help="print the lines of each that differs")
    options = parser.parse_args()
    with open(options.corpus) as f:
        paragraphs = [" ".join(p.split()) for p in f.read().split("\n\n") if p.strip()]
    with tempfile.TemporaryDirectory() as folder:
        def write(name, source):
            with open(os.path.join(folder, name), "w") as f:
                f.write(source)
        patterns = os.path.join(ROOT, "hyphenation", "hyph-en-us.tex")
        write("patterns.lua", PATTERNS)
        write("tex.tex", tex_source(paragraphs, os.path.abspath(options.font), patterns))
        write("ours.texish", texish_source(paragraphs))
        done = subprocess.run(["luatex", "-interaction=nonstopmode", "tex.tex"], cwd=folder, capture_output=True, text=True)
        if not os.path.exists(os.path.join(folder, "tex.pdf")):
            raise SystemExit(done.stdout[-3000:])
        env = dict(os.environ, **({"TEXISHHOME": options.home} if options.home else {}))
        done = subprocess.run([options.engine, "ours.texish"], cwd=folder, capture_output=True, text=True, env=env)
        if not os.path.exists(os.path.join(folder, "ours.pdf")):
            raise SystemExit(done.stderr[-3000:])
        theirs, ours = lines_of(os.path.join(folder, "tex.pdf")), lines_of(os.path.join(folder, "ours.pdf"))
    wanted = cases(paragraphs)
    if len(theirs) != len(wanted) or len(ours) != len(wanted):
        raise SystemExit(f"{len(wanted)} paragraphs, but {len(theirs)} pages of TeX's and {len(ours)} of texish's")
    for way in WAYS:
        group = [i for i, case in enumerate(wanted) if case[0] == way]
        differ = [i for i in group if theirs[i] != ours[i]]
        print(f"{way}: {len(group) - len(differ)} of {len(group)} agree")
        for i in differ:
            _, n, measure = wanted[i]
            print(f"  {measure}in, paragraph {n + 1}: {paragraphs[n][:40]}")
            if options.show:
                width = max(map(len, theirs[i]))
                for k in range(max(len(theirs[i]), len(ours[i]))):
                    a = theirs[i][k] if k < len(theirs[i]) else ""
                    b = ours[i][k] if k < len(ours[i]) else ""
                    print(f"    {'  ' if a == b else '* '}{a:{width}}  {b}")


if __name__ == "__main__":
    main()

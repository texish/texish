# Requests

Reports and wishes from documents set with the earlier engine, to be met here. A row is removed when its
change is on `dev`.

| From | Request |
|---|---|
| texish | The ISBN price add-on has not been read by a real scanner |
| "What We Meant" | SVG drawings: `\includegraphics` reads a plain SVG as vectors (all path commands, rect with rx, circle, ellipse, line, polyline, polygon, `g` with what it hands down, transform, viewBox), scaled by width: and height:, and the same drawing can be placed inside a `\picture` at a point and a scale. Until then the message for an SVG says that the format is not read, and not that a PNG is broken |

## LaTeX's names for what comes from plain TeX or LaTeX

Decided 2026-12-29, not begun. **A command or feature that comes from plain TeX or LaTeX gets LaTeX's name**, since that is
the one most users of TeX know. It goes before the decision of the earlier engine (`da67146` there) to take LaTeX's names
of the text commands away. What is texish's own keeps its own name.

**This is a renaming, to make the way from LaTeX to texish easier. It does not recreate LaTeX**: what a command does and can do
in texish stays, and commands of LaTeX that texish has nothing for are a matter of their own, [below](#features-of-latex-that-texish-has-not).

**The present names go** (decided 2026-12-29): `\bold` and the others are removed, not kept beside LaTeX's.

**A command takes LaTeX's way of writing its arguments with its name** (decided 2026-12-29), so `\newcommand{\greet}[2][Ann]{…}`,
`\geometry{margin=1in}` and `\rule{60pt}{1pt}` work as written. This probably needs changes in the engine, to be designed first:
options in brackets, with `=` and commas, for built-in commands, most of which take `name:value` without brackets; and
`#1` in the body of a `\newcommand`, while `#` is printed in text.

**Where plain TeX and LaTeX each have a name, LaTeX's is the one** (decided 2026-12-29): `\vspace` and not `\vskip`, `\newcommand`
and not `\def`. What `\def` can do beyond LaTeX, parameters with names and options with defaults, `\newcommand` can do then.
A command of plain TeX for which LaTeX has no other name, as `\kern` or `\hbox`, keeps its name.

Known cases, from the table "What differs from LaTeX" in [for-ai-models.md](for-ai-models.md). It is a start and no full list: all of
[the commands](reference/commands.md), the settings and the packages are to be gone through.

| Now | LaTeX's |
|---|---|
| `\bold` `\italic` `\slanted` `\smallcaps` | `\textbf` `\textit` `\textsl` `\textsc` |
| `\mono` `\sans` `\serif` | `\texttt` `\textsf` `\textrm` |
| `\vskip` `\hskip` | `\vspace` `\hspace` |
| `\vrule width:… height:…` for a box of ink | `\rule{…}{…}` |
| `\include{part.texish}` | `\input{part}`; LaTeX's `\include` begins a new page |
| `\use{name}` | `\usepackage{name}` |
| `\def name …` | `\newcommand`, `\renewcommand` |

With the names go the packages, the reference, `for-ai-models.md`, the examples, the grammars and the tests.

## Features of LaTeX that texish has not

Wished 2026-12-29, not begun. Those that could arguably be in the engine are to be reconsidered, one by one. **The engine is
largely agnostic of style, so only a command that is very general goes into it.** One that brings a look or a kind of document
with it belongs in a package, or is left out.

First candidates, with a proposal for each, not decided:

| Feature | Proposal |
|---|---|
| `\definecolor` | engine: a name for a color, in any document |
| `\framebox` with a width and a position | engine: `\fbox` and `\makebox` are there |
| `\DeclareMathOperator` | engine: a name for an operator, beside `\operatorname` |
| `\clearpage` | engine: a new page after all floats that wait |
| `\pagestyle`, `\thispagestyle` | the package `document`: they choose the look of heads and feet |

## Choosing the typefaces of a document

Wished 2026-12-29, not begun. **One general way to choose the serif, the sans-serif and the monospaced typeface of a document**,
under LaTeX's names (`\setmainfont`, `\setsansfont`, `\setmonofont` of `fontspec`), with the headings, page numbers and all else that
packages set following the text unless told otherwise.

Now `\font` or `\typeface` changes the text alone, and `\def docfont` and `\def headingfont` of the package `typefaces` the rest;
`monofont` chooses the monospaced letters, but `\sfdefault` is used only for a typeface without sans-serif letters of its own.

To be considered with it, as LaTeX has them and the reference of texish names none:

- a math font of the document's choice, any OpenType one, as with `unicode-math`; formulas are set in Latin Modern Math;
- which file of a family is its bold or its italic, with features and a scale for the family, in one command, where `\loadfont`
  takes one file at a time;
- optical sizes: another cut of a typeface for small and for large type;
- LaTeX's names for the single changes, `\fontfamily` and `\fontsize{11}{13}\selectfont`, which belong to the renaming above.

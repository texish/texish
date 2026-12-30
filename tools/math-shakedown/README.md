# math-shakedown

Compares how texish sets 1286 formulas with how TeX does, glyph by glyph.

    python3 tools/math-shakedown/compare.py --engine PATH --home DIR
    python3 tools/math-shakedown/compare.py --only '^sqrt' --show
    python3 tools/math-shakedown/compare.py --formula '\sqrt{b^2-4ac}'
    python3 tools/math-shakedown/compare.py --math-font FILE --mathscr ss01
    python3 tools/math-shakedown/compare.py --self-test

`PATH` is a built texish (without it, the one on `PATH`) and `DIR` its `TEXISHHOME`. `--help` lists the rest. The
whole corpus takes about five seconds. It needs a Mac with TeX Live, Homebrew's cairo and Apple's command line tools,
and Python 3 with nothing added.

## What is measured

Each formula is set inline and displayed, at 10pt and at 20pt, by LuaLaTeX with unicode-math and by texish, both in
Latin Modern Math from the same font file. Displayed means `\displaystyle`. From both come the glyph index, place and
size of every glyph and the place and size of every rule, from the origin of the formula and its baseline. For each
formula that differs the report has the largest difference, in points, and the glyph or rule that has it; `FIRST` is
the leftmost that differs, which is often nearer the cause. `glyph` stands for another glyph or one too many or few.
`results.json` in the folder `--out` names has it all.

A formula in a file of `corpus/displays/` is a whole display with its environment, `\begin{align}…\end{align}`. It is set
at both sizes on a measure of 30 times the size, between a line of text above and one below, and places are counted
from the line above: so its place on the page, the distances of its lines and its numbers are compared too.
`--formula TEXT --whole` does it for one.

- LuaTeX's come from its node lists (`dump.lua`), exact to 1/65536pt.
- texish's come from what it hands to cairo (`tracer.py`), to a millionth of a point: a copy of the engine is linked to
  Homebrew's `libcairo-trace`. A PDF will not do, since cairo leaves out moves under 3/1000 em.

`--math-font FILE` has both set the formulas in that font, with `--mathcal` and `--mathscr` for the features that have its two hands. Its words are in Latin Modern
Roman still, and scripts are the parts of the size that its constants say. LuaLaTeX sets nothing for a character that the font lacks, where texish takes another font: such
formulas are named and not compared.

`--self-test` proves that a shift of 0.02pt and a changed glyph are seen, both in the comparison and in what texish
sets.

`--preamble FILE` reads TeX code before the formulas. Give LuaLaTeX a fault of texish there, and the formulas which that
fault explains agree; what still differs has another cause.

`--no-script-forms` has LuaLaTeX set scripts without the font's own forms for them (OpenType's `ssty`). An engine that
does not know them differs in every script, which hides the rest.

## The corpus

A line of `corpus/*.txt` is a name and a formula, and after ` ==> ` the formula for texish where that has to be written
otherwise. A `##` line begins a subject.

| Appendix G of The TeXbook | Formulas |
|---|---|
| 5, 6, 20: classes, `Bin` turned to `Ord`, spaces | 08-spacing: every pair of the classes, in text and in script style |
| 8: `\vcenter` | 07-arrays |
| 9, 10: `\overline`, `\underline` | 06-accents, "Lines and braces" |
| 11: radicals | 01-radicals |
| 12: accents | 06-accents |
| 13, 13a: large operators and limits | 04-operators |
| 14, 17: letters, kerns, italic correction | 09-letters, 02-scripts |
| 15a to 15e: fractions | 03-fractions; 13-over has `\over` beside `\frac` in the four styles, and all that a numerator may hold |
| 18a to 18f: scripts | 02-scripts |
| 19: `\left`, `\right` | 05-delimiters |

`11-structures` has what amsmath adds that is made of these: `\smash`, `\sideset`, `\hdotsfor`, `\varinjlim` and its
kin, `\substack`, `\boxed` and the space after dots. `displays/01-lines` has the environments of displays.

Rules 1, 2, 4, 7, 16, 21 and 22 have no formulas made for them: `\nonscript`, `\mathchoice`, line breaks and what TeX
does at the end of a list. `12-styles` has changes of style (3) in the middle of a formula, and they occur throughout.

## Where LuaTeX is not the measure

TeX's rules are the measure, and LuaTeX stands for them. It departs from TeX82 in these:

- **Accent over an accent.** LuaTeX hands the attachment point of the letter on to the outer accent; TeX82 centres it.
- **Width of an operator with `\limits`.** LuaTeX adds the italic correction to an advance that in this font has it
  already.
- **A style before `\middle`** ends at it. LuaTeX sets what follows in the style of the fences too, but with the spaces of the
  style before it, and has a thin space between the fence and an operator. pdfTeX has neither.
- **Built delimiters.** LuaTeX stretches the overlaps to the height wanted, as OpenType's `MATH` chapter has it; TeX82
  has fixed pieces.
- **Italic corrections inside words.** LuaTeX has the correction after every letter of `\log` and `\mathrm{diff}`. TeX82 has
  it after the last alone (section 752 makes the others text characters, which have none in a font with a space). The
  font has no kerns.
- **A rule in a script.** `x^{\overline y}`: the rule is as wide as the script and its `\scriptspace`, by accident, in
  TeX82 too.
- `\substack` and `smallmatrix`: where `lualatex-math` is not installed an empty package stands in for it, and amsmath
  takes their measures from the wrong place.
- **The fences of `\binom` in a script.** amsmath sets them in text style, so about the axis of the text. TeX82 has them
  about that of the script (`\atopwithdelims`), 0.75pt lower in a script and 1.25pt in the script of a script.
- **Rules between columns.** LaTeX has one for each row, and the rule of an `\hline` fills the gap. texish has one over all
  the rows, which covers the same.
- **`split` of one line** in an `equation` stands 1.45pt lower and takes 3pt more, by accident: amsmath sets a
  second, empty line there. texish sets it as the equation it is.
- **`multline` of one line** has its spaces stretched over the measure, by accident. texish sets an equation.
- **`\sideset` in a line.** amsmath sets its operator at the size of a display always; texish at that of the style, as
  any other. The corpus has it in display style, after a letter: amsmath begins with an empty atom, so that there is a
  thin space before it at the beginning of a formula and after a relation too. Scripts after an integral with corners go
  above and below in amsmath, and limits wider than the operator run into what is before it. In texish neither.
- **The frame of `\boxed`** has its sides between the top and the bottom rule in TeX, and in texish they reach over
  both, which draws the same.
- **`\varinjlim` and `\varprojlim`** are underlined with an arrow of the font made for that. amsmath makes one of a minus
  and an arrow.
- **`\xrightarrow` in a script.** amsmath measures what is over the arrow in the size of a script always, so that in a script,
  as in a fraction in a line, the arrow is longer than what is set over it needs.
- **`aligned` of one line** is 10pt wider at the right.
- **An `align` with less than 10pt to share out** beside a numbered line. amsmath centres that line in what its number leaves, though the display moves towards the numbers by that: a
  wider line may run over the margin, or one that has a number up to it. texish never moves one towards them. `room-align-cramped` has it in STIX Two Math.

Unicode-math chooses other characters than texish for `\bullet` and `\perp`, which look the same, and for `:`. That one is
the ratio sign, centred on the axis, and TeX has the colon of the text.

In fonts that have more tables than Latin Modern Math, as Garamond-Math and STIX Two Math, it departs from the chapter on `MATH` in the OpenType specification too:

- **Kerns at the corners.** The specification has two heights at which a script and its base may meet, and the lesser of the two sums is the kern. LuaTeX takes that at the edge of the script
  alone, so that the 1 of `f_1` in STIX Two Math stands further right. And of a script of several signs, `x_{ij}`, it takes the kern of the first; of a fraction, or under a sign that is
  built, that of neither. texish has the kern of each that is one glyph, and none for what is not, as the specification allows.
- **Large operators whose foot is above the baseline**, as ⋃ in STIX Two Math: LuaTeX centres them as though they reached down to it.
- **The empty set.** Unicode-math has U+2205 for `\emptyset` too, and texish the zero with a stroke, where the font has one.
- **Fences and roots in a script.** LuaTeX takes the font's form for scripts where it is large enough. texish takes the first of the font's sizes, which in Latin Modern Math has the same measures.

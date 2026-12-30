# Marks in the margin

A design for character protrusion, also called optical margins. A comma, a full stop, a hyphen or a quotation mark at the end of a line goes a little way into
the margin, and so do letters that leave much white at their side, as A, T and V. Measured with a ruler the edge of the column is no longer straight; to the
eye it is. **It is on by default.**

```texish
\microtypesetup{protrusion=false}
```

The names are those of LaTeX's package microtype, where texish has the same idea. The amounts are texish's own: they are reckoned from the letters of the font, so
that every font has them, also one that a document brings. This page uses the names of the design for [LaTeX's names](latex-names.md) and of that for [typefaces](document-typefaces.md).
It is built after these, in one release with the optical sizes of Latin Modern, since both change where lines break.

What is said here to be tested was tested on a prototype of 340 lines, made on texish 0.0.4, which is not part of the engine.

## 1. In the engine

**The amounts belong to the measuring of a line, not to a shift after it is set.** The breaker weighs whole paragraphs. A comma that hangs by 1.5pt gives its line
1.5pt more room, and whether a word still fits depends on that.

A line that begins at one item and ends at another is as wide as what is between them, less two amounts: `left` of what it begins with, `right` of what it ends with. In
`texish/layout/optimal.avin` there are places for both already. `Ending.extra` is what a break adds to the line it ends, as a hyphen does, and `Ending.opening`
what it puts before the next line. The one becomes less by `right`, the other by `left`. So the loop of the solver, its list of active breaks and its costs stay as they are.

When the line is set, `LineBreaker.packed` puts a negative kern of the same size beside its first letter and its last. The box of the line stays as wide as the measure, and only
the ink goes past it. TeX's `\protrudechars=2` works in the same way.

**What a line ends with** is the last thing in it that shows:

| At the edge | What hangs |
|---|---|
| text | the glyph that is drawn there. A small capital, an old-style figure and a ligature each have an amount of their own, since the glyph is asked and not the character |
| a letter with a mark on it, `é` | the letter; the mark is passed over |
| a hyphen from hyphenation, from `\-` or `\discretionary` | that hyphen. After a break in a ligature, `ef-ficient`, the letters that begin the next line count for that |
| a full stop and a quotation mark, `he said.”` | the quotation mark. Only one character hangs: what stands inside of it is covered by it |
| a kern, an italic correction | passed over. The amount is that of the glyph from the end of its own width; the room for the slant stays |
| a mark of a footnote, `lantern.²` | the raised figure, by the rule of its glyph; it is nearly nothing, and the full stop stays in |
| a link, underlined text | the text in it, and the line below goes with it |
| a change of color, a point for a label, a penalty | passed over, as all that shows nothing |
| a box, an image, a rule, a formula | nothing. The edge of a box is an edge that the document has made. A comma after a formula, `$x$,`, is text and hangs |
| a label that hangs beside an item | passed over: it has no width. The first line of an item and those below it have one edge |
| the indent of a paragraph, `\hspace` | nothing: what follows is not at the margin |

**Text read from the right** needs no rule of its own. The amounts are for the left and the right of a glyph, and a Hebrew line ends at its left. Tested: the comma and the full
stop hang there. Where a line ends in words that run the other way, the letter that is read last is not the one at the edge. There nothing hangs at that end, in the
breaker as in the line, so that both have the same width.

**Chinese and Japanese are left alone.** A line ends there with the mark itself, without the empty half of its square, as JLREQ has it, and that brings its
ink to the edge. Putting `。` and `、` wholly outside, which some Japanese houses do, is another custom and would be a setting of `cjk`. So nothing hangs that is an ideograph, a
kana, Hangul, or a glyph as wide as its square, as the `’` in Noto Serif CJK is. A Latin word in such text hangs as elsewhere.

**Other scripts.** The marks of all scripts hang, `،` and `۔` and the maqaf among them. Letters hang in Latin, Greek and Cyrillic only. The rule for letters compares them with n and
H; which letter it would be in Arabic or Devanagari, whose letters join or have a line along the top, is to be said by one who reads them.

## 2. The amounts

### What fonts say

OpenType has the features `opbd`, `lfbd` and `rtbd` for this. **None of the fonts here has them**: none of the 234 in the font folder of texish, none of the 74
OpenType fonts of this TeX installation, none of the 787 of macOS, of which five have Apple's own table `opbd`. So texish does not read them. If one is ever met,
its amounts would come before the rule below.

### Two ways

| | A table for each typeface | Reckoned from the outlines |
|---|---|---|
| who has done it | microtype: about 90 pairs of numbers for the upright Latin Modern Roman | no engine that we know |
| of our 40 or so typefaces | microtype has Latin Modern Roman, New Computer Modern, EB Garamond and Charis | all |
| a font of the document | nothing, or a table made for another | the same as ours |
| bold, small capitals, old-style figures, accents | tables of their own | nothing to add |
| italics | tables of their own, since the letters lean out of their width | the ink is asked, wherever it is |
| who decides | the eye of one person, letter by letter | a rule, and the document where it wants another amount |

**The outlines win.** What a table would have to show for its work is a better look, and there was no difference to be seen in the trials.

### The rule

**1. A light mark hangs by its middle.** The margin goes through the middle of its ink. Light marks are

`. , : ; · …`, the hyphens, `– —`, `' " ‘ ’ ‚ “ ” „ ‹ › « »` and their like in other scripts.

Of two marks side by side, `”` or `»`, the outer one counts, and of a dash as much as of the font's hyphen. A long dash has its middle far inside the line, and would leave a hole.

**2. A letter hangs by half of the white that it has more than a stem has.** At each height from the baseline to the top of the letter, the white is the distance from its edge to its ink, and
counts at most half the height of an x: what is deeper is inside the letter. The mean of that, less the mean for n and H in the same font, is halved. It is never
less than nothing, so no letter is moved in. Figures, brackets, `!`, `?` and all other signs go by this rule.

```text
A   left  0.038 em     T   left  0.023 em     n, H, l, o   0
V   left  0.035 em     k   right 0.029 em     E, B         0.01 or less
```

There are three constants in it, and none was fitted to a table: the middle, the half, and the half of an x for the depth. Left free, the factor that
brings the white nearest to the tables of microtype is 0.4.

**Compared with the tables**, in thousandths of an em:

| | `.` | `,` | `:` | `-` | `’` at the end | A | V | W | k right | t right |
|---|---|---|---|---|---|---|---|---|---|---|
| Latin Modern Roman, rule | 139 | 134 | 139 | 189 | 132 | 38 | 35 | 31 | 29 | 26 |
| microtype | 195 | 139 | 139 | 166 | 111 | 38 | 38 | 51 | 26 | 27 |
| EB Garamond, rule | 115 | 129 | 123 | 137 | 120 | 33 | 28 | 29 | 27 | 9 |
| microtype | 138 | 115 | 99 | 137 | 97 | 35 | 34 | 46 | 23 | 22 |
| Charis SIL, rule | 151 | 161 | 151 | 160 | 112 | 35 | 37 | 24 | 33 | 19 |
| microtype | 168 | 140 | 112 | 160 | 99 | 34 | 33 | 47 | 27 | 17 |

Of the letters and figures in these three, 292 of 372 amounts are within 0.015 em of the table, 0.15pt in type of 10 points. In the tables most of them are 50 thousandths of the width of a letter,
whatever the letter: a guess that is good enough. The largest difference is in dashes, where the tables have 0.3 em and the rule 0.13.

**In all fonts that texish knows** the rule was reckoned for the letters, figures and four marks. A full stop hangs by 0.09 to 0.21 em, in the
script face MonteCarlo by 0.04; a hyphen by 0.10 to 0.27; no letter by more than 0.09 em, L in the light sans-serifs. There is no face for which
an amount has to be corrected.

**Nothing in a monospaced font hangs.** Its characters stand in columns.

microtype is under the LaTeX Project Public License 1.3c, which would allow its tables to be used under other names. No number is taken from it; the tables were read to compare with.

## 3. Where it applies

**One rule: every line that the paragraph breaker makes, and nothing else.**

| Place | | Why |
|---|---|---|
| body text, footnotes, quotations, captions, theorems | yes | it is what this is for |
| headings, titles | yes | a quotation mark at the head of a large title is where a hole is seen most |
| lists | yes | the edge of an item is an edge |
| ragged text | yes | its straight side is an edge. At the other the widest lines end where the letters do |
| centered text | yes, at both ends | a line is centered by its letters, and not by its letters and a comma |
| narrow columns, `multicols` | yes | the most lines with hyphens. 0.2 em is little beside any gap between columns |
| beside figures and initials | yes | the gap there is wide enough too |
| the cells of a table that have paragraphs, `p{…}` and `X` | yes | the same |
| other cells, `\hbox`, `\mbox`, `\makebox`, drawings | no | no line is broken. The width of a box is what the document reckons with |
| a line that has something in it that stretches without limit: `\hfill`, leaders, the lines of the contents | no, at neither end | it is a row, set by hand. What only fills the end of a short line, as after `\\`, does not count. The page numbers of the contents stand in a column, and the 1 of 11 would leave it |
| listings, `verbatim`, `\texttt` at an edge | no | monospaced |
| verse | yes | the custom is older than this: an opening quotation mark hangs, and the lines stand under the first letter |
| heads, feet, page numbers | no | they are such rows, or boxes |

The last line of a paragraph hangs at its beginning; at its end there is nothing to see.

## 4. What the user writes

```texish
\microtypesetup{protrusion=false}                                // for the document, or to the end of the group
\microtypesetup{factor=800}                                      // four fifths of all amounts
{\microtypesetup{protrusion=false} This paragraph is measured.\par}
```

- **A paragraph has what holds where it ends**, as for `\raggedright` and `\tolerance`. So a group for one passage has its `\par` inside.
- `protrusion` is a switch, `true` or `false`; `factor` is a number of thousandths, 1000 by itself, and holds for all amounts. Both are microtype's, with its meaning. Its other options are for things that
  texish does not have, and are an error that says so.
- **`\usepackage{microtype}` is an error** that says to leave the line out, since texish does this by itself, and names `\microtypesetup`.

**Amounts for a font** are an option of the family, beside `Numbers` and `Scale`:

```texish
\setmainfont{EB Garamond}[Protrusion={A={50,50}, r={,30}, {,}={,500}}]
\setsansfont{Alegreya Sans}[Protrusion=false]
```

The numbers are microtype's: the left and the right, in thousandths of the width of the character, so that its tables can be copied. What is left empty, and every character that is
not named, has what the rule gives. A letter with an accent goes with the letter, unless it is named itself. `\addfontfeatures{Protrusion=…}` does the same for a passage, and the description of a typeface may have
`protrusion { A = [50, 50] }`. The document holds over the description, and the description over the rule.

`\SetProtrusion{…}{…}` is an error that shows the option. Its first argument, which finds fonts by encoding, family, series, shape and size, has no use where a family is named directly.
`\lpcode` and `\rpcode` are unknown, as other primitives of pdfTeX.

**One place only**: `\mbox{}` at the end of a line does not stop the comma before it, since what shows nothing is passed over. There is no command for this until someone needs one.

## 5. What it does to what is there

- **Justified text.** Most pages keep their lines, and a few paragraphs break elsewhere. On the sample page in Latin Modern one break of 37 lines moves. A text of 107 pages
  stays 107 pages.
- **`\emergencystretch`, `\tolerance` and the penalties** stay as they are. A line only has a little more room.
- **Warnings.** A line is too long if it is so with its marks in the margin. What hangs is never warned of. In columns of 110 to 180pt without `\emergencystretch`, 96 paragraphs
  had 161 lines too long without and 164 with it: it is no cure for a narrow column. All places that measure a word alone, `partsWiderThan`, `hasRoomFor`, `widthOfFirst`
  and `beginsWithin`, count the amounts as the solver does, or a word that fits by its comma would be sent below a figure.
- **Figures at the margin and initials.** What a figure takes from a line is as before, and marks hang into the gap beside it.
- **Boxes around text.** With a frame the marks go into its padding, 3pt by itself. A box whose padding is 0 has its frame touched, and is the case for `protrusion=false`.
- **PDF.** Letters keep their order, and a negative kern is no space. The text of the 107 pages is the same to the letter with and without, but for hyphens. A tagged PDF, when there is one, sees no difference. There is
  no HTML output.
- **PNG** is drawn from the same boxes.
- **Speed.** 107 pages of text only took 1.41s with the prototype and 1.25s without, 1.5 thousandths of a second for a page. It asks for the amount of every piece of text, twice and at both sides, though a line can end
  only at some; asked for once, at places where a line may end, and kept with the glyph, it is to cost less than 5 in 100. The white of a glyph is reckoned once for each font file.
- **A paragraph set twice**, as one beside a figure, asks for nothing anew.
- **Every justified page changes** a little, in every document. The page comparisons of the tests are looked through and made anew once, together with the optical sizes.

## 6. How it is checked

**Against LuaLaTeX.** The tool `tools/line-shakedown` sets 24 paragraphs at nine measures in five ways and compares the words of each line. It gets a mode in which LuaTeX has
`\protrudechars=2` and, for each character, the amounts that texish reckons. So the breaking is compared, whatever one thinks of the amounts. The prototype did this:

| Way of breaking | Agree without protrusion | With it |
|---|---|---|
| as usual | 214 of 216 | 214 of 216 |
| whole words | 216 | 216 |
| tolerance 9999 | 216 | 216 |
| no first pass | 214 | 214 |
| ragged | 202 | 204 |

The two that differ are the same paragraphs in both, in the narrowest column.

**Tests**, in `tests/layout/protrusion.avin` with letters of known outlines:

- the amounts: a mark by its middle, a double mark by its outer half, a dash by the hyphen, a letter by its white, nothing under nothing, the depth of half an x, a glyph without an outline;
- each row of the table in section 1, at both ends, and in text read from the right;
- that the breaker and the set line agree: a line that is full by its amounts has glue set to exactly 0;
- a line with `\hfill`; a cell; an `\hbox`; centered and ragged lines; the last line;
- a paragraph of one word that fits by its comma, alone and beside a figure;
- off, where the lines are those of before to the last digit;
- the options, their errors and groups, in `tests/typeset`.

**Pages to look at**: the sample pages of this design, in Latin Modern and EB Garamond, without and with it, at three strengths, ragged, centered and in italics; and the texts of `tools/math-shakedown` and of the
scripts, before and after.

## 7. The work

Each piece is one agent's, with its tests, its pages of the reference and its rows in `decisions.md`.

| | Piece | Touches |
|---|---|---|
| 1 | **The amounts.** `texish/layout/protrusion.avin`: the two rules, from `Font.outline` and `glyphExtents`. The white of a glyph is kept with its face | `layout/font.avin`, `render/font.avin`, the fonts of the tests |
| 2 | **The breaker and the line.** The amounts in the solver and in `packed`, the edges of section 1, the four functions that measure a word, a parameter that is off at first; the mode of `line-shakedown`; speed | `layout/optimal.avin`, `paragraph.avin`, `items.avin`, `misfit.avin`, `engine/parameters.avin`, `engine/paragraph.avin` |
| 3 | **What the user writes.** `\microtypesetup`, the option `Protrusion`, `protrusion` in a description, the three errors | `typeset/font_families.avin`, `font/typeface_block.avin`, a new family of commands |
| 4 | **On by default.** The pages of all scripts and packages compared and looked at, the expected lines of the tests made anew, the reference and the release notes | tests, `docs/reference/paragraphs.md`, `fonts.md` |

1 comes before 2, and both may be made before the renaming, since nothing in them has a name for the user. 3 needs its brackets and piece 4 of the typefaces. 4 comes last, in one pass with the optical sizes.

**For who builds piece 2.** The prototype put its kern before all of the line. That moved the bullet of an item by the amount of the first letter of the item. The kern belongs right beside the letter, inside of labels and of all that has no width.

## 8. Font expansion

It would make the letters of a line wider or narrower by up to 2 in 100, where the spaces alone would have to give too much. **This design leaves room for it and does nothing for it.**
Expansion would add to what each piece of text can stretch and shrink, which is another field of the same sum in the solver. The amounts here are parts of a glyph and would grow
with it. microtype's name for it is `expansion`, in the same `\microtypesetup`.

## 9. For the user

1. **How far a comma goes out.** Three sample pages show it.
   - By its middle: half of the comma is outside. This is near to what microtype does, and a page looks calm. *Recommended.*
   - Whole, as in Gutenberg's Bible: the letters alone make the edge. It is what one notices in a magazine, and on some pages one sees the marks stand outside.
   - By its middle, and `\microtypesetup{factor=1500}` for who wants more.
2. **Do letters hang too, or only marks?** With letters, A, T, V, W and Y at an edge go out by a third of a point, which nobody sees by itself.
   - Both, as microtype has it. It costs nothing more. *Recommended.*
   - Marks only, which is easier to explain.

**Decided here**, and to be changed by a word: amounts from the outlines and no tables; names and units of microtype; centered lines are centered by their letters; nothing hangs in rows with `\hfill` and in the contents, in
boxes, in monospaced text, after an indent, and in Chinese and Japanese; only the outermost character hangs; no letter is moved in; `opbd` is not read; `\usepackage{microtype}` is an error with advice.

# Marks in the margin

A design for character protrusion, also called optical margins. **The letters make the edge of the text, and marks stand wholly outside of it**: a comma, a full stop, a hyphen
or a quotation mark at the end of a line, or at its beginning, is in the margin. So the letters of all lines end at one place, and the column looks flush. Letters that leave much white at
their side, as A, T and V, go out by a hair. **It is on by default.**

```texish
\microtypesetup{protrusion=false}
```

The names are those of LaTeX's package microtype, where texish has the same idea. The amounts are texish's own: they are reckoned from the letters of the font, so
that every font has them, also one that a document brings. This page uses the names of the design for [LaTeX's names](latex-names.md) and of that for [typefaces](document-typefaces.md).
It is built after these, in one release with the optical sizes of Latin Modern, since both change where lines break.

What is said here to be tested was tested on a prototype, a change of 470 lines to texish 0.0.4. The engine has all of it, and it is on.

## 1. In the engine

**The amounts belong to the measuring of a line, not to a shift after it is set.** The breaker weighs whole paragraphs. A comma that hangs by 2.8pt gives its line
2.8pt more room, and whether a word still fits depends on that.

A line that begins at one item and ends at another is as wide as what is between them, less two amounts: `left` of what it begins with, `right` of what it ends with. In
`texish/layout/optimal.avin` there are places for both already. `Ending.extra` is what a break adds to the line it ends, as a hyphen does, and `Ending.opening`
what it puts before the next line. The one becomes less by `right`, the other by `left`. So the loop of the solver, its list of active breaks and its costs stay as they are.

When the line is set, `LineBreaker.packed` puts a negative kern of the same size beside its first letter and its last. The box of the line stays as wide as the measure, and only
the ink goes past it. TeX's `\protrudechars=2` works in the same way.

**What a line ends with** is the last thing in it that shows. Light marks are passed over, up to the letter beside them, and all of them hang:

| At the edge | What hangs |
|---|---|
| text | the glyph that is drawn there. A small capital, an old-style figure and a ligature each have an amount of their own, since the glyph is asked and not the character |
| a letter with a mark on it, `é` | the letter; the mark is passed over |
| a hyphen from hyphenation, from `\-` or `\discretionary` | that hyphen, whole. After a break in a ligature, `ef-ficient`, the letters that begin the next line count for that |
| several light marks, `he said.”`, `“‘Yes` | all of them together, also where a change of font is between them |
| a quotation mark after `!` or `?`, `he said?’”` | the quotation marks. `!` and `?` are as tall as letters and stay in, and so does all that is inside of them |
| a dash, `–` or `—`, and an ellipsis, `…` or `...` | nothing: they are as wide as letters. Their ink ends at the margin. A quotation mark outside of a dash hangs |
| a mark with a space inside of it, `« oui »`, `mot ;` | the mark and the space, if no line can end at it. The space goes out as wide as it is by itself; what it is stretched by stays in |
| a mark that is a word by itself, with a space that a line can end at | nothing: there is no letter beside it |
| a kern, an italic correction | passed over. The amount is that of the glyph from the end of its own width; the room for the slant stays. A kern between two marks goes out with them |
| a mark of a footnote, `lantern.²` | the raised figure, by the rule of its glyph; it is nearly nothing, and the full stop stays in |
| a link, underlined text | the text in it, and the line below goes with it |
| a change of color, a point for a label, a penalty | passed over, as all that shows nothing |
| a box, an image, a rule, a formula | nothing. The edge of a box is an edge that the document has made. A comma after a formula, `$x$,`, is text and hangs, and the formula ends at the margin |
| a label that hangs beside an item | nothing at that end of that line: a quotation mark would stand against the bullet or the number, as an indent and a mark are. The lines below hang |
| the indent of a paragraph, `\hspace` | nothing: what follows is not at the margin. At the end of a line a kern is passed over |
| something of no width that is drawn, as `\rlap` makes | nothing at that end, as for a label: a mark would stand on it |
| a line of nothing but light marks | nothing: there is no letter to make the edge |

**Text read from the right** needs no rule of its own. The amounts are for the left and the right of a glyph, and a Hebrew line ends at its left. Tested: the comma and the full
stop hang there. Where a line ends in words that run the other way, the letter that is read last is not the one at the edge. There nothing hangs at that end, in the
breaker as in the line, so that both have the same width. A mark that comes after such words and goes the way of the paragraph is at the edge, and hangs: the comma of `nn אב,` where the line ends.

**Chinese and Japanese are left alone.** A line ends there with the mark itself, without the empty half of its square, as JLREQ has it, and that brings its
ink to the edge. Putting `。` and `、` wholly outside, which some Japanese houses do, is another custom and would be a setting of `cjk`. So nothing hangs that is an ideograph, a
kana, Hangul, or a mark or a dash as wide as the square of an ideograph in a font that has ideographs, as the `’` in Noto Serif CJK is. (In a font of letters a long dash is that wide too, and goes by its rule.) A Latin word in such text hangs as elsewhere.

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

**1. Light marks hang whole.** A line is set as if its last letter were the end of it, and the marks come after that. Light marks are

`. , : ; ·`, the hyphens, `' " ‘ ’ ‚ “ ” „ ‹ › « »` and their like in other scripts: the raised dot of Greek and its question mark, which is a semicolon; the comma, the full stop and the hyphen of Armenian; maqaf, sof pasuq, geresh and
gershayim of Hebrew; the comma, the semicolon and the full stop of Arabic and Urdu; the dots of Syriac and Ethiopic; the comma of N'Ko. A mark as tall as a letter is none, as the danda and `؟` are.

The amount is what the marks add to the line: their widths and the kerns between them and the letter, and then what the letter would hang by itself (rule 2). After `d` in Latin Modern Roman a comma hangs by 0.278 em, its width; after `y`, which
the font draws nearer to it, by 0.215. The small white that a mark has beside the letter is outside with it. That is what makes the letters flush. If the *ink* of the mark began at the margin, the letter would stand in by
that white, and a line with a comma would be 0.9pt short of one without in type of 10.5 points.

Measured on the sample pages, from the places of the letters in the PDF, in points. The number is how far the last letter ends from the margin, or the first begins, inward:

| | Latin Modern, 10.5pt | EB Garamond, 12pt |
|---|---|---|
| lines that end in a letter | 0 on average, A, r and t 0.2 to 0.4 out | 0 on average, r and t 0.1 to 0.2 out |
| that end in marks, whole (the rule) | 0; r, y and `?` 0.2 to 0.3 out | 0; t and k 0.1 to 0.3 out |
| that end in marks, the mark cut by its middle | 1.5 to 3.6 in | 1.2 to 3.6 in |
| that end in marks, without protrusion | 2.9 to 5.0 in | 2.7 to 5.0 in |
| that begin with `“`, whole | 0.1 out, as a letter there | 0.1 out |

What the letters go out by is rule 2, and it is the same whether a mark follows or not.

**The dashes and the ellipsis** end at the margin with their ink. They go out by the white that they have at their side: a dash by 0.05 em in EB Garamond and by nothing in Latin Modern, `…` by 0.06 and 0.086. Whole they would stick out by up to an em, and by half they would be cut by the margin.

A full stop that stands beside another in the same piece of text is a piece of an ellipsis.

**2. A letter hangs by half of the white that it has more than a stem has.** At each height from the baseline to the top of the letter, the white is the distance from its edge to its ink, and
counts at most half the height of an x: what is deeper is inside the letter. A height at which there is no ink, as between an i and its dot, does not count. The mean of that, less the mean for n and H in the same font, is halved. It is never
less than nothing, so no letter is moved in. Figures, brackets, `!`, `?` and all other signs go by this rule. A font that has only one of n and H is compared with that one. Where it has neither, or no x, or no outline of the glyph, nothing is known of
the white and the letter stays where it is.

```text
A   left  0.038 em     T   left  0.023 em     n, l, o      0
V   left  0.035 em     k   right 0.028 em     E, B, H      0.01 or less
```

There is no constant in rule 1. There are two in rule 2, and neither was fitted to a table: the half, and the half of an x for the depth. Left free, the factor that
brings the white nearest to the tables of microtype is 0.4.

**Compared with the tables**, in thousandths of an em:

| | `.` | `,` | `:` | `-` | `’` at the end | A | V | W | k right | t right |
|---|---|---|---|---|---|---|---|---|---|---|
| Latin Modern Roman, rule | 278 | 278 | 278 | 333 | 278 | 38 | 35 | 31 | 28 | 26 |
| microtype | 195 | 139 | 139 | 166 | 111 | 38 | 38 | 51 | 26 | 27 |
| EB Garamond, rule | 230 | 230 | 248 | 274 | 242 | 33 | 28 | 30 | 27 | 9 |
| microtype | 138 | 115 | 99 | 137 | 97 | 35 | 34 | 46 | 23 | 22 |
| Charis SIL, rule | 280 | 280 | 280 | 320 | 247 | 36 | 37 | 24 | 39 | 19 |
| microtype | 168 | 140 | 112 | 160 | 99 | 34 | 33 | 47 | 27 | 17 |

Of the letters and figures in these three, 292 of 372 amounts are within 0.015 em of the table, 0.15pt in type of 10 points. In the tables most of them are 50 thousandths of the width of a letter,
whatever the letter: a guess that is good enough.

**With marks the two part on purpose.** The tables let a comma, a hyphen or a quotation mark out by a third to two thirds of its width, so that the margin cuts it, and they know one character only: of `.”` the `”` goes out by 0.14 em and the full stop
stays in. A long dash goes out by 0.15 to 0.25 em there, and stays in here.

**In all fonts that texish knows**, 199 without the monospaced and the Chinese and Japanese ones, a full stop hangs by 0.17 to 0.36 em, a hyphen by 0.27 to 0.55, and `.”` by 0.45 to 0.95. No letter hangs by more than 0.09 em, L in the light sans-serifs.
There is no face for which an amount has to be corrected.

**Nothing in a monospaced font hangs.** Its characters stand in columns.

microtype is under the LaTeX Project Public License 1.3c, which would allow its tables to be used under other names. No number is taken from it; the tables were read to compare with.

## 3. Where it applies

**Every line that the paragraph breaker makes, where there is an em of room beside it, and nothing else.** An em holds two marks in all of the 199 fonts. Where a box, a table or an initial leaves
less, nothing hangs on that side: a mark would stand on the rule of a frame or against the next thing, and one that hangs in part is what this design is there to prevent. The room is known before the text is broken, as it
is the padding or the gap that the command has.

**The em is the size of the type that is outermost at that end of the line**, so a title needs more room than a footnote. The room is what is free outside of the measure and the margins of the line itself, `\leftskip`
and a hanging indent among them. On a page it is no more than the margin of the page, on a page printed on both sides than the narrower of the two. At the side of a cell that has something of its own in the place of `\tabcolsep`, as `@{}`, there is taken to be none.

| Place | | Why |
|---|---|---|
| body text, footnotes, quotations, captions, theorems | yes | it is what this is for |
| headings, titles | yes | a quotation mark at the head of a large title is where a hole is seen most |
| lists | yes | the edge of an item is an edge. The line with the bullet or the number does not hang on that side |
| ragged text | yes | its straight side is an edge. At the other the widest lines end where the letters do |
| centered text | yes, at both ends | a line is centered by its letters, and not by its letters and a comma |
| narrow columns, `multicols` | yes | the most lines with hyphens. Marks hang into a gap from both sides, `.”` from the left and `“` from the right, 1.1 em together in most fonts. So nothing hangs in a gap of less than 1.5 em: two thirds of the gap count as the room of each side. The outer sides are treated alike, so that all columns look the same. The gap is `columnsep`, 10pt as in LaTeX, and at that nothing hangs in type of 10pt; `[gap=15pt]` or `\set columnsep {15pt}` has marks hang |
| beside figures | yes | the gap is 12pt. In a figure beside the text the room is two thirds of that, as in columns, so its caption does not hang there |
| notes beside the text, `\marginpar` | where the gap is 1.5 em or more | marks of the text hang into it from the other side, and it is 11pt |
| beside an initial | no, on the side of the initial | the gap is 3pt, and a `“` would touch the initial |
| boxes with a frame or a ground, `\fbox{\parbox…}` | where the padding is an em or more | it is 3pt by itself, so there nothing hangs. |
| `\parbox` and `minipage` | where the box is as wide as the text and first in its line | what comes after a box in a line is not known when it is set, and `Note: ` or another box beside it would have a quotation mark stand on it. In a frame or a cell the row above and the row below hold |
| the cells of a table that have paragraphs, `p{…}` and `X` | where `\tabcolsep` is an em or more | it is 6pt by itself, so there nothing hangs |
| other cells, `\hbox`, `\mbox`, `\makebox`, drawings | no | no line is broken. The width of a box is what the document reckons with |
| a line that has something in it that stretches without limit: `\hfill`, leaders, the lines of the contents | no, at neither end | it is a row, set by hand. What only fills the end of a short line, as after `\\`, does not count. The page numbers of the contents stand in a column, and the 1 of 11 would leave it |
| listings, `verbatim`, `\texttt` at an edge | no | monospaced |
| verse | yes | the custom is older than this: an opening quotation mark hangs, and the lines stand under the first letter |
| heads, feet, page numbers | no | they are such rows, or boxes |

The last line of a paragraph hangs at its beginning; at its end there is nothing to see.

## 4. What the user writes

```texish
\microtypesetup{protrusion=false}                                // for the document, or to the end of the group
\microtypesetup{factor=500}                                      // half of all amounts: a calmer page, and the edge half way
{\microtypesetup{protrusion=false} This paragraph is measured.\par}
```

- **A paragraph has what holds where it ends**, as for `\raggedright` and `\tolerance`. So a group for one passage has its `\par` inside.
- `protrusion` is a switch, `true` or `false`; `factor` is a number of thousandths, 1000 by itself, and holds for all amounts. Both are microtype's, with its meaning. Its other options are for things that
  texish does not have, and are an error that says so. `factor` alone turns nothing on.
- **Of marks that hang together the factor takes its part of all their width.** With 500 the letter before `.”` stands in by half of the two marks, and that before a comma by half of the comma: on the sample pages 1.2 to 2.4pt. So
  it is a mean between the edge with marks in the line and the edge of letters, for all lines alike. A factor of more than 1000 would push the letters over the margin, and is an error.
- **`\usepackage{microtype}` is an error** that says to leave the line out, since texish does this by itself, and names `\microtypesetup`.

**Amounts for a font** are an option of the family, beside `Numbers` and `Scale`:

```texish
\setmainfont{EB Garamond}[Protrusion={A={50,50}, r={,30}, {,}={,500}, —={200,200}}]
\setsansfont{Alegreya Sans}[Protrusion=false]
```

The numbers are microtype's: the left and the right, in thousandths of the width of the character, so that its tables can be copied. 1000 is the whole of a mark, which is what light marks have. A mark with less hangs by that part of its width, and
what is inside of it stays in. What is left empty, and every character that is
not named, has what the rule gives. A letter with an accent goes with the letter, unless it is named itself. `\addfontfeatures{Protrusion=…}` does the same for a passage, and the description of a typeface may have
`protrusion { A = [50, 50] }`. The document holds over the description, and the description over the rule.

**What the names and the numbers are**, where microtype or the rule leaves a choice:

- A name is one character: as it is typed in the text, so that `'` is ’ and `--` is –, in braces, or by a command, `\textemdash`, `\%`. Of the signs only the comma and the equals sign need braces.
- A part of the width is that of the glyph that is drawn. A small capital goes by the letter that is typed, as in microtype, in parts of its own width.
- The number is from -1000, as there: less than 0 moves a character in, and is only had by asking.
- 1000 makes any character a mark that is wholly outside, a dash too, and what is inside of it is at the edge in its place.
- What is named hangs also in a monospaced font and in a font of ideographs, where nothing does by the rule: the document holds over that. The full stops of `...` are not the full stop.
- The option is of all styles of the font, and `ItalicFeatures={Protrusion=…}` of one, over it. The sans-serif and the monospaced that go with a typeface do not have it, as they have not its features.
- `Protrusion=false` is for one font. `Protrusion=true` takes that back, and so does a list. Neither turns on what `\microtypesetup` has off.
- `\addfontfeatures` changes the characters that it names, at the sides that it gives, until `\normalfont`.
- In a description a side of which nothing is said is `null`, `"," = [null, 500]`, and it may be `protrusion = false`.

`\SetProtrusion{…}{…}` is an error that shows the option. Its first argument, which finds fonts by encoding, family, series, shape and size, has no use where a family is named directly.
`\lpcode` and `\rpcode` are unknown, as other primitives of pdfTeX.

**One place only**: `\mbox{}` at the end of a line does not stop the comma before it, since what shows nothing is passed over. There is no command for this until someone needs one.

## 5. What it does to what is there

- **Justified text.** Paragraphs break elsewhere more often than one may think, since a line that ends in a mark has room for up to an em more. On the sample page in Latin Modern 5 breaks of 36 move, in EB Garamond 10 of 35. A text of
  107 pages becomes one of 105.
- **`\emergencystretch`, `\tolerance` and the penalties** stay as they are. A line only has a little more room.
- **The last line of a paragraph** counts as others do. A word whose full stop hangs may end the paragraph a line earlier.
- **Warnings.** A line is too long if it is so with its marks in the margin. What hangs is never warned of. In columns of 110 to 180pt without `\emergencystretch`, 96 paragraphs
  had 161 lines too long without and 169 with it: it is no cure for a narrow column. All places that measure a word alone, `partsWiderThan`, `hasRoomFor`, `widthOfFirst`
  and `beginsWithin`, count the amounts as the solver does, or a word that fits by its comma would be sent below a figure.
- **Figures at the margin and initials.** What a figure takes from a line is as before, and marks hang into its gap of 12pt. The gap of 3pt at an initial is too small, so nothing hangs there.
- **Boxes around text and tables.** In type of 10 points `.”` goes out by 7.5pt and `“` by 4.7pt, and a frame has a padding of 3pt and a cell one of 6pt. The prototype hung them there all the same: the quotation mark lay
  on the rule of the frame, and `dear,”` stood against that of the cell. Hence the em of room in section 3.
- **Columns.** At a gap of 1 em the prototype set `it is,” have` across it as if it were one line; at 1.5 em two columns are two. The gap of `multicols` is `columnsep`, 10pt, LaTeX's, so nothing hangs there
  until the document has a wider one: `[gap=15pt]` for one, `\set columnsep {15pt}` for all.
- **Boxes in a line.** `Note: \parbox{…}{“…}` had the quotation mark on the colon, and in two minipages of 0.48 of the measure `“Then,”` ran into the `“no one` beside it. Hence the row of boxes in section 3.
- **Headings.** `\leftpar` sets one line too as a paragraph, so that a title of one line begins as one of two does, with its quotation mark in the margin.
- **Lists.** The prototype hung the `“` of `“An item,”` as well, and it stood against the bullet. So the first line of an item does not hang there.
- **PDF.** Letters keep their order, and a negative kern is no space. The text of the 107 pages is the same to the letter with and without, but for hyphens. A tagged PDF, when there is one, sees no difference. There is
  no HTML output.
- **PNG** is drawn from the same boxes.
- **Speed.** 107 pages of text only take 0.95s with it and 0.92s without, 3 in 100 more. The amounts are asked for once, at the places where a line may end, and not for a line that is too loose even without them; what hangs leaves it
  more room still. The prototype, which asked for those of every piece of text, twice and at both sides, took a third more. The white of a glyph is reckoned once for each font file, in about 7 millionths of a second after its outline has been read, which takes 30.
- **A paragraph set twice**, as one beside a figure, asks for nothing anew.
- **Every justified page changes** a little, in every document. The page comparisons of the tests are looked through and made anew once, together with the optical sizes.

## 6. How it is checked

**Against LuaLaTeX.** The tool `tools/line-shakedown` sets 24 paragraphs at nine measures in five ways and compares the words of each line. It gets a mode in which LuaTeX has
`\protrudechars=2` and the amounts that texish reckons. So the breaking is compared, whatever one thinks of the amounts. In LuaTeX an amount belongs to a character of a font, and here it depends on what is beside the mark. So a function
in `pre_linebreak_filter` finds the amount of each mark where it stands and gives the mark a copy of the font, made by `\copyfont`, in which it has that amount: 32 amounts for the 24 paragraphs. The prototype did this:

| Way of breaking | Agree without protrusion | With it | With it, the last full stop of each paragraph left out |
|---|---|---|---|
| as usual | 214 of 216 | 213 of 216 | 214 of 216 |
| whole words | 216 | 215 | 216 |
| tolerance 9999 | 216 | 213 | 216 |
| no first pass | 214 | 213 | 214 |
| ragged | 202 | 201 | 206 |

The two that differ without ragged lines are the same paragraphs in all, in the narrowest column. The others differ at the end of a paragraph: LuaTeX does not count what the last full stop hangs by, and sends `us.` to a line of its own, where texish
ends the line before with it and sets the letters flush. That is a difference by intention. The 24 paragraphs have no quotation marks, so `corpus-marks.txt` has three more with `.”` and `“‘`: of their 108 settings that are not ragged all agree with it. The engine
has the numbers of the prototype. `compare.py --protrusion` makes the comparison.

**Tests**, in `tests/layout/protrusion.avin` and `line_edges.avin` with letters of known outlines, and in `tests/typeset/margin_marks.avin`:

- the letters flush: over the lines of a page the last letter stands where it would without the marks after it, for one mark, a double one, `.”`, `,”`, `?’”`, `“‘`, a hyphen, a mark kerned to the letter, marks in another font than the letter;
- the amounts: a dash and an ellipsis by the white at their side, `...` as `…`, `”` outside of a dash, a mark that is a word by itself, `« oui »`, a letter by its white, nothing under nothing, the depth of half an x, a glyph without an outline;
- each row of the table in section 1, at both ends, and in text read from the right;
- that the breaker and the set line agree: a line that is full by its amounts has glue set to exactly 0;
- a line with `\hfill`; an `\hbox`; centered and ragged lines; the last line;
- room of an em and of a little less: a frame, a cell, two columns, an initial; the first line of an item;
- `factor` with marks that hang together, and a factor over 1000;
- a paragraph of one word that fits by its comma, alone and beside a figure;
- off, where the lines are those of before to the last digit;
- the options, their errors and groups, in `tests/typeset`.

**Pages to look at**: the sample pages of this design, in Latin Modern and EB Garamond, without and with it, in a narrow column, with line ends enlarged, ragged, centered and in italics; and the texts of `tools/math-shakedown` and of the
scripts, before and after.

## 7. The work

Each piece is one agent's, with its tests, its pages of the reference and its rows in `decisions.md`.

| | Piece | Touches |
|---|---|---|
| 1 | **The amounts.** `texish/layout/protrusion.avin`: the two rules, from `Font.outline` and `glyphExtents`. The white of a glyph is kept with its face | `layout/font.avin`, `render/font.avin`, the fonts of the tests |
| 2 | **The breaker and the line.** The amounts in the solver and in `packed`, the edges of section 1, the room of section 3, the four functions that measure a word, a parameter that is off at first; the mode of `line-shakedown`; speed | `layout/optimal.avin`, `paragraph.avin`, `items.avin`, `misfit.avin`, `engine/parameters.avin`, `engine/paragraph.avin` |
| 3 | **What the user writes.** `\microtypesetup`, the option `Protrusion`, `protrusion` in a description, the three errors | `typeset/font_families.avin`, `font/typeface_block.avin`, a new family of commands |
| 4 | **On by default.** The pages of all scripts and packages compared and looked at, the expected lines of the tests made anew, the reference and the release notes | tests, `docs/reference/paragraphs.md`, `fonts.md` |

1 comes before 2, and both may be made before the renaming, since nothing in them has a name for the user. 3 needs its brackets and piece 4 of the typefaces. 4 comes last, in one pass with the optical sizes.

**What the engine keeps.** The switch is `Param.protrusion`, 0 or 1, and the factor `Param.protrusionFactor`, in thousandths, 0 to 1000. They have names that no document can write, so that there is one way to say each. Both are read when a paragraph ends (`styleOf`
in `engine/paragraph.avin`), and go with the group. The setting `protrusionroom` is the room beside the text, which the commands for frames, cells and columns set, and packages that frame text. The `box` package, in a repository of its own, frames text with
a padding of 6pt and does not set it: where the box has a frame or a ground it needs `\set protrusionroom {\boxpad}` before its text.

**How the line gets its amounts.** `LineEdges` in `layout/line_edges.avin` says what hangs at both ends of a line between two places, `Solver` counts it in the width, and `TextLine.hang` has it for `packed`.

`EdgeAmounts` in `layout/edge_amounts.avin` is what is said of a font: whether it hangs, and the characters that have amounts. A family, a passage and a description each have one, `over` puts one over
another, and the font that text is set in has the sum, `Font.edgeAmounts`. `typeset/microtype.avin` reads what a document writes.

`GlyphRun.sideAt(right, width)` says what a piece of text has at one side, as it is seen: `LetterAt(hang, beside)` has what goes out if the edge is there, and how much of the text is outside of its letter if a mark comes next to it; `AllMarks` is light
marks alone, out by the whole width; `HeldSpace` a space that no line can end at, and `Unseen` nothing that shows. `protrusionOf(font, glyph, c)` is for one glyph, as the hyphen of hyphenation. All are at the size of the font, and `factor` is not in them.

The kern at the beginning of a line belongs right beside the first thing that shows, inside of labels and of all that has no width, or a bullet moves with the letter.

Marks may be in another box than their letter, as after `\emph{said}.”`. So from a place where a line may end `LineEdges` goes inward through the items, box by box, until something settles what hangs there, and keeps the answer. A mark adds its width, and so do a kern and a space that
no line can end at once there is a mark outside of them; a letter settles it; at a space that a line can end at nothing hangs. The hyphen of hyphenation adds what it makes the word wider by.

## 8. Font expansion

It would make the letters of a line wider or narrower by up to 2 in 100, where the spaces alone would have to give too much. **This design leaves room for it and does nothing for it.**
Expansion would add to what each piece of text can stretch and shrink, which is another field of the same sum in the solver. The amounts here are parts of a glyph and would grow
with it. microtype's name for it is `expansion`, in the same `\microtypesetup`.

## 9. For the user

1. **How far a comma goes out: decided by the user, all the way.** Marks stand wholly outside, as in Gutenberg's Bible, and the letters alone make the edge. A mark that the margin cuts looks like poor typesetting, as if parts of some signs had been let
   out by mistake; with all of it outside, the column looks flush. `\microtypesetup{factor=500}` is there for who wants half.
2. **Letters hang too: decided by the user**, by rule 2, as microtype has it. A, T, V, W and Y at an edge go out by a third of a point, which nobody sees by itself.

**Decided here**, and to be changed by a word: amounts from the outlines and no tables; names and units of microtype; centered lines are centered by their letters; nothing hangs in rows with `\hfill` and in the contents, in
boxes, in monospaced text, after an indent or a label, and in Chinese and Japanese; all light marks at an edge hang together; `!`, `?`, dashes and the ellipsis stay in; nothing hangs where there is less than an em of room, so not in `\fbox`, in cells and at an initial as they are
by themselves; nor in columns with a gap of less than 1.5 em, as `columnsep` is; no letter is moved in; `opbd` is not read; `\usepackage{microtype}` is an error with advice.

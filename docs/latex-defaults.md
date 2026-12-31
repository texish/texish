# LaTeX's defaults

What a page of texish looks like where the document says nothing, beside what LaTeX's standard classes `article`, `book` and `letter` make of the same text.

**The rule.** An arbitrary choice has LaTeX's value, so that who comes from LaTeX gets a page that looks familiar. Where texish does something really better, it keeps its own, and [this page says why](#exceptions).

**How it was measured.** LaTeX is pdfTeX of TeX Live 2026 with the fonts `lmodern` in T1, on letter paper. Its parameters were printed with `\the`; whatever is made of several of them, as the space around a heading, was read from the PDF: the baseline and the
left and right end of every line, of the same text in both. Lengths are in points of each system ([below](#the-point)). `a → b` is from one baseline to the next, with nothing stretched.

In the last column *same* means that the two agree to a tenth of a point, but for the rounding of a PDF. Where they do not, it says what texish has, and a number is that of an [exception](#exceptions).

## The point

TeX has 72.27 points to the inch and texish 72. **The values keep LaTeX's numbers**: 345pt of LaTeX is 345pt here, as 10pt type is 10pt type. Everything a class sets is then larger by the same 0.375%, type and lengths alike, so lines
break at the same words. Only paper is measured in inches, and what is larger comes off its margins.

Over a page it makes this difference: the text is 1.29pt (0.46mm) wider, and the page number stands 2.2pt (0.8mm) further below the first line. To convert the lengths and not the type is worse than either. Of 60 paragraphs with 306 lines, all 306 were the same as LaTeX's, with
the values of this page and LaTeX's `clubpenalty`, `widowpenalty` and `emergencystretch`. With the text block converted to 343.7 by 547.9pt, some 30 more were different.

A document that needs a true length says inches or millimetres, which are the same in both.

## The page

| | LaTeX | texish |
|---|---|---|
| width of the text, `\hsize` | 345 | *same* |
| height of the text, `\vsize` | 550: 46 lines | *same* |
| margins left and right | equal, 134.3 | equal, 133.5: what the paper leaves |
| top of the page to the text | 125.3 | 124.5 |
| `headsep` | 25 | *same* |
| `footskip` | 30 | *same* |
| `topskip` | 10 | *same* |
| `maxdepth` | 5 | *same* |
| foot of the page | ragged | *same* |
| page number | centered at the foot, 10pt | *same* |
| head | none | *same* |
| `columnsep`, rule between columns | 10, none | *same* |
| space around `multicols` | 12 plus 4 minus 3 | *same* |
| two columns for the whole document | the option `twocolumn` | `multicols` around the text |

**A page is as high as its last baseline.** The depth of the last line hangs below the block, up to `maxdepth`; what is deeper counts.

- Without notes the last baseline of a full page is at the foot of the block, `\raggedbottom` or not. With notes it is that of the last note.
- Text above notes fits by its last baseline too. Its depth goes into the space above the notes, which shrinks for it, and so above a float at the foot. A float counts with all its depth: nothing hangs below one.
- Columns end as a page does.

**The block goes by the paper**, until the document says something of the margins:

- The width is that of the paper less 2in, and at most 345pt.
- The height is as many whole lines as go into the paper less 3.5in, and `topskip`.
- What the paper has left at the sides is halved, or in a document on both sides 0.4 of it is inside and 0.6 outside.
- What it has left above and below, less 1in at each and less the head (12 high), `headsep`, the text and `footskip`, is halved.

| Paper | Text | Left | Top | On both sides, left of a recto and of a verso |
|---|---|---|---|---|
| letter | 345 × 550 | 133.5 | 124.5 | 106.8, 160.2 |
| A4 | 345 × 598 | 125.1 | 125.4 | 100.1, 150.2 |
| A5 | 275.5 × 346 | 72 | 128.1 | 57.6, 86.4 |
| 6 × 9in | 288 × 406 | 72 | 124.5 | 57.6, 86.4 |

LaTeX rounds the measure and the margins down to whole points; texish does not, so the text stands in the middle.

## Lines and paragraphs

| | LaTeX | texish |
|---|---|---|
| `parindent` | 15 | *same*; without a package 20, as plain TeX |
| `parskip` | 0 plus 1 | *same* |
| the first paragraph of a document | indented | *same* |
| `baselineskip`, `lineskip`, `lineskiplimit` | 12, 1, 0 | *same* |
| space between words | 3.33 plus 1.67 minus 1.11 | *same* |
| after a sentence | 4.44 plus 5.00 minus 0.37 | *same* |
| after a colon | 4.44 plus 3.33 minus 0.56 | *same* |
| after a semicolon, after a comma | 3.33 plus 2.50 minus 0.74, 3.33 plus 2.08 minus 0.89 | *same* |
| after `Mr.` and other abbreviations | as after a sentence, unless one writes `Mr.~` | that between words |
| `tolerance`, `pretolerance` | 200, 100 | *same* |
| `emergencystretch` | 0 | 30 ([1](#exceptions)) |
| `hyphenpenalty`, `exhyphenpenalty`, `linepenalty` | 50, 50, 10 | *same* |
| `adjdemerits`, `doublehyphendemerits`, `finalhyphendemerits` | 10000, 10000, 5000 | *same* |
| `relpenalty`, `binoppenalty` | 500, 700 | *same* |
| least letters of a word before a hyphen and after it | 2, 3 | *same* in English |
| `clubpenalty`, `widowpenalty` | 150 | 10000 ([2](#exceptions)) |
| `brokenpenalty`, a page that ends in a hyphen | 100 | *same* |
| `\smallskip`, `\medskip`, `\bigskip` | 3, 6, 12, each plus and minus a third | *same* |
| `\raggedright`, `\raggedleft`, `\centering`: the indent | 0 | *same* |
| their lines | filled without any care | evened out ([3](#exceptions)) |

The spaces go by TeX's space factor: from a factor f the stretch is f / 1000 times that between words and the shrink 1000 / f times, and from 2000 on a third of the space is added. Languages that have no wider space after a sentence have one space everywhere, as with
`\frenchspacing`. `xspaceskip` is 0, as in TeX: where a document sets it, it is the space from a factor of 2000 on.

Marks in the margin are on [a page of their own](protrusion.md).

## Sizes

| | LaTeX and texish |
|---|---|
| `\tiny` | 5 / 6 |
| `\scriptsize` | 7 / 8 |
| `\footnotesize` | 8 / 9.5 |
| `\small` | 9 / 11 |
| `\normalsize` | 10 / 12 |
| `\large` | 12 / 14 |
| `\Large` | 14.4 / 18 |
| `\LARGE` | 17.28 / 22 |
| `\huge` | 20.74 / 25 |
| `\Huge` | 24.88 / 30 |

Latin Modern has a font for each of several sizes in both, [chosen by the size of the type](reference/fonts.md#the-typefaces). LaTeX has less space around formulas and lists in `\small` and `\footnotesize`; texish has the same at every size.

**There is no option for text of 11 or 12pt.** `\fontsize{11}{13.6}` after `\usepackage{document}` changes the text alone, and headings, lists and the page stay those of 10pt. LaTeX's values for the other two, for who wants to set them:

| | 10pt | 11pt | 12pt |
|---|---|---|---|
| text block on letter paper | 345 × 550 | 360 × 541.4 | 390 × 548.5 |
| on A4 | 345 × 598 | 360 × 595.8 | 390 × 592 |
| `\tiny` | 5 / 6 | 6 / 7 | 6 / 7 |
| `\scriptsize` | 7 / 8 | 8 / 9.5 | 8 / 9.5 |
| `\footnotesize` | 8 / 9.5 | 9 / 11 | 10 / 12 |
| `\small` | 9 / 11 | 10 / 12 | 10.95 / 13.6 |
| `\normalsize` | 10 / 12 | 10.95 / 13.6 | 12 / 14.5 |
| `\large` | 12 / 14 | 12 / 14 | 14.4 / 18 |
| `\Large` | 14.4 / 18 | 14.4 / 18 | 17.28 / 22 |
| `\LARGE` | 17.28 / 22 | 17.28 / 22 | 20.74 / 25 |
| `\huge` | 20.74 / 25 | 20.74 / 25 | 24.88 / 30 |
| `\Huge` | 24.88 / 30 | 24.88 / 30 | 24.88 / 30 |
| `parindent` | 15 | 17 | 1.5em |
| `topskip` | 10 | 11 | 12 |
| `abovedisplayskip`, `belowdisplayskip` | 10 plus 2 minus 5 | 11 plus 3 minus 6 | 12 plus 3 minus 7 |
| short space below a formula | 6 plus 3 minus 3 | 6.5 plus 3.5 minus 3 | the same |
| list: `topsep` of levels 1, 2, 3 | 8 plus 2 minus 4, 4 plus 2 minus 1, 2 plus 1 minus 1 | 9 plus 3 minus 5, 4.5 plus 2 minus 1, 2 plus 1 minus 1 | 10 plus 4 minus 6, 5 plus 2.5 minus 1, 2.5 plus 1 minus 1 |
| `itemsep` and `parsep` of level 1 | 4 plus 2 minus 1 | 4.5 plus 2 minus 1 | 5 plus 2.5 minus 1 |
| `partopsep` | 2 plus 1 minus 1 | 3 plus 1 minus 1 | 3 plus 2 minus 2 |
| `floatsep` | 12 plus 2 minus 2 | the same | 12 plus 2 minus 4 |
| `intextsep` | 12 plus 2 minus 2 | the same | 14 plus 4 minus 4 |
| space above footnotes | 9 plus 4 minus 2 | 10 plus 4 minus 2 | 10.8 plus 4 minus 2 |
| `marginparwidth`, `marginparsep` | 65, 11 | 59, 10 | 44, 10 |

## Headings

The spaces are macros in ex of the text, as `\newcommand{\sectionabove}{3.5ex plus 1ex minus .2ex}`, and so follow the size and the typeface.

| | LaTeX | texish |
|---|---|---|
| `\section`: type | `\Large`, bold | *same* |
| above, below | 3.5ex plus 1ex minus .2ex, 2.3ex plus .2ex | *same* |
| `\subsection`: type | `\large`, bold | *same* |
| above, below | 3.25ex plus 1ex minus .2ex, 1.5ex plus .2ex | *same* |
| `\subsubsection`: type | `\normalsize`, bold | *same* |
| above, below | as `\subsection` | *same* |
| `\paragraph`, `\subparagraph`: above | 3.25ex plus 1ex minus .2ex | *same* |
| space to the text; indent | 1em; 0 and `parindent` | *same* |
| from the number to the title | 1em of the font of the heading | *same* |
| levels with a number, `secnumdepth` | 3, section to subsubsection | *same* |
| first paragraph below | flush | *same* |
| later lines of a long title | under the title, not the number | *same* |
| lines of a long title | justified | ragged ([4](#exceptions)) |

| | text → heading | heading → text |
|---|---|---|
| `\section` | 33.1 | 21.9 |
| `\subsection` | 28.0 | 18.5 |
| `\subsubsection` | 26.0 | 18.5 |
| `\paragraph`, `\subparagraph` | 26.0 | |

These are the same in both, and so is a heading straight under another, which has the space below that one alone: 23.9 from `\section` to `\subsection`, 18.5 from there to the next. The first line of a heading has the leading of its style above it, 18 and not 12.

`em` is the size of the type in texish and the font's own in LaTeX, where the bold cuts of Latin Modern have 1.125 and 1.15 times the size. So the space after the number is 1.125em here, and 1.15em in `\subsubsection`.

## Title and abstract

| | LaTeX | texish |
|---|---|---|
| title; author, date | `\LARGE`; `\large` | *same* |
| top of the text → title | 52.0 | *same* |
| title → author → date | 29.0, 23.5 | *same* |
| date → text | 37.0 | *same* |
| no `\date` | that of the day | *same*; `--date` and the [manifest](reference/projects.md#the-fields) say which it is |
| no `\author` | an empty line, and a warning | no line and no space |
| "Abstract" | 9, bold | *same* |
| date → "Abstract" → text | 36.0, 15.7 | *same* |
| text of the abstract | 9 / 11, 2.5em in at both sides, each paragraph indented by 1.5em | *same* |
| abstract → text | 18.0 | *same* |

The subtitle is texish's own, of 13 points, and stands 17.6pt below the title. An indent of 1.5em in the abstract is 13.87 in LaTeX, whose em at 9pt is 9.25, and so 1.541em here.

## Contents and lists

| | LaTeX | texish |
|---|---|---|
| section | bold, its page too, no dots, 1em plus 1pt above | *same* |
| indent of subsection, subsubsection | 1.5em, 3.8em | *same* |
| number | in a box of 1.5em, 2.3em, 3.2em | *same* |
| dots | 7.78pt from one to the next | *same* |
| room for the page number | a box of 1.55em | *same* |
| margin at the right of a title of many lines | 2.55em | *same* |
| lowest level, `tocdepth` | 3, subsubsection | *same* |
| figures and tables | 1.5em in, the number in a box of 2.3em | *same* |
| lines of a long title | justified | ragged ([4](#exceptions)) |
| a number too wide for its box | runs into the title | moves the title, to 0.3em after it |
| text straight on after `\tableofcontents` | indented | flush; after a blank line indented |

## Lists

| | LaTeX | texish |
|---|---|---|
| indent of the four levels, `leftmargini` to `leftmarginiv` | 2.5em, 2.2em, 1.87em, 1.7em: 25, 22, 18.7, 17 | *same* |
| `labelsep` | .5em | *same* |
| text → first item, level 1 | 20, after a blank line 22 | *same* |
| item → item, levels 1, 2, 3 | 20, 16, 14: `itemsep` and `parsep` | *same* |
| item → list in it, levels 2, 3, 4 | 20, 16, 14 | *same* |
| second paragraph of an item | flush, `parsep` above | *same* |
| bullets | • **–** ∗ · | *same* |
| numbers | 1. (a) i. A. | *same* |
| `description` | the term bold, .5em before the text, whose later lines are 25 in | *same* |
| `noitemsep`, `nosep` | of the package `enumitem` | *same* |
| a list in the fourth level | 1em in, and at most six levels | as the fourth, as many as one likes |

A quotation counts as a level: one in an item is set in by 22 and has the spaces of the second level, and so has a list in a quotation. The mark of an item goes by the lists of its own kind around it, so that the first `enumerate` in an `itemize` has 1. and not (a).

Three differences are left. After a blank line a list of the third level or deeper stands 2pt further from the text, as all blocks do, where LaTeX has 1. A listing in the second level and deeper has the 8pt of any other, where LaTeX has 4 and 2. A list that an item begins with
has its first mark on a line of its own, where LaTeX puts it beside that of the item.

## Quotations, verse and centered text

| | LaTeX | texish |
|---|---|---|
| size | that of the text | *same* |
| margins | 2.5em | *same* |
| space above and below | 8 plus 2 minus 4 | *same* |
| `quote`: paragraphs | flush, `parsep` above | *same*, by `quoteparsep` |
| `quotation`: paragraphs | indented by 1.5em | *same* |
| `verse`: a line that runs over; between stanzas | 1.5em in; 4 plus 2 minus 1 | *same* |
| `center`, `flushleft`, `flushright`: above and below | 8 plus 2 minus 4 | *same* |
| `verbatim`, `code`: above and below | 8 plus 2 minus 4; `code` has no like, and `listings` 6 plus 2 minus 2 | 8 plus 2 minus 4 |
| their typeface | the monospaced one; in `listings` that of the text | the monospaced one |

`quoteparsep` does not follow `parsep`: a document that has its lists close, with `parsep` 0, would else have quotations whose paragraphs nothing tells apart. In a listing with a caption the spaces are those of the caption and of the whole.

## Footnotes and notes in the margin

| | LaTeX | texish |
|---|---|---|
| size | 8 / 9.5 | *same*, by `footnotescale` and `footnoteleading` |
| rule | 0.4 of the width of the column by 0.4 | *same* |
| rule → first line; note → note | 9.4; 9.5 | *same* |
| mark at the note | raised, and ends 1.8em from the margin, where the text begins; later lines at the margin | *same* |
| later paragraphs of a note | indented by 1em | *same* |
| a raised mark: above its line, in the text and at a note | 3.6 and 2.8 | 4.8 and 3.8, by the font's own table |
| a mark wider than its room, as a word is | sticks out to the left | begins at the margin, with a space after it |
| notes on a page that is ragged | right below the text | at the foot ([5](#exceptions)) |
| `\marginpar`: width, distance, size | 65, 11, that of the text | *same* |
| its lines | justified | ragged ([6](#exceptions)) |
| between two of them | 5 | *same* |

texish's `footnotesep`, 6 plus 4 minus 2, is the space above the rule. LaTeX calls that `\skip\footins`, and has 9, of which the rule goes 3 back; its `\footnotesep` is the height of the first line of a note.

## Figures, tables and captions

| | LaTeX | texish |
|---|---|---|
| `floatsep`, `textfloatsep`, `intextsep` | 12 plus 2 minus 2, 20 plus 2 minus 4, 12 plus 2 minus 2 | *same* |
| places where nothing is said | `tbp` | *same* |
| `topfraction`, `bottomfraction`, `textfraction`, `floatpagefraction` | .7, .3, .2, .5 | *same* |
| `topnumber`, `bottomnumber`, `totalnumber` | 2, 1, 3 | *same* |
| a page of floats alone | in the middle, 8 plus 2fil between them | *same* |
| caption | "Figure 1: Text", centered if it is one line, justified if more | *same* |
| `abovecaptionskip` | 10 | *same* |
| `belowcaptionskip` | 0 | 10 ([7](#exceptions)) |
| `tabcolsep`; height of a row | 6; 8.4 and 3.6 | *same* |
| `\hline`, `\|`; rules of `booktabs` | 0.4; 0.8, 0.5, 0.8 | *same* |
| `longtable`: above and below | 12 plus 4 minus 4 | *same* |
| `fboxsep`, `fboxrule` | 3, 0.4 | *same* |

**Where a float goes** is LaTeX's, but for this:

- The order of the letters says what is tried first, `[bt]` the foot and then the top. LaTeX takes any order as "here, top, foot, page".
- A float that is too high for the part of the page that its places have, and does not ask for `p`, goes there all the same, if a fifth of the page is left for text, and else has a page of floats. LaTeX keeps it, and every one after it, to the end of the document.
- What needs a page to itself and is written where the page is still empty has that page at once.
- The limits do not hold in `multicols`, where `p` means the top of a column.

A heading straight under a figure at its place, `[h]`, has the larger of the two spaces between them, 33 from the caption to a `\section`. LaTeX adds them up, to 45.

## Formulas and theorems

| | LaTeX | texish |
|---|---|---|
| `abovedisplayskip`, `belowdisplayskip` | 10 plus 2 minus 5 | *same* |
| `abovedisplayshortskip`, `belowdisplayshortskip` | 0 plus 3, 6 plus 3 minus 3 | *same* |
| text → formula → text | 22, 22; after a short line 12, 18 | *same* |
| number of an equation | at the right margin, (1) | *same* |
| `predisplaypenalty`, `postdisplaypenalty`, `interdisplaylinepenalty` | 10000, 0, 10000 with `amsmath` | *same* |
| lines of `align` | 15.0 from one to the next | *same* |
| theorem | 8 plus 2 minus 4, head bold, body italic, with `amsthm` | *same* |
| text straight on after a theorem or a proof | is a new paragraph, indented | *same* |
| a blank line before a formula | an empty line: 24 from the text to the formula | makes no difference |

The short spaces are taken where the last line of the text above ends more than 2em before the formula begins, but at an `align` never. A formula with no line of text above it, but a heading, a list or another formula, has them too.

## The index and the list of works

| | LaTeX | texish |
|---|---|---|
| `thebibliography` | [1], .5em before the text, set in by the widest label; 20 from entry to entry | *same* |
| index: columns | 2, 35 apart | *same* |
| subentries; a line that runs over | 20 and 30 in; 40 | *same* |
| between groups | 10 plus 5 minus 3 | *same* |
| letters over the groups | none | there ([8](#exceptions)) |

## The package `book`

What is not here is as in `document`.

| | LaTeX | texish |
|---|---|---|
| both sides, chapters and parts on a recto | yes | *same* |
| foot of the page | flush in a book of two sides, ragged in one of one side | *same* |
| margins | inside 107.3, outside 162 | 106.8 and 160.2 |
| `headsep`, `footskip` | 18.07, 25.3 | *same* |
| chapter: from the top of the text to "Chapter 1", to the title, to the text | 72 with the leading, 50, 52 | *same* |
| "Chapter 1"; title | `\huge`, `\Huge`, bold, ragged | *same* |
| part: "Part I", title | `\huge`, `\Huge`, bold, 50 apart, in the middle of a page, an empty one after it | *same* |
| numbers and contents | to 1.1.1, `secnumdepth` and `tocdepth` 2 | *same* |
| contents: chapter, part | bold, 1em plus 1pt above; 12 bold, 2.25em plus 1pt above | *same* |
| figures and tables of a new chapter, in their lists | 10 between them | *same* |
| running head | slanted capitals, "CHAPTER 1. TITLE" on a verso, "1.1. TITLE" on a recto; in a book of one side the chapter on every page | *same* |
| page number | at the outer edge of the head; in the middle of the foot where a chapter opens | *same* |
| title page | `\LARGE`, `\large`, none bold, in the middle | *same*, but 1pt higher |
| front matter, `\mainmatter`, appendix | roman numbers, no chapter numbers; from 1; "Appendix A" | *same* |
| `\marginpar` | 125 wide | by the paper: what its margin has, from 50 to 125 |

It departs from the class in these, for a reason each:

- **An empty page before a chapter is empty.** ([9](#exceptions))
- **The contents list the bibliography and the index.** ([10](#exceptions)) In a book with parts there is space above the matter after the last part, so that the index does not look like a part of it.
- **The recto's head names the section at the top of the page**, the one its first line is in. LaTeX names the first section that begins on the page, though the text at its top is in the one before.
- **The first figure in the list of figures is 52 from the heading**, as the first line of the contents is. LaTeX has 62 there: the space between the figures of two chapters stands above the first chapter too.

A head in capitals is long. texish warns of a line that is too long, and `\chapter[Short]{…}` gives the head and the contents a short title. Half title, copyright page, dedication, epigraph and covers have nothing in LaTeX beside them.

## The package `letter`

The two are different things. LaTeX's class sets the sender at the right, and the reader's address wherever it falls. texish's stands the address in the window of an envelope, by the paper, and the sheet is folded there. So the head and the places are texish's own
([11](#exceptions)), and what is type and space is LaTeX's.

| | LaTeX | texish |
|---|---|---|
| type | 10 / 12 | *same* |
| width of the text | 345, in the middle | *same*; on a DIN letter from 25mm, where the address has to stand |
| margins above and below | by the class | 1in |
| `parindent`, `parskip` | 0, .7em | *same* |
| sender | 10, at the right | the name at 17, the rest at 9 / 12 |
| greeting → text, paragraph → paragraph | 19 | *same* |
| text → list, item → item | 23, 16 | *same* |
| quotations, centered text, listings: above and below | .4em beside `parskip` | *same* |
| `verse`: between stanzas | nothing | .4em, or they could not be told apart |
| closing and signature | from the middle of the line | *same*, `letterclosingindent` |
| text → closing | 22 to 24, by the letters in it | 24 |
| closing → signature | 54 | *same* |
| enclosures and copies | "encl: ", "cc: " | *same* |
| second page | the number at the foot | the reader, the date and "Page 2 of 2" at the head |

On American paper the address stands 133.5 from the left edge with the text, which is still in the window.

## Exceptions

These are texish's own. Most of them are things that LaTeX's users change with a package, or have to mend by hand.

1. **Lines may stretch by 3em more before one sticks out**, `emergencystretch`, in `base` and `document`. LaTeX has 0, and lets a word stand out in the margin.
2. **No page begins or ends with a single line of a paragraph.** LaTeX only counts it as a fault of 150, and does it now and then.
3. **Ragged and centered lines are evened out.** LaTeX's `\raggedright` fills no line and never hyphenates, so that one is short by a long word; the package `ragged2e` is there for it.
4. **A heading of many lines is ragged**, and so is its line in the contents. LaTeX justifies it, and stretches the few words of a line in bold type of 14pt. `titlesec` has `raggedright` for it.
5. **Footnotes stand at the foot of the page, also of a ragged one**, where a reader looks for them, and at one place on every page. LaTeX sets them right below the text there; the package `footmisc` has the option `bottom`.
6. **A note in the margin is ragged.** Justified in 65pt, a line has two spaces to stretch.
7. **There are 10pt below a caption where something follows it.** LaTeX has 0, so the caption over a table touches it: 12pt from the caption to the first line, no more than between two lines. The package `caption` and most journals mend this. Under a
   picture the two are the same.
8. **The groups of an index have their letters.** LaTeX leaves them to a style file of makeindex.
9. **An empty page is empty.** LaTeX prints the head of the chapter before on it; the package `emptypage` takes it away.
10. **The contents of a book list its bibliography and its index.** LaTeX's do not, and the package `tocbibind` adds them. In `document` they are not listed, as in an `article`.
11. **A letter goes into its envelope**, and its second page says whose it is.
12. **A float finds its page.** One that is too high for its places does not hold up all that come after it, and the letters are tried in the order in which they are written ([above](#figures-tables-and-captions)).

## The other packages

They have these defaults wherever they set none of their own. `resume` and `slides` set their pages, and have their lists closer; `slides` prints no day where there is no `\date`. In `bibliography` the space between entries is its own, and smaller than that of `thebibliography`.
A `map` is as wide as the text, and a `railroad` is broken at that width: 345pt, unless `width` in their options or a `\geometry` says otherwise.

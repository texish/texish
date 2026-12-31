# LaTeX's defaults

What a page of texish looks like where the document says nothing, beside what LaTeX's standard classes `article`, `book` and `letter` make of the same text, and what is to change so that who comes from LaTeX gets a page
that looks familiar.

**The rule.** An arbitrary choice takes LaTeX's value. Where texish does something really better, texish's stays, and this page says why.

**How it was measured.** LaTeX is pdfTeX of TeX Live 2026 with the fonts `lmodern` in T1, on letter paper. Its parameters were printed with `\the` and `\typeout` at 10, 11 and 12pt; whatever is made of several of them, as the
space around a heading, was read from the PDF: the baseline, the left and right end, the font and the size of every line, of the same text in both. texish is the engine of this branch at `-O2`. Lengths are in points of each system
([below](#the-point)). `a → b` is from one baseline to the next. Places in the source are those of commit 5d122bfd: `P` is `texish/engine/parameters.avin`, `B` is `packages/base.texish`, `D` is `packages/document.texish`, `K` is
`book.texish` and `L` is `letter.texish` of the packages of those names.

In the last column **change** means that LaTeX's value is taken, *alike* that nothing is to be done, *stays* that texish keeps its own, and Q with a number that it is one of the [questions](#questions).

## Decided

- `clubpenalty` and `widowpenalty` stay 10000. LaTeX, as measured here, has 150 for both.
- `emergencystretch` stays 3em. LaTeX has 0.
- Marks hang in the margin (protrusion) from the start. LaTeX does it only with `microtype`. In the commit measured here it is still off (P 377, and `docs/reference/paragraphs.md` 116 says so), so it is to be turned on where that is not done already.
- Listings, `code` too, are in the monospaced family of the document, and no longer in JetBrains Mono.
- The text block, the space around formulas and floats, `headsep`, `footskip` and `parskip` are LaTeX's, as in the tables here.

## The point

TeX has 72.27 points to the inch and texish 72. **The values keep LaTeX's numbers**: 345pt of LaTeX is 345pt here, as 10pt type is 10pt type. Everything a class sets is then larger by the same 0.375%, type and lengths alike, so lines
break at the same words. Only paper is measured in inches, and what is larger comes off its margins.

Over a page it makes this difference: the text is 1.29pt (0.46mm) wider, and the page number stands 2.2pt (0.8mm) further below the first line. To convert the lengths and not the type is worse than either. Tried with 60 paragraphs,
306 lines, no protrusion in either:

| In texish | Lines the same as LaTeX's |
|---|---|
| LaTeX's numbers | 273 |
| and LaTeX's space after a sentence ([below](#lines-and-paragraphs)) | 282 |
| the same, with the text block converted to 343.7 by 547.9pt | 255 |

The first has 306 lines on 7 pages, as LaTeX has. With the spaces after all marks as LaTeX has them, all 306 are the same.

With marks in the margin and LaTeX's space after a sentence 282 lines are the same too, so that costs no likeness. A document that needs a true length says inches or millimetres, which are the same in both.

## The page

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| width of the text | 468 | 345 | **change** | P 343 |
| height of the text | 648 | 550: 45 lines | **change** | P 344 |
| margins left and right | 72 | equal, 134.3 | **change** | P 388 |
| top of the page to the text | 72 | 125.3 | **change** | P 389 |
| `headsep` | 18, to the baseline of the head | 25, to the bottom of a box 12 high, and the baseline of the head is on that | **change**: 25 | P 390 |
| `footskip` | 24 | 30 | **change** | P 391 |
| `topskip` | 10 | 10 | *alike* | D 92 |
| `maxdepth` | none: the depth of the last line had to fit | 5, half of `topskip` | **change**: 5 | |
| foot of the page | ragged | ragged | *alike* | D 95 |
| page number | centered at the foot, 10pt | the same | *alike* | D 109 |
| head | none | none | *alike* | |
| gap of columns, rule between them | 1em, none | `columnsep` 10, none | **change**: `columnsep`, the same at 10pt | `page_matter.avin` 410 |
| space around `multicols` | 0 | 12 plus 4 minus 3 (package `multicol`) | **change** | `page_matter.avin` 398 |
| two columns for the whole document | there is no option | text 469 wide, no margins but 1in | not a default | |

The text of the same 60 paragraphs is 5 pages long now and 7 with LaTeX's block.

**A page is as high as its last baseline.** The depth of the last line hangs below the block, up to `maxdepth`; what is deeper counts. As measured in LaTeX:

- Without notes the last baseline of a full page is at the foot of the block, `\raggedbottom` or not. With notes it is that of the last note, whose last line is as deep as a strut.
- Text above notes fits by its last baseline too. Its depth goes into the space above the notes, which shrinks for it, and so above a float at the foot. A float counts with all its depth: nothing hangs below one.
- Columns end as a page does.

Ten pages of text with notes and floats, seven with notes and six without either end at the same lines as LaTeX's, where `clubpenalty`, `widowpenalty` and `parskip` are the same.

**The block goes by the paper and the size of the type**, so it is computed and is no four numbers. What LaTeX does was found from the papers and sizes measured; this gives them all, to within the point that LaTeX rounds down to:

- The width is the paper less 2in, and at most 345pt at 10pt, 360 at 11pt and 390 at 12pt.
- The height is as many whole lines as go into the paper less 3.5in, and `topskip`. On letter paper that is 45 lines exactly in texish, 540 / 12, so the division needs a hair of tolerance.
- What the paper has left at the sides is halved, or in a document on both sides 0.4 of it is inside and 0.6 outside.
- What it has left above and below, less 1in at each and less the head (12 high), `headsep`, the text and `footskip`, is halved.

| Paper, type | Text | Left | Top | On both sides, left of a recto and of a verso |
|---|---|---|---|---|
| letter, 10pt | 345 × 550 | 134.3 | 125.3 | 107.3, 161.3 |
| letter, 11pt | 360 × 541.4 | 126.3 | 130.3 | 101.3, 152.3 |
| letter, 12pt | 390 × 548.5 | 111.3 | 126.3 | 89.3, 134.3 |
| A4, 10pt | 345 × 598 | 125.3 | 126.3 | 100.3, 151.3 |
| A4, 11pt | 360 × 595.8 | 118.3 | 127.3 | 94.3, 142.3 |
| A4, 12pt | 390 × 592 | 103.3 | 129.3 | 82.3, 124.3 |
| A5, 10pt | 276 × 346 | 72.3 | 128.3 | 58.3, 86.3 |
| B5, 10pt | 345 × 466 | 77.3 | 125.3 | 63.3, 92.3 |

LaTeX rounds the measure and the margins down to whole points; texish does not, so the text stands in the middle. A text block always has one line at least, on paper too low for these margins as well.

The document says where the text stands across the page and down it apart from one another: `\geometry{left=1in}` leaves the height to the paper. `headsep`, `footskip` and `twoside` in a `\geometry` have the block asked for again too, where it is still the paper's.

It has to be asked for again wherever the paper is chosen: `-p a4`, `paper` in the manifest, `\geometry{a4paper}`. Today a change of the paper keeps the margins (`geometry.avin` 113 to 135), which is right once a document has set one, and not before.

## Lines and paragraphs

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| `parindent` | 15 | 15 | *alike* | D 93 |
| `parskip` | 0 | 0 plus 1 | **change**: the line goes, P has it | D 94 |
| the first paragraph of a document | flush | indented | **change** | `engine.avin` 455 |
| `baselineskip` | 12 | 12 | *alike* | B 23 |
| `lineskip`, `lineskiplimit` | 1, 0 | 1, 0 | *alike* | P 336 |
| space between words | 3.33 plus 1.67 minus 1.11 | the same | *alike* | `glue.avin` 100 |
| space after a sentence | 5.00 plus 1.67 minus 1.11 | 4.44 plus 5.00 minus 0.37 | **change** | `glue.avin` 104 |
| after a colon | 5.00 plus 1.67 minus 1.11 | 4.44 plus 3.33 minus 0.56 | **change** | `space_factor.avin` 50 |
| after a semicolon, after a comma | 5.00 plus 1.67 minus 1.11, that between words | 3.33 plus 2.50 minus 0.74, 3.33 plus 2.08 minus 0.89 | **change** | `space_factor.avin` 50 |
| `tolerance`, `pretolerance` | 200, 100 | 200, 100 | *alike* | P 357 |
| `emergencystretch` | 30 | 0 | *stays* | B 116 |
| `hyphenpenalty`, `exhyphenpenalty` | 50, 50 | 50, 50 | *alike* | P 359 |
| `adjdemerits`, `doublehyphendemerits`, `finalhyphendemerits` | 10000, 10000, 5000 | the same | *alike* | P 371 |
| `linepenalty` | 10 | 10 | *alike* | P 362 |
| `relpenalty`, `binoppenalty` | 500, 700 | 500, 700 | *alike* | P 363 |
| `hbadness`, `uchyph` | 1000, 1 | 1000, 1 | *alike* | P 361 |
| least letters of a word before a hyphen and after it | 2, 3 in English, by the patterns | 2, 3 | *alike* | `hyphenation/reader.avin` 225 |
| `clubpenalty`, `widowpenalty` | 10000 | 150 | *stays* | P 381 |
| `brokenpenalty`, a page that ends in a hyphen or a dash | there is none | 100 | **change** ([Q 7](#questions)) | |
| `displaywidowpenalty` | there is none | 50 | no, `widowpenalty` is 10000 | |
| `interlinepenalty` | 0 | 0 | *alike* | P 383 |
| protrusion | off in this commit | off | on, as [decided](#decided) | P 377 |
| `\sloppy` | 9999 and 3em | the same | *alike* | B 121 |
| `\smallskip`, `\medskip`, `\bigskip` | 3, 6, 12, each plus and minus a third | the same | *alike* | B 32 |
| `\raggedright`, `\raggedleft`: fill of the lines | evened, `raggedstretch` 2em, hyphens for 500 | 0 plus 1fil, hyphens for 50 | *stays* ([1](#exceptions)) | B 82 |
| `\centering`: fill of the lines | the same | the same | *stays* ([1](#exceptions)) | B 86 |
| the indent of a paragraph in all three | that of the text, 15 | 0 | **change** | B 86 to 110 |

The indent in `\centering` is a fault as well: the first line of a paragraph is 7.5pt off the center.

The four lines about the spaces are one change: TeX's rule, by which a space goes by the space factor of what is before it. The factor is there already, `spaceFactor`; only whether it is above 1500 is asked today. From a factor f
the stretch is f / 1000 times that between words and the shrink 1000 / f times, and from 2000 on a third of the space is added. Languages that have no wider space after a sentence go on without it, in all four lines.

`xspaceskip` is 0 from the start, as in TeX: where a document sets it, it is the space from a factor of 2000 on, as it stands. After a capital, whose factor is 999, the space is that between words, which TeX lets stretch a thousandth less. After `Mr.` and the other
abbreviations texish knows it stays that between words, where LaTeX has that after a sentence unless one writes `Mr.~`. A monospaced font has one space everywhere, which is rigid.

## Sizes

Sizes and leadings of the declarations, at the three sizes of the text. texish has those of 10pt alone, and its leadings are all 1.2 times the size. Place: B 142 to 151. All ten **change**, in size, in leading or in both, but for `\normalsize`.

| | texish now | LaTeX, 10pt | 11pt | 12pt |
|---|---|---|---|---|
| `\tiny` | 5 / 6 | 5 / 6 | 6 / 7 | 6 / 7 |
| `\scriptsize` | 7 / 8.4 | 7 / 8 | 8 / 9.5 | 8 / 9.5 |
| `\footnotesize` | 8 / 9.6 | 8 / 9.5 | 9 / 11 | 10 / 12 |
| `\small` | 9 / 10.8 | 9 / 11 | 10 / 12 | 10.95 / 13.6 |
| `\normalsize` | 10 / 12 | 10 / 12 | 10.95 / 13.6 | 12 / 14.5 |
| `\large` | 12 / 14.4 | 12 / 14 | 12 / 14 | 14.4 / 18 |
| `\Large` | 14 / 16.8 | 14.4 / 18 | 14.4 / 18 | 17.28 / 22 |
| `\LARGE` | 17 / 20.4 | 17.28 / 22 | 17.28 / 22 | 20.74 / 25 |
| `\huge` | 20 / 24 | 20.74 / 25 | 20.74 / 25 | 24.88 / 30 |
| `\Huge` | 25 / 30 | 24.88 / 30 | 24.88 / 30 | 24.88 / 30 |

(`\tiny` at 10pt is alike too, by the rule of 1.2.) The styles of titles and headings should name these declarations, `\Large` and not `\fontsize{14}`, as LaTeX's do; then they follow one table.

**The other values at 11 and 12pt.** What LaTeX gives in em or ex goes along by itself and needs no table. These do not:

| | 10pt | 11pt | 12pt |
|---|---|---|---|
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

LaTeX has less space around formulas and lists in `\small` and `\footnotesize` (6 plus 2 minus 4 around a formula at 8pt). It is left out: texish has no setting that goes by the size, and what is set so small is seldom a list.

## Headings

LaTeX gives the spaces in ex of the text (4.31pt), and so should texish, as macros, `\newcommand{\sectionabove}{3.5ex plus 1ex minus .2ex}`: they then follow the size and the typeface.

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| `\section`: size, weight | 14 on 16.8, bold | 14.4 on 18, bold | **change**: `\Large` | D 71 |
| above | 14 plus 3 minus 1 | 3.5ex plus 1ex minus .2ex = 15.07 | **change** | D 531 |
| below | 8 plus 2 | 2.3ex plus .2ex = 9.90 | **change** | D 532 |
| `\subsection`: size | 12 on 14.4, bold | 12 on 14, bold | **change**: `\large` | D 72 |
| above | 12 plus 3 minus 1 | 3.25ex plus 1ex minus .2ex = 13.99 | **change** | D 561 |
| below | 6 plus 1 | 1.5ex plus .2ex = 6.46 | **change** | D 562 |
| `\subsubsection`: size | 11 on 13.2, bold | 10 on 12, bold | **change**: `\normalsize` | D 73 |
| above | 10 plus 2 minus 1 | as `\subsection` | **change** | D 589 |
| below | 5 plus 1 | as `\subsection` | **change** | D 590 |
| `\paragraph`: above | 6 plus 2 minus 2 | 3.25ex plus 1ex minus .2ex | **change** | D 798 |
| space to the text | 6 | 1em = 10 | **change** | D 799 |
| `\subparagraph`: above | 3 plus 1 minus 1 | as `\paragraph` | **change** | D 807 |
| space to the text; indent | 6; `parindent` | 1em; `parindent` | **change**: 1em | D 808 |
| from the number to the title, all levels | 10 | 1em of the heading's font: 16.2, 13.5, 11.5 | **change**: 1em, in the style of the heading | D 533, 563, 591 |
| levels with a number | section to subsubsection | the same in `article` | *alike* | |
| first paragraph below | flush | flush | *alike* | |
| a long title: later lines | under the title, not the number | the same | *alike* | |
| a long title: its lines | ragged | justified | *stays* ([2](#exceptions)) | B 65, `\leftpar` |

From line to line with nothing stretched, which is what a test should hold to:

| | text → heading | heading → text |
|---|---|---|
| `\section` | 26.0 now, 33.07 | 20.0 now, 21.90 |
| `\subsection` | 24.0 now, 28.00 | 18.0 now, 18.45 |
| `\subsubsection` | 22.0 now, 26.00 | 17.0 now, 18.45 |
| `\paragraph`, `\subparagraph` | 18.0 and 15.0 now, 26.00 | |

What the table leaves open, as it is built:

- `em` is the size of the type in texish and the font's own in LaTeX, where the bold cuts of Latin Modern have 1.125 and 1.15 times the size. So the space after the number is 1.125em, and 1.15em in `\subsubsection`.
- A heading straight under another has the space below that one alone: 23.90 from `\section` to `\subsection`, 18.45 from there to the next, 21.90 from `\section` to `\paragraph`.
- The first line of a heading has the leading of its style above it, 18 and not 12, whether the title has one line or more.

## Title and abstract

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| title | 17 on 20.4 | 17.28 on 22 | **change**: `\LARGE` | D 65 |
| author, date | 12 on 14.4 | 12 on 14 | **change**: `\large` | D 67 |
| top of the text → title | 23.5 | 52.0: 2em above it | **change** | D 327 |
| title → author | 19.1 | 29.0: 1.5em | **change** | D 330 |
| author → date | 15.0 | 23.5: 1em | **change** | D 331 |
| date → text | 24.0 | 37.0: 1.5em | **change** | D 328 |
| no `\date` | no date | that of today | **change**, Q 3 | D 303 |
| date → "Abstract" | 30.0 | 36.0 | **change** | D 372 |
| "Abstract" | 10, bold | 9, bold | **change** | D 69 |
| "Abstract" → text | 14.0 | 15.7 | **change** | D 374 |
| text of the abstract | 9 on 11 | 9 on 11 | *alike* | D 70 |
| its margins | 28 | 25, 2.5em | **change** | D 371 |
| its first line | flush | indented by 1.5em, and all its paragraphs | **change** | D 394 |
| abstract → text | 12.0 | 18.0 | **change** | D 373 |

The subtitle is texish's own. It keeps its size between the two others, 13, and stands 17.6pt below the title.

As it is built: the space from the author to the date is .947em, since the box of LaTeX's authors takes half a point off the 1em. An indent of 1.5em in the abstract is 13.87 in LaTeX, whose em at 9pt is 9.25, and so 1.541em here. The margins are 2.5em of the text
when the package is loaded, as LaTeX's are. An abstract with text above it has 19.0 from that to "Abstract". Without a date, or without an author, neither a line nor a space is left; LaTeX leaves the line of a missing author empty, and warns of it. Under a heading "Abstract"
is 20.90 from it, and in the midst of a paragraph LaTeX has 13.67 in place of 15.67 below the word: that is an accident of its lists, and is not taken.

## Contents and lists

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| section: type | as the text | bold, its page too | **change** | D 657 |
| section: dots | dots | none | **change** | D 661 |
| section: above | 0 | 1em plus 1pt | **change** | D 658 |
| indent of subsection, subsubsection | 18, 36 | 1.5em, 3.8em | **change** | D 667, 675 |
| number | as wide as it is, and 8 more | in a box of 1.5em, 2.3em, 3.2em, so that titles stand under each other | **change**: `contentssectionnumberwidth` in place of `…numbersep` | D 660, 668, 676 |
| dots | 5pt from one to the next | 7.78pt: a stop and 9 math units | **change** | D 639 |
| room for the page number | its width, and 6 | a box of 1.55em | **change** | D 641 |
| margin at the right of a title of many lines | 36 | 2.55em | **change** | D 642 |
| heading | a `\section*` | the same | *alike* | D 719 |
| lowest level | subsubsection | the same in `article`, `tocdepth` 3 | *alike* | |
| figures and tables: indent, number | 0, its width and 8 | 1.5em, a box of 2.3em | **change** | D 735, 736 |

The box of the number is 1.5em for a section too, and the box of the page is the margin at the right of a section's title. A title of many lines goes on where titles begin, also one without a number. Two things are texish's: a number too wide
for its box moves its title to 0.3em after it, where LaTeX prints the one over the other (`10.10` leaves 0.2pt), and a page number too wide for its box keeps to the margin. Titles of many lines stay ragged, as headings are.

`secnumdepth` and `tocdepth` are counters as in LaTeX, 3 in `document`.

## Lists

LaTeX has the space between two items in two parts, `itemsep` and `parsep`; the second is also between the paragraphs of an item. texish has only the first, and the paragraphs of an item are set as those of the text. So there is a new
setting, `parsep`, 4 plus 2 minus 1, which `itemsep` is added to. **A package that sets `itemsep` to 0 sets this to 0 too.**

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| indent of the four levels | 22 each | 2.5em, 2.2em, 1.87em, 1.7em: 25, 22, 18.7, 17 | **change**: `leftmargini` to `leftmarginiv` in place of `listindent` | D 878 |
| `labelsep` | 5 | .5em | **change**: .5em, the same at 10pt | D 879 |
| label | ends `labelsep` before the text | the same | *alike* | |
| text → first item | 20 | 20 | *alike* | D 969 |
| the same after a blank line | 22 | 22 | *alike* | `blocks` |
| item → item, level 1 | 16 | 20 | **change** | D 971 |
| level 2 | 14 | 16 | **change** | D 974 |
| levels 3 and 4 | 14 | 14 | *alike* | D 974 |
| item → list in it, level 2 | 16 | 20 | **change** | D 972 |
| level 3, level 4 | 16, 16 | 16, 14 | **change** the last | D 972 |
| end of a list in it → next item of level 1 | 16 | 20 | **change** | D 973 |
| second paragraph of an item | indented by 15, no space | flush, `parsep` above | **change** | D 990 |
| bullets | • – ∗ · | • – ∗ ·, the dash bold | **change**: the dash bold | D 1608 |
| numbers | 1. (a) i. A. | the same | *alike* | D 903 |
| `description`: term | bold, at the margin, 5 before the text | the same | *alike* | D 1099 |
| `description`: indent of the text | 22 | 25 | **change**, with the first line | D 1099 |
| `noitemsep`, `nosep` | as in `enumitem` | the same, with `parsep` | **change**: `parsep` with them | D 1036 |

So it is built, with what LaTeX has where these rows say nothing:

- A quotation counts as a level, as in LaTeX: one in an item is set in by 22 and has the spaces of the second level, and so has a list in a quotation. `center`, `flushleft` and `flushright` take the space of the level they are in.
- The mark of an item goes by the lists of its own kind around it, so the first `enumerate` in an `itemize` has 1. and not (a). It went by all lists.
- `sublistabove`, `sublistbelow` and `subitemsep` are those of the second level, with `subparsep` beside them, and `subsublistabove`, `subsublistbelow` and `subsubparsep` those from the third on.
- A list deeper than the fourth level goes on as the fourth does. LaTeX has 1em there, and stops after the sixth.
- Three differences are left, none of them in the tables. After a blank line a list of the third level or deeper stands 2pt further from the text, as all blocks do, where LaTeX has 1. A listing in the second level and deeper has the 8pt of any
  other, where LaTeX has 4 and 2. A list that an item begins with has its first mark on a line of its own, where LaTeX puts it beside that of the item.

## Quotations, verse and centered text

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| `quote`: size | nine tenths of the text's | as the text | **change** | B 283 |
| margins | 20 | 2.5em | **change** | B 282 |
| space above and below | 8 plus 2 minus 4 | the same | *alike* | B 280 |
| later paragraphs | indented, no space | flush, `parsep` above | **change** | B 310 |
| `quotation`: size | nine tenths | as the text | **change** | B 294 |
| margins | 40 | 2.5em | **change** | B 293 |
| indent | none at the first paragraph, then `parindent` | 1.5em at all | **change** | B 310 |
| `verse`: size | nine tenths | as the text | **change** | B 355 |
| margins | 20 | 2.5em | **change** | B 352 |
| a line that runs over | 15 further in | 1.5em | **change**, the same at 10pt | B 353 |
| between stanzas | 6 plus 2 minus 1 | 4 plus 2 minus 1 | **change** | B 354 |
| `center`, `flushleft`, `flushright`: above and below | 8 plus 2 minus 4 | the same | *alike* | B 201 |
| `verbatim`: above and below | 0 | 8 plus 2 minus 4, and 2 more after a blank line | **change**: the space of a block | `listings.avin` 249 |
| `code`: above and below | 0 | 6 plus 2 minus 2 in `listings`, which has no size of its own either | **change**: that of `verbatim` | `listings.avin` 249 |
| typeface of `code` | JetBrains Mono | that of the text in `listings`; `minted` and `verbatim` the monospaced family | **change** | `listings.avin` 92 |

The space between the paragraphs of a quotation is `quoteparsep` and does not follow `parsep`: a document or a package that has its lists close, with `parsep` 0, would else have quotations whose paragraphs nothing tells apart. In a listing with a caption the
spaces are those of the caption and of the whole, and the code in it has none of its own. Centered and ragged lines keep the margins of the list or quotation they are in, as in LaTeX; `center` in an item was centered on the page.

## Footnotes and notes in the margin

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| size | 8, by `footnotescale` | 8; 9 at 11pt, 10 at 12pt | *alike* at 10pt | P 401 |
| leading | 8, `footnoteleading` 1 | 9.5 | **change**: that of `\footnotesize` | P 402 |
| space above the rule | 10 | 6 plus 4 minus 2: 9 and 3 back | **change** | P 400 |
| rule | 144 by 0.4 | 0.4 of the width of the column, 138, by 0.4 | **change** | `style.avin` 41 |
| rule → first line | 8.4 | 9.4 | **change**, by the leading | |
| note → note | 8 | 9.5 | **change** | |
| mark in the text | raised, 7pt | the same | *alike* | |
| mark at the note | "1." at the margin | raised, and ends 1.8em from the margin, where the text begins; later lines at the margin | **change** | `page_matter.avin` 262 |
| the paragraphs of a note | flush | indented by 1em | **change** | `page_matter.avin` 258 |
| `\marginpar`: width, distance | 54, 10 | 65, 11 | **change** | D 857 |
| size | 8 on 9.6 | that of the text | **change** | D 860 |
| lines | ragged | justified | *stays* ([3](#exceptions)) | D 860 |
| between two notes | 5 | 5 | *alike* | D 859 |

LaTeX's `\footnotesep` is another thing than texish's `footnotesep`: the height of the strut of a note. texish's is the space above the rule, which LaTeX calls `\skip\footins`. The page of settings should say so. LaTeX's rule goes 3 back up into that space, so texish's 6 are its 9.

- The 1.8em and the 1em are of Latin Modern at 8pt, whose em is 8.5: 15.3 and 8.5. They are kept as parts of the size, 1.9125 and 1.0625, for every typeface.
- A marker that is wider than that, as a word is, begins at the margin and has a space after it. LaTeX lets it stick out to the left of the text.
- On a page that is ragged the notes stay at the very foot. LaTeX sets them right below the text there.
- The first line of a `\marginpar` is level with the line it is written in, whatever the size of either.

## Figures, tables and captions

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| `floatsep` | 8.5 | 12 plus 2 minus 2 | **change** | P 405 |
| `textfloatsep` | 14 | 20 plus 2 minus 4 | **change** | P 406 |
| `intextsep` | 12 plus 2 minus 2 | the same | *alike* | P 407 |
| places where nothing is said | `tb` | `tbp` | **change**, with `p`, Q 4 | D 1146 |
| most of a page for floats at its top | 0.8 | `topfraction` 0.7 | **change** | `builder.avin` 426 |
| `bottomfraction` | 0.3 | 0.3 | *alike* | P 409 |
| `textfraction` | 0.2 | 0.2 | *alike* | P 408 |
| most floats at the top, at the foot, on a page | no limit | 2, 1, 3 | Q 7 | `float_order.avin` |
| a page of floats alone | begins at the top | in the middle, 8 plus 2fil between them, for floats that fill half a page | **change** | `builder.avin` 426 |
| caption: type | as the text | the same | *alike* | D 81 |
| caption: form | "Figure 1: Text" | the same | *alike* | D 1379 |
| caption: one line, more lines | centered, justified | the same | *alike* | D 1392 |
| `abovecaptionskip` | 10 | 10 | *alike* | D 1181 |
| `belowcaptionskip` | 10 | 0 | *stays* ([4](#exceptions)) | D 1182 |
| `tabcolsep` | 6 | 6 | *alike* | P 412 |
| height of a row | 12, 8.4 and 3.6 | the same | *alike* | `tables.avin` 229 |
| `\hline`, `\|` | 0.4 | 0.4 | *alike*: a `\|` makes a table 0.4 wider, as with the package `array` | `spacing.avin` 19 |
| `booktabs`: rules | 0.8, 0.5, 0.8 | the same | *alike* | `table_mode.avin` 427 |
| `booktabs`: spaces | 1.72 above a rule, 2.80 below | the same | *alike* | `table_mode.avin` 450 |
| `longtable`: above and below | 12 plus 4 minus 4 | the same | *alike* | D 1258 |
| `fboxsep`, `fboxrule` | 3, 0.4 | the same | *alike* | `known_variables.avin` 70 |

**Where a float goes** is LaTeX's, but for this:

- The order of the letters says what is tried first, `[bt]` the foot and then the top. LaTeX takes any order as "here, top, foot, page".
- A float that is too high for the part of the page that its places have, and does not ask for `p`, goes there all the same, if a fifth of the page is left for text, and else has a page of floats. LaTeX keeps it, and every one after it, to the end of the document.
- What needs a page to itself and is written where the page is still empty has that page at once.
- The limits do not hold in `multicols`, where `p` means the top of a column.

The line after a float in the text is spaced from the line before the float, as in LaTeX. `!` goes past a `\suppressfloats` too.

## Formulas and theorems

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| `abovedisplayskip`, `belowdisplayskip` | 8.3 plus 1.7 minus 1.7 | 10 plus 2 minus 5 | **change** | P 334 |
| `abovedisplayshortskip`, `belowdisplayshortskip` | there are none | 0 plus 3, 6 plus 3 minus 3 | **change**: two new parameters | `display.avin` 154 |
| number of an equation | at the right margin, (1) | the same | *alike* | D 448 |
| `predisplaypenalty`, `postdisplaypenalty` | 10000, 0 | the same | *alike* | P 368 |
| `interdisplaylinepenalty` | 10000 | 100, and 10000 with `amsmath` | *alike*, with `amsmath` | P 370 |
| between the lines of `align` | 15.0 from line to line | the same | *alike* | `math/lengths.avin` |
| theorem: space, head, body | 8 plus 2 minus 4, bold, italic | the same in `amsthm` | *alike* | `math.texish` 117 |
| proof: head | italic, "Proof." | the same | *alike* | `math.texish` 127 |
| text straight on after a theorem or a proof | goes on flush | is a new paragraph, indented | **change** | `math.texish` 252 |

TeX takes the short spaces where the last line of the text above ends more than 2em before the formula begins; at `align` it never does. Measured: text →
formula 12 and formula → text 18, where it is 22 and 22 otherwise. It is the one thing on this page that a reader sees most often in a mathematical text.

What else was measured, and is done as in LaTeX:

- A formula with no line of text above it, but a heading, a list or another formula, has the short spaces. The space of the block or the heading above parts the two, and from one formula to the next it is 18.
- A `split` in an `equation` has the usual spaces, an `aligned` may have the short ones. A `multline` begins 3 further down.
- A formula with its number at the left, `\leqno`, has the usual spaces. Where the number has no room beside the formula, there is no space on the side where its line is.

A blank line before a formula makes no difference in texish: the line above counts as it does without. LaTeX sets an empty line there, 24 from the text to the formula in place of 12, which its guides warn of.

## The index and the list of works

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| `thebibliography`: label | [1], ends 5 before the text | the same | *alike* | D 1590 |
| indent of the text | at least `listindent`, 22 | the widest label and `labelsep`: 20.6 | **change** | D 1584 |
| entry → entry | 12 | 20: `itemsep` and `parsep` | **change** | D 1590 |
| index: columns | 2, 1em apart | 2, 35pt apart | **change** | D 1493 |
| subentries | 10 for each level | 20, 30 | **change** | D 1494 |
| a line that runs over | 20 further in | 40 from the edge of the column | **change** | D 1495 |
| between groups | 8 plus 3 | 10 plus 5 minus 3 | **change** | D 1496 |
| below `thebibliography` | 0 | 10 | **change** | |
| letters over the groups | there | none | *stays* ([5](#exceptions)) | D 1528 |

## The package `book`

Read from the class `book` at 10pt. What is not here is as in `document`.

| Default | texish now | LaTeX | Done | Place |
|---|---|---|---|---|
| both sides, chapters and parts on a recto | yes | yes | *alike* | K 89, 119 |
| foot of the page | ragged | flush in a book of two sides, ragged in one of one side | **change** | |
| margins | 72 | inside 107.3, outside 162 | **change**, by [the rule of the page](#the-page) | P 388 |
| `headsep`, `footskip` | 18, 24 | .25in and .35in: 18.07, 25.3; 19.9 and 27.5 at 11pt, 19.9 and 30 at 12pt | **change** | |
| chapter: above | 36 | 50 | **change** | K 606 |
| "Chapter 1" | 14, bold | 20.74 on 25, bold | **change**: `\huge` | K 60 |
| "Chapter 1" → title | 28.4 | 50: 20 between them | **change** | K 608 |
| title | 24 on 28.8, bold, ragged | 24.88 on 30, bold, ragged | **change**: `\Huge` | K 61 |
| title → text | 32 | 52: 40 below | **change** | K 607 |
| a chapter without a number | 36 above, the same type | 50 above, the same type | **change** | K 606 |
| part: "Part I", title | 18, 28, bold | 20.74, 24.88, bold | **change**: `\huge`, `\Huge` | K 62 |
| "Part I" → title | 44.5 | 50: 20 between them | **change** | K 509 |
| part: place, an empty page after it | in the middle; yes | the same | *alike* | K 507 |
| numbers | to 1.1.1.1 | to 1.1.1, `secnumdepth` 2 | **change** | there is no setting |
| contents | to the subsubsection | to the subsection, `tocdepth` 2 | **change** | there is no setting |
| contents: chapter | as the text, with dots, 0 above | bold, no dots, 1em plus 1pt above; number in 1.5em | **change** | K 78, 775 |
| contents: section, subsection | in by 18, 36 | in by 1.5em, 3.8em; number in 2.3em, 3.2em | **change** | K 779 |
| contents: part | "Part I", 10 bold, dots, 12 above | "I", 12 bold, no dots, 2.25em plus 1pt above | **change** | K 77, 768 |
| figures and tables of a new chapter, in their lists | nothing between | 10 between | **change** | K 810 |
| running head | the title in the middle, italic, 9, the chapter on a verso and the section on a recto | slanted capitals of 10, at the inner edge: "CHAPTER 1. TITLE" on a verso, "1.1. TITLE" on a recto | **change** | K 735 |
| page number | at the outer edge of the foot | at the outer edge of the head | **change** | K 157 |
| the page a chapter opens on | number at the outer edge of the foot | in the middle of the foot, no head | **change** | K 157, 734 |
| empty pages before a chapter | empty | head and number | *stays* ([6](#exceptions)) | D 146 |
| title page: type | 24 bold, 14, 12 | 17.28, 12, 12, none bold | **change** | K 66 |
| title page: spaces | 36 and 14 | 3em and 1.5em | **change** | K 252 |
| title page: place, page after it | in the middle, empty | the same | *alike* | K 249 |
| front matter: roman numbers, chapters without number, in the contents | yes | yes | *alike* | K 165 |
| `\mainmatter` from 1, appendix "Appendix A" | yes | yes | *alike* | K 172, 555 |
| the bibliography and the index in the contents | listed | not | *stays* ([7](#exceptions)) | K 826 |
| `\marginpar`: width, distance | 54, 10 | 125, 7; 116 and 98 at 11 and 12pt | **change** | D 857 |

A head in capitals is long: in LaTeX the head of a chapter with a title of twelve words ran off the paper. texish warns of a line that is too long and has the short title, `\chapter[Short]{…}`; the README of `book` should show it.
Half title, copyright page, dedication, epigraph and covers have nothing in LaTeX beside them and stay.

## The package `letter`

The two are different things. LaTeX's class sets a letter of 1985: the sender at the right, the reader's address wherever it falls. texish's stands its address in the window of an envelope, by the paper, and folds the sheet there. That is the better
one for who has envelopes, and it cannot have LaTeX's places as well. So the head and the places stay, and what is type and space is LaTeX's (Q 5).

| Default | texish now | LaTeX, 10pt | Done | Place |
|---|---|---|---|---|
| type | 11 on 14 | 10 on 12 | **change** | L 67 |
| width of the text | 432 | 345 | **change** | L 76 |
| `parindent`, `parskip` | 0, 7 plus 2 minus 1 | 0, .7em | *alike* in number, without its stretch | L 69, 70 |
| place of sender, address and date | by the window of the envelope | sender and date at the right, address at the left, 2 to 3 lines apart | *stays* ([8](#exceptions)) | L 84 |
| sender | the name at 17, the rest at 9 on 12, at the right | all 10, at the right | *stays*, with its place | L 97, 98 |
| "Dear Bob," → text | 21 | 19 | **change**, by the type | L 70 |
| text → list, item → item | 21, 21 | 23, 16 | **change** | L 71 to 73 |
| closing and signature | at the left margin | from the middle of the line | **change** | L 290 |
| closing → signature | 61 | 54 | **change** | L 94 |
| text → closing | 28 | 24 | **change** | L 93 |
| enclosures and copies | "Enclosures", "Copies", 9 on 12 | "encl: ", "cc: ", of the size of the text | **change** | L 104, 109 |
| second page: head | name, date, "Page 2 of 2", 9 | none | *stays*: a page that is lost is missed | L 236 |
| second page: foot | nothing | the number, in the middle | *stays*, with the head | L 77 |

## Exceptions

These are texish's, and stay. Each is a thing that LaTeX's own users change with a package, or have to mend by hand.

1. **Ragged and centered lines are evened out.** LaTeX's `\raggedright` fills no line and never hyphenates, so that one is short by a long word; the package `ragged2e` is there for it. The indent does become 0.
2. **A heading of many lines is ragged.** LaTeX justifies it, and stretches the few words of a line in bold type of 14pt. `titlesec` has `raggedright` for it.
3. **A note in the margin is ragged.** Justified in 65pt, a line has two spaces to stretch. Its size is LaTeX's.
4. **There are 10pt below a caption where something follows it.** LaTeX has 0, so the caption over a table touches it: 12pt from the caption to the first line, no more than between two lines. The package `caption` and most journals mend this. Under a
   picture the two are the same.
5. **The groups of an index have their letters.** LaTeX leaves them to a style file of makeindex.
6. **An empty page is empty.** LaTeX prints the head of the chapter before on it; the package `emptypage` takes it away.
7. **The contents of a book list its bibliography and its index.** LaTeX's do not, and the package `tocbibind` adds them. In an `article` they are not listed in either.
8. **A letter goes into its envelope**, and its second page says whose it is.

## Questions

Settled so:

1. **11 and 12pt are options of `document`**, `\usepackage[11pt]{document}`, that `book` and `letter` take too: a piece of its own after 0.0.5, since packages take no options yet. LaTeX has `\documentclass[11pt]{article}`; in texish `\fontsize{11}`
   changes the text and nothing else, so the headings and lists are those of 10pt. The tables above have the values. Until then, the values of 10pt.
2. **The other design sizes of Latin Modern come with this work**, sizes 5 to 9, 12 and 17, chosen by the size of the type, as [the page on typefaces](document-typefaces.md#6-optical-sizes) has it. Without them the title is 9% wider than
   LaTeX's and a bold heading 2%. They change line breaks in footnotes and `\small`.
3. **`\maketitle` without `\date` prints the day**, and `\date{}` prints none. `--date` and the manifest say which day it is, for a document that is to come out the same tomorrow. `slides` goes on leaving the date out where there is none.
4. **`\begin{figure}[htbp]` is taken**: `p` is a page of floats, `!` is taken, and the default is `tbp`.
5. **`letter` keeps its places**, by the window of the envelope, and the head of its second page. Its type and spaces become LaTeX's.
6. **The engine has these values, and not `document` alone**: the text block, floats, formulas and footnotes are its parameters, and there is one place for each. It starts with an indent of 20, which is plain TeX's, and keeps it.
7. **The limits on floats** come, under LaTeX's names `topnumber`, `bottomnumber`, `totalnumber`, `topfraction` and `floatpagefraction`, and `brokenpenalty` is 100.

**Earlier decisions that this turns round** (rows of `decisions.md`): quotations at nine tenths of the size, with margins of 20 and 40 and a flush first paragraph (12-24); the contents of a book in steps of 18 (12-24); the distances of `quote` and `verse`
that follow from the first.

## Found on the way

These are no defaults. They were seen while measuring, and are not mended here.

- A page of 550 had 45 lines, and in LaTeX 46: there the depth of the last line may hang below the text block, by `\maxdepth`. The last line and the footnotes stood 2 to 2.8pt higher than LaTeX's. Mended: see [the page](#the-page).
- A page with footnotes was ended before the space above them had shrunk, which LaTeX does first, so some had a line less. Mended.
- On a ragged page texish's footnotes are at the foot of the page, and LaTeX's straight below the text.
- A raised mark stands 4.8 above the line, by what the font's own table says, and LaTeX's 3.6; in a note 3.8 and 2.8.
- The line after `multicols` was too near: 10.11pt below the last line of the columns in place of 12. It was set `lineskip` below the whole row, whose depth is that of all its lines but the first. It is a baseline's distance from the last line now, so with
  `multicolsep` it is 24, as in LaTeX.
- A line of centered text was half a space off the center where the source went on on a new line after its `\\`: that end of line was a space at the end of the line before. Mended.

## The other packages

Whether a change of the defaults reaches the package, and what would then look wrong.

| Package | Reached by | What to see to |
|---|---|---|
| `book` | everything | its own values above; `cover` and half title go by the paper and do not move |
| `letter` | lists, display spaces, sentence space | it sets `itemsep`, `listabove` and `listbelow` to 0: without `parsep` 0, or .4em as above, its lists open by 4pt |
| `resume` | indents of lists beyond the first, sentence space, `parsep` | it sets its page, its headings and `itemsep` 0 itself. Without `parsep` 0 every list grows by 4pt an item and a page of one sheet goes to two. `listindent` 12 becomes `leftmargini` |
| `slides` | display spaces, captions, footnotes, contents, `parsep`, the date | it sets its page, type and lists itself. `parsep` has to be 0, and its title must not print the day where none is given; its contents have a layout of their own and keep it; `listindent` and the four `sublist…` settings change names |
| `usfm` | the text block, footnotes, sizes of `\small` and its like | a Bible in two columns has them 167pt wide in place of 229, unless the book sets its page. Its footnotes get the raised mark and the leading of 9.5, and take a fifth more room. Its headings and poetry are its own |
| `exercises` | headings around it, theorems of `math` | `solutiongroupabove` is 14, that of a section now; it should follow `\sectionabove` |
| `box` | the text block, `parsep` in a list in a box | nothing wrong: it goes by `\hsize`, and its own spaces stay. Listings in it get the new space above and below, and at the edge of a box there must be none, as with other blocks |
| `math` | display spaces, the paragraph after a theorem | formulas in a theorem that end it: the sign of the proof beside a display stands on the space below, which is now the short one at times |
| `bibliography` | `listindent`, sentence space | the indent of numbered entries is the greater of `listindent` and the label, as in `thebibliography`, and follows that. The space between entries is its own, 2 plus 1, against LaTeX's 8 in `thebibliography`; `biblatex` has 0. It stays |
| `glossary` | the heading, the text block | nothing wrong: its spaces are its own. `glossarygroupabove` is that of the index and follows it |

Of the other fourteen, `plot`, `map`, `music`, `timing`, `venn` and `railroad` draw as wide as the text and come out 26% narrower: labels may then be too close. `calendar`, `chess`, `chords`, `circuit`, `diagram`, `barcode`, `chemistry` and `units` have sizes of their
own; a picture wider than 345pt that fitted before stands out now and is warned of.

## The work

In this order, each piece with its tests and its pages compared before and after. A piece is done when the measured distances of its table are met to 0.05pt; the numbers in the settings are the means.

| | Piece | Tests whose expected values move |
|---|---|---|
| 1 | **The page and the lines.** The text block as a function of paper, size and sides, asked for again where the paper is chosen and no margin is set; `headsep`, `footskip`; the spaces by the space factor; the first paragraph; `parskip` | `tests/engine/{document_pages,default_parameters,paragraph_start}`, `tests/typeset/{geometry,documents,margins,spaces,landscape,boxes}`, `tests/layout/{glue_setting,french_spacing,surroundings,breaking}`, `tests/cli/{arguments,program,defaults}`, `tests/render/{paragraph,text_paths}`, `tests/packages/pages/{geometry,initials}`, `tests/packages/documents/{sides,pages_from_the_right,margin_notes}` |
| 2 | **Sizes, headings, title, abstract.** The styles name the size declarations; the spaces are macros in ex and em | `tests/packages/documents/{base,headings,kept_headings,head_of_page,elements,styling,drawn_titles,title_acts}`, `tests/packages/text/titles`, `tests/packages/pages/headings`, `tests/packages/typefaces/{pieces,settings}` |
| 3 | **Lists, quotations, verse, centering, listings, columns.** `parsep`, the four margins, the indent of 0 in `\centering` and its like, the font of `code` | `tests/packages/documents/{lists,quotations,verse,blocks,base,elements}`, `tests/packages/followups/lists`, `tests/packages/listings/*`, `tests/typeset/{block_spaces,columns,unset_lists,listing_pages}`, `tests/pages/listings` |
| 4 | **Footnotes, notes in the margin, floats.** The mark of a note, `p` and `!`, the limits, floats in the middle of a page of their own | `tests/typeset/{footnotes,boxed_notes}`, `tests/pages/{footnotes,floats,composing}`, `tests/packages/text/floats`, `tests/packages/documents/{margin_notes,captions}` |
| 5 | **Formulas.** The new spaces and the two short ones | `tests/typeset/{display_lines,equations,block_spaces,lines_beside_figures}`, `tests/packages/followups/formulas`, `tests/packages/documents/stored_formulas`, those of `math` |
| 6 | **Contents, index, list of works.** Numbers in boxes of a width, no dots at the first level, `secnumdepth` and `tocdepth` | `tests/packages/documents/{contents_lines,elements,index,citations,listed_names}` |
| 7 | **`book`**, then **`letter`** and the other packages: `parsep` 0 in `resume` and `slides`, new names of the settings, the date in `slides`, headings of `exercises` | `book/tests/book/{divisions,sides,opening_pages}`, `letter/tests/letter/letters`, those of `resume`, `slides`, `usfm`, `exercises` |
| 8 | **The documentation**: the defaults in `docs/reference/{pages,start,color,formulas,paragraphs}.md`, on the pages of `document` and `base` and in `for-ai-models.md`, which says that `[htbp]` is refused; `decisions.md`; pictures of examples | the examples of the documentation |
| 9 | The design sizes of Latin Modern, and marks in the margin turned on | new ones, and those of [marks in the margin](protrusion.md) |

Many of the tests of the engine rest on 468 by 648 without saying so. Those that ask how something is arranged, and not how large the page is, should set the page themselves, in the fixture, and keep their numbers. That is one line in place of new
values, and nothing of what they hold to is lost.

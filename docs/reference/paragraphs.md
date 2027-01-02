# Paragraphs

How lines are broken, where text begins and ends beside its margins, and what stands between paragraphs. Every setting
here is a variable, `\set parindent {0pt}`, and holds to the end of the group.

A length has a unit, `pt pc in cm mm em ex`; a number alone is points. Where a setting is said to stretch it may be written
`6pt plus 2pt minus 1pt`: 6 points, up to 2 more or 1 less as the page needs it.

## Ending a paragraph and a line

| Command | What it does |
|---|---|
| a blank line, or `\par` | ends the paragraph. In [a box of one line](boxes.md#making-a-box) there is none to end, and it is warned of |
| `\\` | ends the line, and the paragraph goes on; `\\[4pt]` leaves so much more space below it. In a table it ends the row |
| `\newline` | ends the line, in a table too. In a box of one line, as `\hbox`, it is a space, with a warning, and so is `\\` |
| `\noindent` | begins a paragraph without an indent |
| `\indent` | begins one with an indent, also where there would be none |
| `\leavevmode` | begins one as it falls, for a macro that starts with a box |
| `\ifparagraph{yes}{no}` | the first while a paragraph is being set, the second between paragraphs |
| `\ifoneline{yes}{no}` | the first where all is on one line, in an `\hbox` or a cell of a table |
| `\endparenv` | ends a block, as a list, that belongs to the paragraph around it: text straight after it is not indented |
| `\beginitems{name}{item}` `\beginitem` `\enditems` | for an environment that is a list: they stand where it begins, where an item does, after the `\par` before it, and at its end. Text before the first item is warned of |

## The shape of a paragraph

| Setting | What it is | Default |
|---|---|---|
| `parindent` | the indent of its first line | 20pt; 15pt with the package `document` |
| `parskip` | the space above it; may stretch | 0pt plus 1pt |
| `leftskip` `rightskip` | margins inside those of the page, where a line begins and where it ends; may stretch | 0pt |
| `leftfill` `rightfill` | what fills the lines up at the left and the right of the page, `0pt plus 1fil` for text that is not even there. The packages' `\centering`, `\raggedright` and the like set these | 0pt |
| `parfillskip` | the space at the end of its last line | 0pt plus 1fil |
| `hangindent` | an indent of its other lines; it ends with the paragraph | 0pt |
| `hangafter` | after how many lines that begins; for a negative number, for how many it holds | 1 |
| `runoverindent` | how much further in a line begins that the text ran on to, for poetry | 0pt |
| `linestartspace` | 1 where space after `\\` sets the new line in, as in centered and ragged text and in `verse` | 0 |
| `hsize` | the width of the lines, also `\hsize` in a length. `\textwidth` and `\columnwidth` are the same length wherever one is read, as in `0.5\textwidth`. `\linewidth` is what `leftskip` and `rightskip` leave of it, so that in a list or a quotation `\includegraphics[width=\linewidth]{…}` is as wide as the lines there | that of the page's text |

```texish
\set parindent {0pt}
\set parskip {6pt plus 2pt}

The first paragraph stands at the margin.

{\set leftskip {30pt}\set rightskip {30pt}
This one is set in on both sides, to the end of the group, which has to hold the end of the paragraph.\par}

\set hangindent {20pt}
In this one all lines but the first are 20 points in, which is what a list of works or a glossary wants, and it needs to
be long enough to be seen.
```

**`parindent` and `parskip` are taken where a paragraph begins**, at its first word. A change after that is for the next one.

**The others are what holds where the paragraph ends**, so a group that changes these has a `\par` before its closing brace.

The first paragraph of a document has an indent as every other has. The first below a heading has none, and `\noindent` begins any without one. The package `document` sets
`parindent` to 15pt.

In figures, tables and notes in the margin, and in a `minipage` or a `\parbox`, a paragraph has no indent unless `parindent` is set in there.

What the lengths of the lines are, in a document of the package `document` with 345pt of text:

| Where | `\textwidth` `\columnwidth` `\hsize` | `\linewidth` |
|---|---|---|
| on the page, in a figure | 345pt | 345pt |
| in a list, and in a list in that | 345pt | 320pt, 298pt |
| in `quote` | 345pt | 295pt |
| in a `minipage` or a `\parbox` of 200pt | 200pt | 200pt |
| in `multicols` of two columns | 167.5pt | 167.5pt |

`\set textwidth {3in}` and `\setlength{\textwidth}{3in}` set the text that wide and leave the left margin as it is. `\geometry{textwidth=3in}` shares the rest of the paper out between the margins.

`\hanglabel{6pt}{12.}` hangs a label in the margin, that far before the first word of the paragraph.

## The distance between lines

| Setting | What it is | Default |
|---|---|---|
| `baselineskip` | from one line to the next; may stretch. A change of the size sets it to 1.2 times that, so set it after the font | 12pt |
| `lineskip` | the least space between two lines whose letters would come closer than `lineskiplimit` | 1pt |
| `lineskiplimit` | how close they may come | 0pt |

`\nointerlineskip` leaves the space above the next box out, and `\offinterlineskip` all of it to the end of the group.

## The space between words

| Setting | What it is | Default |
|---|---|---|
| `spaceskip` | the space between two words; may stretch. 0pt is that of the font | 0pt |
| `xspaceskip` | the space after a sentence and after a colon; 0pt is that between words and what the font adds to it | 0pt |
| `frenchspacing` | 1 where the space after every mark is as any other | 0 |
| `emdashtie` | 1 where no line ends at the space before a dash | 1 |

A space that is set holds to the end of the group, whatever the font is changed to; `\set spaceskip {0pt}` brings back the font's own, which
goes with its size. With `spaceskip` alone the space after a sentence is that one too, with what the font adds, a third
of its own space and in a monospaced font nothing, and stretches [as it does](text.md#words-spaces-and-paragraphs) after each mark. A tie `~` and `\ ` are as wide as
`spaceskip`.

```texish
{\set spaceskip {6pt plus 2pt minus 1pt}The words of these lines stand further apart, and \textbf{bold ones too}.\par}
```

## Breaking lines

texish chooses the breaks of a paragraph all at once, for the most even spaces. Where to help it:

| Command | What it does |
|---|---|
| `~` | a space at which no line ends |
| `\mbox{…}` | words between which no line ends |
| `\-` | a place inside a word where it may be parted, with a hyphen |
| `\discretionary{a}{b}{c}` | the same, with `a` before the break, `b` after it, and `c` where there is none |
| `\allowbreak` | a place where a line may end, and nothing is printed |
| `\nobreak` | no break here; between paragraphs, no end of a page |
| `\penalty{200}` | how bad a break is here, from -10000, which makes one, to 10000, which forbids it |
| `\hyphenation{boat-swain}` | where a word is parted, in the whole document |

| Setting | What it is | Default |
|---|---|---|
| `tolerance` | how uneven the spaces of a line may be, up to 10000 | 200 |
| `pretolerance` | the same for the first attempt, without parting words | 100 |
| `emergencystretch` | room that each line is lent where nothing else is found: `2em` cures most long lines | 0pt; 3em with the package `base` or `document` |
| `raggedfallback` | 1: a paragraph that cannot be made even is set uneven at the right, and not with wide gaps | 0 |
| `raggedstretch` | how far a line that need not be even falls short before it is a bad one; 0 makes such lines as even as can be | 0pt |
| `hyphenpenalty` | what it costs to part a word; 10000 forbids it | 50 |
| `exhyphenpenalty` | what it costs to end a line after a hyphen that is written | 50 |
| `uchyph` | 0: no word that begins with a capital is parted | 1 |
| `doublehyphendemerits` `finalhyphendemerits` | against two lines with a hyphen in turn, and against one just before the last line | 10000, 5000 |
| `adjdemerits` | against a loose line next to a tight one | 10000 |
| `linepenalty` | against every line, so that a paragraph is short | 10 |
| `hbadness` | how loose a line may be before there is a warning | 1000 |

```texish
\hsize=210pt \parindent=0pt \set emergencystretch {2em}
The measurements that the electroencephalograph had made were transmitted all through the night, uninterruptedly.
```

These settings may also be written the short way, `\hsize=150pt`, for one plain length or number.

## Marks in the margin

A comma, a full stop, a hyphen or a quotation mark at the end of a line, or at its beginning, stands in the margin, so that the letters alone make the
edge of the text and the column looks even. This is also called optical margin alignment, hanging punctuation, or protrusion.
Texish does it by itself, and `\microtypesetup{protrusion=false}` turns it off.

```texish
\hsize=180pt \parindent=0pt \set emergencystretch {2em}
“The bell rang at four,” said Ash, “and at five, and nobody came to the gate.” Birch wrote it down, hour by hour.
```

| Option | What it is | Default |
|---|---|---|
| `protrusion` | `true` or `false` | `true` |
| `factor` | how much of what a mark or a letter would go out by, in thousandths: `factor=500` is half, a calmer page with the edge half way. At most 1000 | 1000 |

It holds for the document, or to the end of the group. A paragraph has what holds where it ends: `{\microtypesetup{protrusion=false} … \par}`.
A [project](projects.md#defaults) can say in its manifest whether marks hang, for all its documents.

- **Light marks stand wholly outside**, `. , : ; -` and quotation marks, all that are together. `!`, `?`, dashes and an ellipsis are as large as letters and stay
  in. Letters with much white at their side, as A, T and V, go out by a hair. The amounts are reckoned from the letters of each font; a document
  gives a character another with [the option `Protrusion`](fonts.md#files-and-features) of the font.
- Marks go out in text, headings, notes, lists and columns, ragged and centered text too. **Nothing hangs where there is less room beside the text than the type is
  large**: in a frame, in a cell of a table or beside an initial, as they are by themselves. Between two columns, and between the text and a figure or a note
  beside it, the gap has to be one and a half times as large as the type, since marks come into it from both sides. That of `multicols` is `columnsep`, 10pt, at which nothing hangs in type of 10pt;
  with `[gap=15pt]` or `\set columnsep {15pt}` marks hang.
- Nothing hangs in a `\parbox` or a `minipage` that may have something beside it: one that is narrower than the text, or that has something before it in its line. Nor does anything hang in a box of one line, in a line with `\hfill`, in a monospaced font, or in Chinese and Japanese.
- Lines break elsewhere, since a line that ends in a mark has more room.
- The names are those of LaTeX's package microtype. There is nothing to load, and its other options are errors that say why.

**For packages:** `protrusionroom` is how much room there is beside the text. A package that sets text in paragraphs with something close beside it, a frame or a
ground, says so in the group of the text, `\set protrusionroom {\boxpad}`, or a mark may stand on the frame. The commands of texish itself, as `\fbox`, `\parbox`, tables and `multicols`, do it by themselves.
Without it that is the margin of the page.

## Space between paragraphs

| Command | What it does |
|---|---|
| `\vspace{12pt plus 4pt}` | space down the page; it ends the paragraph, also in the midst of one, where LaTeX's puts the space under the line. A calculation may stand there, `\vspace{2 * gap}` |
| `\vfil` `\vfill` `\vss` | space that fills what is left; `\vfill` goes before `\vfil`, and `\vss` may also shrink |
| `\addvspace{12pt}` | space between two blocks, of which the larger holds where two meet. `more=4pt` adds to it. With `belowline` it ends no paragraph, and is below the line it is written in. With `parskip=4pt` it opens a block with paragraphs of its own, which stand so far apart to the end of the group |
| `\headingskip` | the space below a heading, for the packages: an `\addvspace` straight after it, as of the next heading, adds nothing |
| `\addheadingskip` | an `\addvspace` that counts there too |
| `\hrule` | a line across the page, 0.4pt thick; `\hrule[width=60pt, height=2pt]` is one of another size, and it takes `depth` too |

Space that is written at the top of a page stays, as after `\newpage`; where a page ends by itself at a space, that space falls away. So
`\vspace*{60pt}` is the same as `\vspace{60pt}`.

`\smallskip`, `\medskip`, `\bigskip`, `\centerline` and the environments that center are in [the package `base`](packages/document.md#type-sizes-and-spaces).

## Space in a line

| Command | What it does |
|---|---|
| `\hspace{12pt plus 1fil}` | space, which may stretch. It falls away [where a line begins](#space-where-a-line-begins); that of `\hspace*{12pt}` does not. What comes after the braces is text: `a\hspace{6pt} b` has the space of the source as well |
| `\unskip` | takes away the space that stands last, between words or by one of these commands. Where something else stands last, as a `\kern` or a `\quad`, it does nothing. Between paragraphs it takes away that of a `\vspace` before it, while that is on the page that is being filled |
| `\hfil` `\hfill` `\hss` | space that fills the line; `\hfill` goes before `\hfil`, and `\hss` may also shrink |
| `\kern{-1pt}` | a fixed distance. A line ends at it only where a space comes straight after it, and then the distance is gone; after `~` no line ends there |
| `\dotfill` `\hrulefill` | fill the line with dots, which stand under those of the lines above, or with a rule |
| `\leaders\hbox[to=10pt]{\hss.\hss}\hfill` | fill it with copies of a box, or with a rule; `\cleaders` puts them in the middle of the space, and `\xleaders` spreads them |
| `\rule{60pt}{1pt}` | a box of ink, 60pt wide and 1pt high; `\rule[-2pt]{60pt}{1pt}` stands 2pt lower |
| `\vrule` | an upright line, 0.4pt thick and as high as the line of text or the box that it stands in; `\vrule[width=2pt]` is thicker, and it takes `height` and `depth` too |

```texish
\hbox[to=\hsize]{Four beats\dotfill 12}

Name: \hrulefill\ Date: \hbox[to=80pt]{\hrulefill}
```

### Space where a line begins

Where a line ends by itself at a space, that space falls away. So does all that is written first after `\\` or `\newline`:
`\hspace`, `\hfill`, `\quad`, `\,`, `\kern`, `~` and `\ `. `\hspace*` stays, and so do a rule or dots that fill the line, and
space after something that is set, if only an empty `\mbox{}`. At the beginning of a paragraph space stays as well, after `\noindent`
too.

In centered and ragged text and in `verse` a line after `\\` begins as a paragraph does, as in LaTeX, and space there sets it in;
after `\newline` it falls away there too. It is so wherever `linestartspace` is 1, but not in what has a place of its own in such a
text: a `\parbox`, a `minipage`, a column of paragraphs, a float or a footnote.

```texish
\noindent Four beats\\\hspace*{20pt}and a rest
```

### Leaders

After `\leaders` comes a box, `\hbox`, `\vbox` or a command that makes one, or a rule, `\hrule[height=2pt]` or `\vrule`, and then any
glue: `\hfill`, `\hspace{0pt plus 1fil}`, or the bare `0pt plus 1fil`. A rule is as long as the space, and as thick as its `height` and
`depth`. In a vertical box and between paragraphs the leaders go down, where the glue is bare or is that of `\vfill`,
`\vfil` or `\vspace`; an `\hrule` is then as wide as the box, and a `\vrule` as wide as its `width`. They begin no paragraph. A command of
a line, `\hfill` or `\hspace`, begins one, and one of the page, `\vfill` or `\vspace`, ends one, as they do without leaders.

```texish
\hbox[to=200pt]{Bread \leaders\hrule[height=0.4pt]\hfill\ 3.50}

\vbox[to=60pt]{\hbox{top}\leaders\vbox[to=8pt]{\vss\hbox{.}\vss}\vfill\hbox{foot}}
```

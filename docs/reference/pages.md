# Pages

The paper and its margins, where pages end, what stands at their head and foot, footnotes, columns, figures that float,
and sheets for a printer.

## Paper and margins

`\geometry{…}` says it all at once, and at the beginning of the document it holds for all of it:

```texish
\geometry{a5paper, margin=18mm, bottom=22mm}
A small page.
```

| Option | What it is |
|---|---|
| `a5paper` `paper=a5paper` | the paper: `letterpaper`, `legalpaper`, `executivepaper`, `a3paper`, `a4paper`, `a5paper`, `a6paper`. After `paper=` the names stand without `paper` too, and there are also `us-trade`, `digest`, `royal` and `crown-quarto` |
| `paper=6x9` | its size in inches, or with a unit, `148x210mm` |
| `paperwidth` `paperheight` | the same as two lengths |
| `landscape` `portrait` | which way the paper lies |
| `margin` | all four margins; `hmargin` is those at the sides, `vmargin` those at the head and the foot |
| `left` `right` `top` `bottom` | one margin |
| `inner` `outer` | the margins at the spine and at the edge, which make it a document printed on both sides |
| `textwidth` `textheight` | the size of the text, also `width` and `height`; the margins follow from it |
| `centering` | the text in the middle of the paper; `hcentering` and `vcentering` are for one direction |
| `twoside` | printed on both sides: left and right pages differ. It is a switch as `landscape` is, and `twoside=false` turns it off |
| `binding=right` | bound at the right, for a script that is read from there; `\rtl` before anything else does it too. The PDF says so, and a viewer that shows two pages side by side has the first at the right |
| `headsep` `footskip` | from the line at the head to the text, and from the text to the line at the foot |
| `bleed` `innerbleed` `marks` `turnpages` | see [for a printer](#for-a-printer) |

A comma parts the options, and they stand in braces, since the command takes nothing else. A
[project](projects.md#defaults) can say another paper and margin in its manifest, for all its documents.

**Without any of this** the paper is letter, and the text stands on it as in LaTeX's class `article`: 345pt wide, for lines that are easy to read, and 550pt high, which is 46 lines of 12pt. The left and
the right margin are 133.5pt, the upper one 124.5pt. On another paper the text finds its place by the same rule:

- It is as wide as the paper less an inch at each side, and at most 345pt. It stands in the middle, or with `twoside` nearer to the spine: two fifths of what is left are inside, three fifths outside.
- It has as many whole lines as go into the height of the paper less 3.5 inches, and one more. The head, the text and the foot stand together in the middle.

| Paper | Text | Left margin | Upper margin |
|---|---|---|---|
| `letterpaper` | 345 × 550 | 133.5 | 124.5 |
| `a4paper` | 345 × 598 | 125.1 | 125.4 |
| `a5paper` | 275.5 × 346 | 72 | 128.1 |

A margin that you say is as you say it, and the others stay where they are: `\geometry{left=1in}` moves the left edge alone, so that the lines are longer. `\geometry{margin=1in}` says all four, and the text
is 468 by 648 on letter paper.

After the first word the paper, a bleed and marks can no longer change, which is an error, and the margins can. They hold from
there to the end of the document, also where `\geometry` stands in a group. The place for it is the start of a page:

```texish
\geometry{a6paper, margin=15mm}
A page with narrow margins.
\newpage
\geometry{left=30mm, bottom=40mm}
This page and those after it have wider ones.
```

In the middle of a page it is for that whole page, which has one place on the paper: what is on it already moves to the new left and
top margins with its lines as long as they were, the paragraph that `\geometry` stands in and those after it have the new width, and
the page ends at the new bottom margin.

The same as settings, which a macro may read:

| Setting | What it is | Default |
|---|---|---|
| `paperwidth` `paperheight` | the paper | 612pt, 792pt |
| `hoffset` `voffset` | the left and the upper margin | 133.5pt, 124.5pt |
| `hsize` `vsize` | the width and the height of the text; in a length also `\textwidth` and `\textheight` | 345pt, 550pt |
| `headsep` | from the line at the head to the text | 25pt |
| `footskip` | from the end of the text to the line at the foot | 30pt |
| `twoside` | 1: printed on both sides | 0 |
| `topskip` | from the top of the text to its first line | 10pt |
| `maxdepth` | how far the letters of the last line, or of the last footnote, may reach below the text; what is deeper takes room of the page | 5pt |

## Ending a page

| Command | What it does |
|---|---|
| `\newpage` | ends the page |
| `\clearpage` | ends it, and sets the figures that still wait |
| `\raggedbottom` `\flushbottom[twoside]` | from here on pages end where their text does, or each is stretched to its full height, but for one that `\newpage`, `\clearpage` or the end of the document ends early. A document starts with the second; the package `document` chooses the first. With `[twoside]` the second is for a document printed on both sides, `\geometry{twoside}`, and one on one side has the first: so does `book` |
| `\nextpage` | puts what comes next on another page, with a heading that stands just before it |
| `\needspace{60pt}` | ends the page if less than that is left on it |
| `\makeroom{60pt}` | the same, taking a heading along and going ahead of figures that wait |
| `\keeptogether{…}` | no page ends inside, unless it is longer than a page |
| `\nobreak` `\allowbreak` `\penalty{…}` | between two paragraphs, how bad it is that the page ends there |
| `\addpenalty{…}` | the same, before the space that stands there already. Where it ends the page, the space is gone with the end |
| `\enlargethispage{2}` | this page is two lines higher; also a length, or less than 0 |
| `\pageroom` | how high a box may be and still go on this page; in `\keeptogether`, on a page with what it stands right below |
| `\mayendpage` | whether a page may end here |

| Setting | What it is | Default |
|---|---|---|
| `clubpenalty` `widowpenalty` | against the first line of a paragraph alone at the foot, and its last alone at the head | 10000 |
| `brokenpenalty` | against a page that ends in a hyphen or a dash | 100 |
| `interlinepenalty` | against ending a page between any two lines | 0 |
| `interfootnotelinepenalty` | the same between two lines of a footnote, which is divided there | 100 |
| `predisplaypenalty` `postdisplaypenalty` | against ending it just before a displayed formula, and just after | 10000, 0 |

A page ends where this costs least: how badly it is filled, and the penalty of the place. With `\flushbottom` a page is filled badly where its
spaces would have to stretch far. With `\raggedbottom` it is how much is left empty at its foot, 100 for 60pt and an eighth of that for
half as much. So a `\penalty{-50}` ends a page that is nearly full, and does nothing near the top of one. With `\flushbottom`, on a page whose spaces cannot
stretch, a penalty below 0 does nothing: every such page that is not full is as bad as can be, and the fullest is taken. One of -10000 ends any page.

Lines that are kept together, by `\nobreak` or an `interlinepenalty` of 10000, and are more than a page or a column holds go on over the next all the same: it ends at
the place among them where it is filled best, with a warning. Nothing is lost at its foot. Only what is one box, a picture, a `\vbox` or a table that is no `longtable`, and is higher
than a page runs over the foot, with a warning of its own.

## Head and foot

`\headline` and `\footline` are macros of yours, set at the top and the bottom of every page. `\thepage` is its number.
They are run anew for each page. Both are there from the start, so you replace them, `\renewcommand{\headline}{…}`; to `\set` one is an error.

```texish
\renewcommand{\headline}{\hbox[to=\hsize]{The Harbor Bell\hfil\thepage}}
\renewcommand{\footline}{}
The first page.
\newpage
The second.
```

They are set as the document is, and not as the text is where the page ends. The typeface, the size and the language are those that the
document has outside every group, and so are the spaces and margins of the lines. The color is that of the document, black or what
`\global\color` says: a `\color{red}` without `\global` is for the text only. What else a head or a foot is to have, its macro says.

The number of the page is the counter `page`: `\setcounter{page}{7}` numbers this page 7, and `\value{page}` is what it is. A
[counter](references.md#counters) that is within it begins again on each page. A document that prints its
numbers in another way defines `\renewcommand{\thepage}{\roman{page}}`; [`document`](packages/document.md) and
[`book`](https://github.com/texish/book/blob/v1.1.0/README.md) have a page number and a running head ready made.

**Marks** tell a head what is on its page. `\mark{…}` leaves a text, and the head reads `\firstmark`, the first on the page,
`\botmark`, the last, `\topmark`, the last of the page before, or `\headmark`, the one that holds at the top: that of the first line or of a heading there, and else the last of the page before. A mark between two paragraphs is of the second. `\submark{…}` is a second
stream, read as `\firstsubmark` and so on, and `\newmark{verse}` makes another: `\mark[verse]{…}`, `\firstversemark`.

```texish
\renewcommand{\headline}{\hbox[to=\hsize]{\hfil\firstmark}}
\mark{Four beats}The bell rings four times.
\newpage
Still four.
```

## Footnotes and notes in the margin

| Command | What it does |
|---|---|
| `\footnote{…}` | a number here, and the note at the foot of the page. `\footnote[*]{…}` with a mark of your own, which is not counted |
| `\marginalnote{offset}{width}{…}` | a note beside the text, `offset` from its left edge. Its first line is level with the line that it is written in, or before a paragraph with the first line of that, whatever the size of either, and its first paragraph has no indent. Of its options `rise` moves it up, and `above` is the least space between two |
| `\notefont` | in a heading: its footnotes are in the font of the text as it is here |
| `\notemark{…}` | a mark of your own, raised as that of a footnote, without a note: the space after it is that of the word before it |
| `\closeup{…}` | what belongs to the word before it, as a mark does: no space before it, and a stop that follows is set first. `\closeup[stops=.,]{…}` says which characters those are |

| Setting | What it is | Default |
|---|---|---|
| `footnotesep` | the space between the text and the rule over the notes; may stretch | 6pt plus 4pt minus 2pt |
| `footnotescale` | their size, as a part of that of the text | 0.8 |
| `footnoteleading` | the distance of their lines, as a multiple of that size | 1.1875 |
| `footnoteperpage` | 1: each page begins at 1 | 0 |

In a text of 10 points on 12 a note is in 8 points on 9.5. A thin rule stands over the notes, 0.4 of the width of the text. The number is raised, in the text and at the note, where it ends just
before the first word. The further lines of a note begin at the margin, and its second paragraph has an indent.

`footnotesep` is not the length that LaTeX calls so, which is the height of a strut in each note. LaTeX's name for this space is `\skip\footins`.

The notes stand at the foot of the text block, also on a page that has little text.

A note that does not fit is divided. What there is room for stands on the page of its number, and the rest at the foot of the next page, above the
notes of that, and so on over as many pages as it takes. No single line of a paragraph is parted from the others, as in the text. Where the page would
be only a little short without the line that has the number, the line goes to the next page with its whole note instead: `interfootnotelinepenalty`
says how much is to be left empty for that, and with 10000 no note is divided that a page has room for, be it of several paragraphs or with a
`\newpage` in it. One that is higher than a page is divided all the same, between paragraphs where they have room and else between any two
lines, and a warning says so. `\clearpage` and the end of the document set the rest of a note
on pages of its own.

The number of the last note is the counter `footnote`, and `\setcounter{footnote}{0}` begins again.

[`document`](packages/document.md) has `\marginpar`, which finds the margin by itself, and [endnotes](packages/document.md#endnotes), which stand together at the end.

## Columns

```texish
\begin{multicols}[gap=18pt]{2}
Ash rings. Birch answers. Cedar waits until the line is clear, and then all of them ring at once,
four beats and four, until the boat has gone. In fog they ring every minute, and whoever has the log writes down the
hour, the wind, and the name of the boat.
\end{multicols}
```

`\begin{multicols}{n}` sets its content in `n` columns, a whole number from 1, `columnsep` apart, 10pt, where `gap=` is not given, with `multicolsep` above and below, 12pt plus 4pt minus 3pt, and ends them at one height; in
`multicols*` each is filled before the next begins. Where a page has room for only one line of each they begin on the next, and a
column has no row of a `longtable` alone, be it the first, the last or one between them, where it can end elsewhere. The first lines of the
columns are level, `topskip` below the top, and what is higher than that at the head of a column, a picture or a table, begins at the top, as on a page. `\columnbreak` ends a column. `\carryover[level=1]{…}` says what a column repeats
at its head when a list goes on in it, as an index does.

## Figures that float

| Command | What it does |
|---|---|
| `\topinsert{…}` | content for the top of a page, this one if there is room |
| `\midinsert{…}` | here if there is room, and else at the top of the next page |
| `\botinsert{…}` | for the foot of a page |
| `\topinsert[hbt]{…}` | the places in the order they are wanted: `h` here, `t` top, `b` foot, `p` a page without text; `!` with them goes past the limits below, and `[!]` alone is `[!tbp]`. `[H]` alone is where it is written, whatever room there is: see [the figures of `document`](packages/document.md#figures-and-tables) |
| `\beginfloat[ht, kind=figure]` … `\endfloat` | the same, for an environment; those of one kind keep their order |
| `\suppressfloats` | none at the head or the foot of this page after this; `\suppressfloats[t]` none at its head |

| Setting | What it is | Default |
|---|---|---|
| `floatsep` | the space between two of them; may stretch | 12pt plus 2pt minus 2pt |
| `textfloatsep` | between them and the text | 20pt plus 2pt minus 4pt |
| `intextsep` | around one in the text | 12pt plus 2pt minus 2pt |
| `textfraction` | the least part of a page that is left to the text | 0.2 |
| `topfraction` | the largest part of a page that floats take at its head | 0.7 |
| `bottomfraction` | the largest part that they take at its foot | 0.3 |
| `floatpagefraction` | the least part of a page that floats fill where they have a page of their own | 0.5 |
| `topnumber`, `bottomnumber`, `totalnumber` | how many a page has at its head, at its foot and in all; these are counters too | 2, 1, 3 |

- **What finds no place waits** for the next page, and those after it of its kind wait with it. `\clearpage` sets all that wait.
- **A page without text** has as many of those that allow `p` as go on it, once they fill `floatpagefraction` of it, and they stand in the middle of the page.
- **One that is too high** for the part of a page that its places have goes there all the same if a fifth of the page is left for text. Else it has a page of its own, though it does not allow `p`.
  LaTeX keeps it, and all after it, to the end of the document.
- Change a limit with `\set topnumber {3}`. A `\renewcommand{\topfraction}{…}`, as in LaTeX, is an error that names the `\set`.

A figure with a number and a caption is an environment of [`document`](packages/document.md), as is a table.

## Text that flows around a figure

| Command | What it does |
|---|---|
| `\wrapbox{right}{120pt}{…}` | content in a box so wide at a margin, `left` or `right`, and the text that follows flows around it |
| `\wrapshape{circle}{right}{120pt}{…}` | the text follows an outline: `rectangle`, `circle` (or `ellipse`), `triangleup`, `triangledown` or `diamond` |
| `\beginwrap{circle}{right}{120pt}` … `\endwrap` | the same, for an environment |
| `\clearwrap` | goes down past the figure |
| `\clearinitial` | goes down past the rest of an initial that is higher than its paragraph, and past no figure |
| `\cutout{width}{height}{left}` | a bare gap at a margin. With `[from=line]` it goes down to `height` below the first line that comes next, and with `[from=line, below=20pt]` it begins so far down. Whatever comes next stands beside it: text, a formula, a list, a box |
| `\cutout[from=line, for=initial]{width}{height}{left}` | the place of a large letter of your own, set in the first line that comes next, as `\dropcap` of [`document`](packages/document.md) makes it. Only lines of text stand beside it; what is anything else begins under it, and a `\vbox` is as high as the letter |
| `\cutshape{circle}{width}{height}{left}` | a gap of another outline |

`wrapsep` is the distance from the text, 12pt, and `wrappenalty`, 10000, how bad it is to end a page beside a figure.

- **A figure with no room** above the foot of its page goes to the next, whatever comes after it, and so does a heading right above it.
  In columns it goes to the next column. One that is higher than a page begins a page of its own, with the text beside it, and a warning
  says by how much it is too high.
- **A second figure at the same margin** stands `intextsep` below the first, and the text goes on beside both. Where there is no room for it
  there, it goes to the next page.
- **A figure at the other margin** stands beside the first if that leaves room for text between them, and else below it. None begins
  above one that was written before it.

```texish
\wrapbox{right}{90pt}{\picture[width=90pt, height=50pt]{\fill{lightblue}\rect{0 0 90 50}}}
The text that comes after the box goes around it, line after line, and where the box ends the lines are as wide as the
page again. It takes a paragraph of some length to show this, so here are a few more words about the bell at berth 12,
which nobody hears twice in one night unless the fog is thick and the keeper has fallen asleep over the log.
```

## A page of its own

| Command | What it does |
|---|---|
| `\begin{landscape}…\end{landscape}` | content that is wider than it is high, on the next page, turned a quarter; the text goes on filling this one. See [below](#a-page-on-its-side) |
| `\shipout[label=cover]{…}` | a page made of this alone, from the corner of the paper, with no head, foot or number. `folds={…}` marks where a cover is folded |
| `\includepdf[pages={1, 3-5}]{report.pdf}` | pages of a PDF file, each on a page of its own. See [below](#pages-of-a-pdf-file) |
| `\pagecolor{ivory}` | the [color of the paper](color.md#the-color-of-the-paper), for this page and all after it; `\nopagecolor` takes it back |

### Pages of a PDF file

```texish
\usepackage{document}
\tableofcontents

The report is on page \pageref{report}.
\includepdf[pages=-, firstpagecommand={\addcontentsline{toc}{section}{The report}\label{report}}]{report.pdf}
\includepdf[pages={last, 1-2}, nup=2x2, frame, delta=12pt]{report.pdf}
```

The page that is being filled ends, as with `\clearpage`, and the pages of the file come next, each as large as the paper lets it be and in its middle.
They are pages of the document: they are counted, and the one after them has the next number.

| Option | What it does |
|---|---|
| `pages={1, 3-5, last}` | which pages, in that order: numbers, ranges, and `last`. `5-3` goes backwards, `3-` to the last, `-4` from the first, and `-` is all. Without it the first |
| `nup=2x3` | several on one: 2 beside each other, 3 rows |
| `delta=10pt` | the gap between those, or `10pt 20pt`, one across and one down |
| `frame` | a line around each, `fboxrule` thick, in the color of the text |
| `scale=0.8` | so much of the size that the page has in its file, and not as large as the paper |
| `width=4in`, `height=6in` | a size; one alone keeps the proportions. What is larger than its place is warned of |
| `fitpaper` | the paper of these pages is as large as the page of the file |
| `landscape` | the content is turned a quarter to the left, as in the [environment of that name](#a-page-on-its-side) |
| `running` | the head and the foot of the document are on these pages too, over what is there |
| `pagecommand={…}` | content to set on each of these pages, from the upper left corner of the text on |
| `firstpagecommand={…}` | the same on the first of them alone: a label, or a line for the contents |

What of a page is kept, and what is not, is told [with the images](drawing.md#a-page-of-a-pdf-file), where a page of a file is set in the text.
Two that face each other in the file do so here if the first of them has an even number here.

### A page on its side

The environment `landscape` is for a table or a drawing that is too wide for the page. Its lines are as wide as the text of a page is high:

```texish
\usepackage{document}
\geometry{turnpages}

The weights are in \autoref{weights}, on a page of its own.
\begin{landscape}
  \begin{table}[h]
  \centering
  \caption{The weights of the bells}\label{weights}
  \begin{tabular}[width=\linewidth]{l X X X}
  \toprule Bell & Cast & Weighed & Heard \\ \midrule
  Ash & at the foundry in Portland & every spring, with its clapper & in all of the harbor \\ \bottomrule
  \end{tabular}
  \end{table}
\end{landscape}
The text goes on, still on the first page.
```

It is turned to the left, on left-hand and right-hand pages alike, and the head and the foot stay where they are on every other page. Content that is too much for one page goes
on over several. In the PDF the page is upright, as a printer wants it, and the reader turns the book; `\geometry{turnpages}` has a reader on a screen show it turned.

## For a printer

| Written | What it does |
|---|---|
| `\geometry{bleed=3mm}` | the sheet is so much larger on all sides, and what is drawn beyond the edge of the page is kept |
| `\geometry{innerbleed=3mm}` | the same at the spine of a document printed on both sides, which has none otherwise |
| `\geometry{marks}` | marks where the sheet is cut |
| `\geometry{turnpages}` | the PDF shows the pages of `landscape` turned, for reading on a screen, so it is not taken together with a bleed or marks |
| `\arrange[signature=16]{two-up-booklet}` | pages placed two to a sheet, to be folded, 16 to a group; also `four-up-booklet`. `duplexshift` moves the fronts to the left, and `binding` is `left` or `right` |
| `\arrange[rows=2, cols=2]{nup}` | several pages on each sheet |
| `\arrange{simple}` | a page a sheet, which is so without it |

All of them come before the first word of the document. The settings `bleed`, `innerbleed`, `cropmarks` and `turnpages` hold
what is chosen, for a macro to read.

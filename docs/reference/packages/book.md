# book

`book` sets a book: chapters and parts, the opening pages, a running head, and the cover, also as one sheet for the printer of a
paperback.

```text
\use{book}
```

It loads [`document`](document.md), so sections, lists, figures, tables, quotations, notes, the index and all else on that page are written in
the same way. This page has what a book adds and what it changes.

- [A small book](#a-small-book)
- [What is different from `document`](#what-is-different-from-document)
- [Front matter, main matter, back matter](#front-matter-main-matter-back-matter)
- [Chapters](#chapters)
- [Appendices](#appendices)
- [Parts](#parts)
- [The opening pages](#the-opening-pages)
- [Epigraphs](#epigraphs)
- [The contents and the lists](#the-contents-and-the-lists)
- [The running head and the page number](#the-running-head-and-the-page-number)
- [The size of the page](#the-size-of-the-page)
- [Covers](#covers)
- [The cover on one sheet](#the-cover-on-one-sheet)
- [Settings and styles](#settings-and-styles)
- [Messages](#messages)
- [What it does not do](#what-it-does-not-do)

## A small book

```texish
\use{book}

\title{The Beach at Low Water}
\author{Ann Lee}
\date{2026}

\frontmatter
\maketitle
\copyrightpage{Copyright © 2026 Ann Lee

All rights reserved.}
\tableofcontents

\chapter{Preface}
This book began as a list.

\mainmatter
\chapter{The Walk}\label{walk}
\section{Morning}
We set out at first light.

\chapter{What We Found}
In \autoref{walk} we were still dry.

\backmatter
\chapter{Sources}
The harbor library.
```

This gives a title page, the copyright page on the back of it, the contents, a preface without a number, two numbered chapters and a last chapter
without a number. The front matter has the page numbers i, ii, iii; the numbers begin again at 1 with "The Walk". Every chapter opens on a right-hand
page, and an empty page is put before it where that needs one.

A book of several files has a main file with the lines above and `\include{walk.texish}` in place of each chapter.

## What is different from `document`

- Chapters stand above the sections, and parts above the chapters.
- Sections, figures, tables, listings and equations are numbered within the chapter: Section 1.2, Figure 1.1. In a chapter without a number they
  are counted without one before them, and its sections have no numbers.
- The document is printed on both sides: the margins change sides, and the page number is at the outer edge. `\geometry twoside:off` makes it
  one-sided.
- There is a running head.
- The contents, the lists of figures and tables, the bibliography, the glossary and the index each begin a chapter.
- The list of works is called "Bibliography", and web addresses have the color of the text.

## Front matter, main matter, back matter

```text
\frontmatter
\mainmatter
\backmatter
```

| Command | Page numbers | Chapters |
|---|---|---|
| `\frontmatter` | i, ii, iii, from i | without numbers |
| `\mainmatter` | 1, 2, 3, from 1 | numbered |
| `\backmatter` | go on | without numbers |

Each begins a new page. They are not needed: a book without them has numbered chapters and pages from 1.

## Chapters

```text
\chapter{title}
\chapter[short title]{title}
\chapter*{title}
\chapter* contents:on {title}
```

Begins a chapter on a new right-hand page, with "Chapter 1" and the title under it.

- The **short title** is for the contents, the running head and the outline of the PDF.
- With a **star** the chapter has no number and is not in the contents. `contents:on` puts it there. It is in the outline always.

In the front and the back matter `\chapter` has no number and is in the contents.

```texish
\chapter* contents:on {Before We Begin}
A chapter of the main matter without a number.
\chapter[Sand]{Sand, and What Lies under It}
\section{Grains}
This is Section 1.1.
```

`\set chapterside {any}` has chapters open on the next page, whichever side it is:

```texish
\set chapterside {any}
\chapter{The Walk}
Text.
\chapter{What We Found}
This is on page 2.
```

A design of your own is a `\chapterlayout`. It is given the number, which is empty where the chapter has none, and the title:

```texish
\def chapterlayout num title {
  \rightline{\inplace\chapterstyle\if {given(num)}\inplace\chapternumberstyle\num\fi}
  \vskip 4pt
  \hrule
  \vskip 10pt
  \leftpar{\inplace\chapterstyle\title}
}
\chapter{The Walk}
Text.
```

## Appendices

```text
\appendix
```

The chapters after it are Appendix A, Appendix B, and their sections A.1, A.2.

```texish
\chapter{The Walk}
See \autoref{tables}.
\appendix
\chapter{Tables of the Tide}\label{tables}
\section{May}
Text.
```

`\backmatter` may follow for the chapters without numbers.

## Parts

```text
\part{title}
\part[short title]{title}
\part*{title}
```

A part is a page with "Part I" and its title. Chapters go on being numbered through all parts. `\part*` has no number and is not in the contents.

```texish
\tableofcontents
\part{The Sea}
\chapter{Tides}
Text.
\part{The Shore}
\chapter{Sand}
This is Chapter 2.
```

## The opening pages

Write them in this order, between `\frontmatter` and the contents. Each can be left out. None has a running head or a page number, though all of
them are counted.

| Command | What it makes |
|---|---|
| `\halftitle` | a right-hand page with the title alone. `\set halftitlesubtitle {1}` adds the subtitle |
| `\maketitle` | the title page, with what `\title`, `\subtitle`, `\author` and `\date` say |
| `\copyrightpage{text}` | the back of the title page, with small text at its foot |
| `\dedication{text}` | a right-hand page with centered text in italics |

A page of your own begins with `\openpage`, which ends the page and goes on at the next right-hand one, as a chapter does. In a book that
is not two-sided it goes on at the next page.

```texish
\title{The Beach at Low Water}
\subtitle{Nine mornings}
\author{Ann Lee}
\frontmatter
\halftitle
\maketitle
\copyrightpage{
Copyright © 2026 Ann Lee

First edition
}
\dedication{For the harbor master}
\tableofcontents
\mainmatter
\chapter{The Walk}
Text.
```

## Epigraphs

```text
\epigraph{text}{source}
```

Written after a `\chapter`, it sets a quotation at the right over the text, and under it the source after a dash. With an empty source there is no dash.

```texish
\chapter{Tides}
\epigraph{Time and tide wait for no man.}{Old saying}
The sea comes and goes.
```

## The contents and the lists

`\tableofcontents`, `\listoffigures`, `\listoftables`, `\listoflistings` and `\printindex` are those of [`document`](document.md#the-table-of-contents), and each is a
chapter. The bibliography, the glossary and the index are in the contents; the contents and the lists of figures, tables and listings are not.

In a book with parts, the appendices and the back matter are set off from the last part by a space.

## The running head and the page number

A page on which a chapter or a part opens has no running head. On the others, a book printed on both sides has the title of the chapter on the left-hand page
and that of the section on the right-hand page; it is the section in which the page begins. A one-sided book has the title of the chapter.

To make another, define `\runninghead`, and `\footline` for the foot:

```texish
\geometry paper:a5 margin:18mm
\def runninghead {\inplace\headlinestyle\ifrecto{\hfil\the\headsubmark}{\the\firstmark\hfil}}
\def footline {\inplace\footlinestyle\hfil\thepage\hfil}
\chapter{The Walk}
\section{Morning}
Text. \eject
More text. \eject
The last page.
```

`\firstmark` is the title of the chapter, `\headsubmark` that of the section in which the page begins, and `\firstsubmark` that of the first section
that begins on it. `\ifrecto` is told under [Printing on both sides](document.md#printing-on-both-sides).

## The size of the page

The paper and the margins are set with `\geometry`, after `\use{book}`:

```texish
\geometry paper:6x9 inner:0.9in outer:0.7in top:0.8in bottom:0.8in
\chapter{The Walk}
Text.
```

`inner:` is the margin at the spine. A page size without a unit is in inches.

A book whose artwork runs to the edge of the paper is made with a bleed, before its first page:

| Option | What it does |
|---|---|
| `bleed:3mm` | the sheet is larger by that much at each outer edge, and what is drawn beyond the page is kept as far as that. Nothing on the page moves |
| `innerbleed:3mm` | the same at the spine, where a two-sided document has none otherwise |
| `marks:on` | marks where the sheet is to be cut, and where a cover is to be folded |

## Covers

```text
\frontcover[background]{drawing}
\backcover[background]{drawing}
```

Each makes a page that is all cover: no margins, no head, and no page number, and the page after it is numbered as if there were no cover. The **background** is a
color.

The drawing is made as in a `\picture` the size of the page. Its origin is the corner at the lower left, and y runs up. `coverwidth` and `coverheight` are the
size of the page, and `coverbleed` is the bleed. `\at` sets text at a point.

```texish
\geometry paper:6x9
\title{The Beach at Low Water}
\author{Ann Lee}
\frontcover[midnightblue]{
  \stroke{gold}
  \line{40 {coverheight / 2} {coverwidth - 40} {coverheight / 2}}
  \at anchor:center {(coverwidth / 2, 0.7 * coverheight)}{\font lmroman 26 bold\color{white}\thetitle}
  \at anchor:center {(coverwidth / 2, 0.2 * coverheight)}{\font lmroman 14 regular\color{white}\theauthor}
}
\frontmatter
\maketitle
\mainmatter
\chapter{The Walk}
Text.
\backcover[midnightblue]{
  \at anchor:center {(coverwidth / 2, 0.6 * coverheight)}{\color{white}\parbox{3in}{Nine mornings on the sand.}}
}
```

Artwork that is to reach the edge of the paper is drawn as far as `coverbleed` beyond it. The background is painted so already.

```text
\barcodearea{content}
```

In the drawing of the back cover, keeps a white rectangle clear at the foot, beside the spine. The content is a bar code, as `\isbn` of the package `barcode` makes, or
nothing where the printer adds one.

## The cover on one sheet

```text
\coversheet spine:0.7in spinetext:down { … }
\coversheet pages:312 pagethickness:0.0025in { … }
\spine[background]{drawing}
```

The printer of a paperback wants the back cover, the spine and the front cover side by side. `\coversheet` makes that sheet from the `\backcover`, the `\spine` and the
`\frontcover` in its body. Their order does not matter. It is a file of its own, and the paper is the size of one page of the book.

- **spine:** the width of the spine. Or give both
- **pages:** the number of pages, and **pagethickness:** the thickness of one page, which is half that of a leaf.
- **spinetext:** `down`, the default, has the spine read from the head of the book to its foot; `up` the other way.

The drawing of the spine is made lying on its side: `spinelength` is its length and `spinewidth` its height.

```texish
\geometry paper:6x9 bleed:0.125in marks:on
\title{The Beach at Low Water}
\author{Ann Lee}
\coversheet pages:312 pagethickness:0.0025in {
  \backcover[midnightblue]{
    \at anchor:center {(coverwidth / 2, 0.6 * coverheight)}{\color{white}\parbox{3in}{Nine mornings on the sand.}}
    \barcodearea{}
  }
  \spine[midnightblue]{
    \at anchor:center {(spinelength / 2, spinewidth / 2)}{\font lmroman 16 bold\color{white}\thetitle}
  }
  \frontcover[midnightblue]{
    \at anchor:center {(coverwidth / 2, 0.7 * coverheight)}{\font lmroman 26 bold\color{white}\thetitle}
  }
}
```

This gives one sheet, 13.03 by 9.25 inches and the room for the marks around it.

Ask the printer for the thickness of a page, or for the width of the spine.

## Settings and styles

[Styling](../../styling.md) explains the names. Those of sections, lists, captions and the like are on the page of
[`document`](document.md#settings-and-styles). `headingfont` and `docfont` stand for the typefaces that [those two settings](typefaces.md) name.

### Chapters and parts

| Name | What it is | `chapter` | `part` |
|---|---|---|---|
| `\…style` | the title | `headingfont` 24 bold | `headingfont` 28 bold |
| `\…numberstyle` | the word and the number, over that | `headingfont` 14 bold | `headingfont` 18 bold |
| `…above` | the space above | 36pt | 0pt plus 1fil |
| `…below` | the space below | 20pt plus 4pt minus 2pt | 0pt plus 1fil |
| `…numbersep` | between the number and the title | 8pt | 24pt |
| `\…layout num title` | the arrangement | flush left | centered |
| `\…name` | the word | Chapter | Part |
| `…side` | the page it opens on, `right` or `any` | `right` | `right` |
| `\thechapter`, `\thepart` | the number as it is printed | 1, 2, 3; in an appendix A, B, C | I, II, III |

`\thesection` is the number of a section, `\thechapter.\numeral{\value{section}}`, and may be defined anew as these may. What it is defined as is printed in the
heading, in references and in the contents. So it is with the [other numbers of `document`](document.md#sections), `\thefigure`, `\thetable`,
`\thelisting` and `\theequation`, which have the chapter's number before their own.

### The opening pages

| Name | What it is | Default |
|---|---|---|
| `\titlestyle`, `\subtitlestyle` | the title page | `headingfont` 24 bold and 16 regular |
| `\authorstyle`, `\datestyle` | its other lines | `docfont` 14 and 12 regular |
| `titlesep`, `subtitlesep`, `authorsep` | the spaces between them | 12pt, 36pt, 14pt |
| `titleblockabove`, `titleblockbelow` | the space above and below | 0pt plus 1fil |
| `\halftitlestyle`, `\halftitlesubtitlestyle` | the half-title | `headingfont` 17 and 12 regular |
| `halftitlesubtitle` | 1: the subtitle is there too | 0 |
| `halftitlesep` | between the two | 8pt |
| `halftitleabove`, `halftitlebelow` | the space above and below | 0pt plus 1fil; 0pt plus 2fil |
| `\halftitlelayout title subtitle` | the arrangement | centered |
| `\copyrightpagestyle` | the copyright page | `docfont` 8 regular, lines 10 points apart, ragged right |
| `\dedicationstyle` | the dedication | italic |
| `dedicationabove` | the space above it | 0.33 of the height of the text |

### Epigraphs, heads and contents

| Name | What it is | Default |
|---|---|---|
| `\epigraphstyle`, `\epigraphsourcestyle` | the text and the source | italic; nothing |
| `epigraphwidth` | its width, a part of that of the text | 0.55 |
| `epigraphtextsep` | between the text and the source | 3pt |
| `epigraphbelow` | the space below | 18 |
| `\epigraphlayout text source` | the arrangement | at the right |
| `\headlinestyle` | the running head | `docfont` 9 italic |
| `\runninghead` | its layout | centered |
| `\footlinestyle` | the page number | `docfont` 10 regular |
| `\folionumber n` | the numerals of the pages, set by the three matters | 1, 2, 3 |
| `\contentspartstyle`, `\contentschapterstyle` | a line of the contents | `docfont` 10 bold; nothing |
| `contentspartabove`, `contentschapterabove` | the space above it | 12pt plus 2pt; 0pt |
| `contentspartindent`, `contentschapterindent` | how far in it begins | 0 |
| `contentspartnumbersep`, `contentschapternumbersep` | between the number and the title | 8 |
| `\contentspartlayout`, `\contentschapterlayout`, each `num title page` | the arrangement | |
| `contentssectionindent`, `contentssubsectionindent`, `contentssubsubsectionindent` | the same for the lines of `document` | 18, 36, 54 |
| `contentsendmatterabove` | the space above the appendices and the back matter in a book with parts | 12pt plus 2pt |

### Covers

| Name | What it is | Default |
|---|---|---|
| `coverwidth`, `coverheight`, `coverbleed` | in a drawing: the size of the page, and the bleed | read only |
| `spinelength`, `spinewidth` | in the drawing of a spine: its size | read only |
| `barcodewidth`, `barcodeheight` | the rectangle of `\barcodearea` | 2in, 1.2in |
| `barcodesep` | its distance from the spine and the foot | 0.25in |
| `barcodefill` | its color | white |
| `\frontcovername`, `\backcovername` | what a viewer calls the two pages | Cover, Back Cover |

## Messages

**`\coversheet needs the width of the spine, spine:, or both pages: and pagethickness:`**. Give one or the other.

```texish error
\coversheet pages:312 {
  \frontcover[navy]{}
}
```

```text
\coversheet needs the width of the spine, spine:, or both pages: and pagethickness: (line 1, column 1):
```

**`\spine belongs in \coversheet, with the front and the back cover`**. A book file has no spine; put the covers into a `\coversheet`.

```texish error
\spine[navy]{}
```

```text
\spine belongs in \coversheet, with the front and the back cover (line 1, column 1):
```

**`chapterside and partside are right or any`**. The setting has some other word.

```texish error
\set chapterside {left}
\chapter{The Walk}
```

```text
chapterside and partside are right or any, not 'left' (line 2, column 1):
```

**`\barcodearea: what is in it is … inches, and the room that is kept clear is …`**. Make the bar code smaller, or set `barcodewidth` and `barcodeheight`.

## What it does not do

- `\dedication`, `\copyrightpage` and the covers do not appear in the contents or in the outline.
- Page numbers do not begin again with a part or a chapter, and chapters not with a part. For that write
  `\counterwithin{chapter}{part}`.
- Notes are at the foot of the page. For exercises with their solutions at the end of the book, use [`exercises`](https://github.com/texish/exercises/blob/v1.0.0/README.md).
- The text is at 10 points whatever the paper. Choose the size with `\font` and `\set baselineskip`.

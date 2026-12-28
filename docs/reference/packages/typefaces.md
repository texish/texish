# typefaces

`typefaces` holds the two settings that say in which typeface the packages set their own words: headings, titles, labels, running heads, page numbers, the names of months, the numbers
at the axis of a plot.

```text
\use{typefaces}
```

Every package that sets words loads it, so a document seldom has to.

## Example

```texish
\use{document}
\def docfont {ebgaramond}
\def headingfont {cinzel}
\font ebgaramond 11 regular

\title{Tides}
\author{Ann Lee}
\maketitle
\section{The walk}
We set out at first light.
```

The title and the heading are in Cinzel; the author and the page number are in EB Garamond, and so is the text.

## The settings

| Name | What it is | Default |
|---|---|---|
| `\docfont` | the typeface of all that the packages set besides the text | `lmroman` |
| `\headingfont` | that of headings and titles | `\docfont` |

Both are made with `\def` and hold the name of a typeface, as `\font` takes it.

**The text itself is not changed by either.** Its typeface is what `\font` says. The packages `letter`, `resume`, `slides` and `usfm` choose the typeface of the text themselves when they are loaded, and take `\docfont` for it if it is set before their `\use`. So a document in another typeface has three lines, as above, or two where the headings are to be as the
rest.

They may be set before the packages are loaded or after, and again anywhere. A setting holds from there to the end of its group. A running head and a page number are set when the page is
full, in the typeface that holds then.

The sizes are not here. Each piece has a style in its package, `\sectionstyle` or `\headlinestyle`, that holds its size and weight; [Styling](../../styling.md) tells of them.

## Messages

**`font for typeface '…' not found`**. The name is not that of a typeface that comes with texish, that the project names, or that was loaded with `\loadfont`. `\docfont` and `\headingfont` are looked at when something is set in
them, a heading or the end of a page, and the message points at the line with the `\def`.

```texish error
\use{document}
\def headingfont {cinzell}
\section{The walk}
```

```text
font for typeface 'cinzell' not found (did you mean 'cinzel'?); if it is a family of Google Fonts: texish add google:Cinzell (line 2, column 1):
```

## What it does not do

- It does not set the typeface of formulas or of code.
- A typeface without the weight or slant that a style asks for gives the nearest it has.

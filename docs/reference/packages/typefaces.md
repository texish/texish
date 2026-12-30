# typefaces

`typefaces` holds the two settings that say in which typeface the packages set their own words: headings, titles, labels, running heads, page numbers, the names of months, the numbers
at the axis of a plot.

```text
\use{typefaces}
```

Every package that sets words loads it, so a document seldom has to.

## Example

```texish
\usepackage{document}
\setmainfont{EB Garamond}
\renewcommand{\headingfont}{cinzel}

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
| `\docfont` | the typeface of all that the packages set besides the text | the main family of the document, `\maintypeface` |
| `\headingfont` | that of headings and titles | `\docfont` |

Both are made with `\newcommand` and hold the name of a typeface, as `\font` takes it.

**[`\setmainfont`](../fonts.md#the-families-of-a-document) changes the text and all that the packages set**, so a document in another typeface needs no `\docfont`. Only `slides` has a typeface of its own for `\docfont`, Alegreya Sans, and is given another there. `\docfont` is for a document whose text is
in another typeface than the rest: the text itself is not changed by either setting. In the packages `letter`, `resume` and `usfm` it is, since they choose `\docfont` for the text, unless the document has chosen a typeface
for it with `\setmainfont`, `\typeface` or `\font`.

`\maintypeface` gives the short name of the main typeface, as `\setmainfont` says it, or `lmroman`. What `\typeface` and `\font` choose is not it.

They may be set before the packages are loaded or after, and again anywhere. A setting holds from there to the end of its group. A running head and a page number are set when the page is
full, in the typeface that holds then. What `\setmainfont` says in a group does not change them.

The sizes are not here. Each piece has a style in its package, `\sectionstyle` or `\headlinestyle`, that holds its size and weight; [Styling](../../styling.md) tells of them.

## Messages

**`there is no typeface '…'`**. The name is not that of a typeface that comes with texish, that the project names, or that was loaded with `\loadfont`. `\docfont` and `\headingfont` are looked at when something is set in
them, a heading or the end of a page, and the message points at the line with the `\newcommand`.

```texish error
\usepackage{document}
\renewcommand{\headingfont}{cinzell}
\section{The walk}
```

```text
\font: there is no typeface 'cinzell' (did you mean 'cinzel'?); if it is a family of Google Fonts: texish add google:Cinzell (line 2, column 1):
```

## What it does not do

- It does not set the typeface of formulas or of code.
- A typeface without the weight or slant that a style asks for gives the nearest it has.

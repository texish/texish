# typefaces

`typefaces` holds the command `\headingfont`, by which headings and titles may have a typeface of their own.

```text
\usepackage{typefaces}
```

Every package that sets headings loads it, so a document seldom has to.

## Example

```texish
\usepackage{document}
\setmainfont{EB Garamond}
\setfontfamily\headingfont{Cinzel}

\title{Tides}
\author{Ann Lee}
\maketitle
\section{The walk}
We set out at first light.
```

The title and the heading are in Cinzel; the author, the page number and the text are in EB Garamond.

## The command

| Command | What it does | Default |
|---|---|---|
| `\headingfont` | goes on in the typeface of the headings, as `\sffamily` does in the sans-serif | `\rmfamily`, the main family of the document |

The styles of headings and titles have it in them, `\sectionstyle` as `\normalfont\headingfont` with a size and a weight. A document says what it is in one of two ways:

```texish
\usepackage{document}
\renewcommand{\headingfont}{\sffamily}
\section{In the sans-serif of the document}
\setfontfamily\headingfont{Cinzel}[Scale=0.95]
\section{In a typeface of its own}
```

- [`\setfontfamily`](../fonts.md#the-families-of-a-document) takes a typeface, a font file or a folder, with the options of a font. `\newfontfamily` is an error here, since the package has the
  command already.
- What the document says holds over what a package says, whether it stands before the `\usepackage` or after it. It holds from there to the end of the group.
- **All else that the packages set is in the main family**, which is that of `\setmainfont`: labels, running heads, page numbers, the names of months, the numbers at the axis of a plot. Only `slides` proposes a
  typeface for all of its text, Alegreya Sans, and a `\setmainfont` of the document holds over that.
- The size and the weight are not here. Each piece has a style in its package, `\sectionstyle` or `\headlinestyle`; [styling](../../styling.md) tells of them, and how one element alone is given another typeface.

## Messages

**`there is no typeface '…'`**. The name is not that of a typeface that comes with texish or that the project names.

```texish error
\usepackage{document}
\setfontfamily\headingfont{Cinzell}
\section{The walk}
```

```text
\setfontfamily: there is no typeface 'Cinzell' (did you mean 'Cinzel'?); if it is a family of Google Fonts: texish add google:Cinzell (line 2, column 27):
\setfontfamily\headingfont{Cinzell}
```

## What it does not do

- It does not set the typeface of formulas or of code: that is `\setmathfont` and `\setmonofont`.
- A typeface without the weight or slant that a style asks for gives the nearest it has.

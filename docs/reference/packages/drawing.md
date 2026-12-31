# drawing

The package `drawing` has the settings that all drawings follow: diagrams, circuits, plots, timing diagrams, maps and the
others.

```text
\usepackage{drawing}
```

You seldom load it by name. Each package that draws loads it: [barcode](https://github.com/texish/barcode/blob/v1.1.0/README.md), [calendar](https://github.com/texish/calendar/blob/v1.1.0/README.md),
[chemistry](https://github.com/texish/chemistry/blob/v1.1.0/README.md), [chess](https://github.com/texish/chess/blob/v1.1.0/README.md), [chords](https://github.com/texish/chords/blob/v1.1.0/README.md), [circuit](https://github.com/texish/circuit/blob/v1.1.0/README.md), [diagram](https://github.com/texish/diagram/blob/v1.1.0/README.md),
[map](https://github.com/texish/map/blob/v1.1.0/README.md), [music](https://github.com/texish/music/blob/v1.3.0/README.md), [plot](https://github.com/texish/plot/blob/v1.1.0/README.md), [railroad](https://github.com/texish/railroad/blob/v1.1.0/README.md) and [timing](https://github.com/texish/timing/blob/v1.1.0/README.md). A document that loads one
of them can change these settings.

## Example

```texish
\usepackage{diagram}
\usepackage{chords}

\set drawingcolor {navy}
\set drawingfill {#f3efe6}

\diagram{\node{a}{Signal} \node{b}{Switch} \arrow{a b}}

\vspace{12pt}
\chord{G}{3 2 0 0 0 3}
```

The boxes, the arrow and the chord box are navy, and the inside of the boxes is a warm cream. The two packages were told
nothing by themselves.

## What all drawings have in common

**A drawing looks like a part of its page.** Its words are in the typeface and the size of the text around it, its lines in
the color of the text, and its areas in a pale tint of the page. On a dark page with light text the lines are light and the
tint is a little lighter than the page.

**It grows with the type.** Most lengths are in `em`, the size of the type around the drawing. In a footnote a drawing is
smaller, in a slide it is larger. Commands that draw also take `scale`, which changes the whole, type and all:
`scale=0.8` is four fifths of the size.

**It is placed as a word is.** Most drawings stand in the line where they are written. `\begin{center}…\end{center}`, of the
package `document`, puts one in the middle. A plot of plain size, a diagram or a circuit has the size of what is in it. Only `\railroad` sets its
diagrams as paragraphs.

**Its words exist only inside it.** `\node`, `\resistor`, `\points` and `\place` are known in the braces of `\diagram`,
`\circuit`, `\plot` and `\drawmap` alone. A document may use these names for macros of its own.

**What a picture has can be drawn in it.** In a diagram, a circuit, a plot, a map, a timing diagram and a molecule you may
write `\line`, `\circle`, `\at` and the other commands of `\picture`.

**Mistakes are told of.** A message begins with the command that it is about, as in `\arrow: 'b' names nothing so far`. An
error stops the document. A warning does not, and the drawing is made as well as it can be.

## Changing a setting

Write the setting after `\usepackage`:

```texish
\usepackage{diagram}
\set drawingrule {0.6pt}
\renewcommand{\drawinggap}{4em}
\diagram{\node{a}{Up} \node{b}{Down} \link{a b}}
```

A color, a number, a word or a length in points is given with `\set`. A length in `em` and a style are macros, and replaced with `\renewcommand`,
so that they are worked out where the drawing stands, in the size of the type there.

Each package has settings of its own that follow these until they are set themselves. `circuitcolor` is `drawingcolor`, so
`\set circuitcolor {navy}` changes the circuits and no other drawing. Set inside a group, as in
`{\set drawingcolor {gray} \circuit{…}}`, a setting holds to the end of the group.

A style is commands that change the type, without words:

```texish
\usepackage{diagram}
\renewcommand{\diagramlabelstyle}{\fontsize{0.7em}\itshape}
\diagram[gap=5em]{\node{a}{A} \node{b}{B} \arrow[slowly]{a b}}
```

`\inplace` before a style, as the packages have it in `\newcommand{\diagramstyle}{\inplace\drawingstyle}`, carries the style out
where it stands. To add to a style and keep what is there, write `\addto\diagramlabelstyle{\itshape}`.

## Settings

| Name | What it is | Default |
|---|---|---|
| `drawingcolor` | the ink of lines; `auto` is the color of the text | `auto` |
| `drawingfill` | the color of areas; `auto` is a pale tint of the page | `auto` |
| `drawingrule` | the thickness of lines | `1pt` |
| `\drawingstyle` | style of the words in a drawing | empty: the type of the text |
| `\drawinglabelstyle` | style of the labels of lines and axes | `\fontsize{0.85em}` |
| `\drawinggap` | the distance from one thing to the next | `2.5em` |
| `\drawingpad` | the room between words and the border around them | `0.8em` |
| `drawinghalosize` | how far the halo of a word reaches out from its letters | `1.2pt` |

Not every package uses each of them. The page of a package says which of its settings follow which.

## For drawings of your own

These are for a macro or a package that draws, and wants to look like the others.

### \drawingInk, \drawingPaint, \drawingTint

```text
\drawingInk{color}
\drawingPaint{color}
\drawingTint
```

`\drawingInk` is the color it is given, and the color of the text for `auto`. `\drawingPaint` does the same for areas, and
is the tint of the page for `auto`. `\drawingTint` is that tint. Use them where a color is wanted:

```texish
\picture{
  \stroke{\drawingInk{\drawingcolor}}
  \fill{\drawingPaint{\drawingfill}}
  \linethickness{\drawingrule}
  \circle{0 0 20}
}
```

### \levelwords

```text
\levelwords[at=middle, align=center, halo=off]{x}{y}{style}{words}
```

Sets words in a picture on a baseline that does not depend on which letters they have. The names `a`, `d` and `g` in a row
stand on one line, where words that are centered by their ink would jump. `x` and `y` are numbers in the picture; `style`
may be empty.

| Option | What it is | Default |
|---|---|---|
| `at` | what `y` is: `middle`, the middle of the words; `below`, their top, for words under something; `above`, their foot | `middle` |
| `align` | what `x` is: `center`, `left` or `right` of the words | `center` |
| `halo` | a color drawn around the letters, which keeps them clear of lines below them; or `off` | `off` |

```texish
\picture{
  \line{(0,0) (120,0)}
  \levelwords[at=below]{0}{-4}{\itshape}{a}
  \levelwords[at=below]{60}{-4}{\itshape}{d}
  \levelwords[at=below]{120}{-4}{\itshape}{g}
  \levelwords[halo=\thepagecolor]{90}{0}{}{Ash}
}
```

Lines that are parted by `\\` are centered one under another.

## What it does not do

It has no command that draws. For a drawing by hand there is `\picture`, which needs no package.

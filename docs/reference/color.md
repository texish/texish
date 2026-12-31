# Color

A color is written as

- a name of the web: `navy`, `firebrick`, `lightblue`, `whitesmoke`, and the others that CSS has, or `transparent`;
- a code, `#4682b4`, with two more digits for the opacity where that is not full, `#4682b480`;
- what a command gives: `{\rgb{0.2}{0.4}{0.8}}`, `{\mixcolor{navy}{white}{0.8}}`;
- a variable that holds any of these: `\set ink {steelblue}` and then `\color{\ink}`.

| Command | What it does |
|---|---|
| `\color{navy}` | the text, and lines and frames with it, to the end of the group |
| `\global\color{navy}` | the document: the text in every group from here on, the footnotes, and the head and foot of each page |
| `\textcolor{navy}{…}` | these words |
| `\color[opacity=0.5]{navy}` | with an opacity from 0 to 1; `\textcolor`, `\pagecolor` and `\colorbox` take it too |
| `\pagecolor{ivory}` | the paper, all of this page and those after it. See [below](#the-color-of-the-paper) |
| `\nopagecolor` | paper without a color again, which is white |
| `\thecolor` `\thepagecolor` | the two as they are now, as codes |

```texish
\set ink {steelblue}
{\color{\ink}Four beats} ask, and \textcolor{firebrick}{four} answer.
```

An opacity below 0 or above 1 is an error, here and in a drawing.

LaTeX's models in brackets, `[HTML]` and `[rgb]`, are an error. A code is `\color{#14213d}` here, and parts are `\color{\rgb{0.1}{0.2}{0.3}}`. So is a mixture `navy!20`: it is
`\mixcolor{navy}{white}{0.8}`.

## The color of the paper

`\pagecolor` holds for the page that is being filled where it stands, from its top, and for all after it, until another is given. It is
so in a group too, and of two on one page the last counts. In a paragraph that goes over the end of a page, it colors the page that
is being filled when the paragraph begins, as in LaTeX. To give one page a color, set it after the `\newpage` before it, and take it back after the next:

```texish
\pagecolor{ivory}
The keeper's page.
\newpage
\nopagecolor
The page of everyone else.
```

The color goes to the edges, and with a [bleed](pages.md#for-a-printer) as far as that does. Where [several pages are on one sheet](pages.md#for-a-printer), each keeps its own.

## Colors from numbers

| Command | What it gives |
|---|---|
| `\rgb{0.2}{0.4}{0.8}` | red, green and blue, each from 0 to 1 and not to 255 |
| `\oklch{0.6}{0.12}{250}` | lightness from 0 to 1, strength (0 is gray, 0.3 is strong) and hue in degrees, any angle. Colors with the same lightness look equally light |
| `\oklchof{navy}` | those three numbers of a color, as a list |
| `\mixcolor{navy}{white}{0.8}` | a mixture: here 0.8 white and the rest navy |

A part out of its range is an error. `\rgb{27}{51}{71}` says how it is written: `\rgb{0.106}{0.2}{0.278}`, or `#1b3347`.

```texish
\for\i{0 1 2 3 4}{\colorbox{\mixcolor{navy}{white}{\i / 5}}{\phantom{MM}}}
```

Colors behind text are with [the boxes](boxes.md#frames-and-colored-boxes), those of a table with [the tables](tables.md#rows-and-cells), and
those of shapes in [drawings](drawing.md).

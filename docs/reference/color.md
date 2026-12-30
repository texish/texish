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
| `\color[opacity=0.5]{navy}` | with an opacity from 0 to 1; `\textcolor` takes it too |
| `\pagecolor{ivory}` | the paper, from this page on |
| `\thecolor` `\thepagecolor` | the two as they are now, as codes |

```texish
\set ink {steelblue}
{\color{\ink}Four beats} ask, and \textcolor{firebrick}{four} answer.
```

LaTeX's models in brackets, `[HTML]` and `[rgb]`, are an error. A code is `\color{#14213d}` here, and parts are `\color{\rgb{0.1}{0.2}{0.3}}`. So is a mixture `navy!20`: it is
`\mixcolor{navy}{white}{0.8}`.

## Colors from numbers

| Command | What it gives |
|---|---|
| `\rgb{0.2}{0.4}{0.8}` | red, green and blue, each from 0 to 1 |
| `\oklch{0.6}{0.12}{250}` | lightness from 0 to 1, strength (0 is gray, 0.3 is strong) and hue in degrees. Colors with the same lightness look equally light |
| `\oklchof{navy}` | those three numbers of a color, as a list |
| `\mixcolor{navy}{white}{0.8}` | a mixture: here 0.8 white and the rest navy |

```texish
\for\i{0 1 2 3 4}{\colorbox{\mixcolor{navy}{white}{\i / 5}}{\phantom{MM}}}
```

Colors behind text are with [the boxes](boxes.md#frames-and-colored-boxes), those of a table with [the tables](tables.md#rows-and-cells), and
those of shapes in [drawings](drawing.md).

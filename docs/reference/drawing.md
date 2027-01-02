# Drawing

`\picture` is a drawing in the text: lines, shapes, words and pictures at places that numbers give. Diagrams, plots, circuits and
maps have packages that draw with it; see [the list](packages/README.md). Images from files are [at the end](#images).

```texish
\picture[width=200pt, height=80pt]{
  \fill{lightblue} \stroke{navy} \linethickness{1pt}
  \rect[name=quay, radius=4]{10 20 70 40}
  \circle[name=buoy]{160 40 18}
  \connector[arrow=end]{quay}{buoy}
  \at{(quay)}{quay}
  \at{(buoy)}{12}
}
```

Numbers are points, x to the right and y **up**, from the lower left corner. What is set, as a color, holds for the shapes after it, to the
end of the `\group`. What is drawn later lies over what is drawn before. More numbers than a command takes are an error,
and a word that stands by itself in a picture, and is not set, is warned of: `\at{10 10}{word}` places it. Options stand in
brackets after the name of the command, `\rect[radius=4]{…}`.

| Option of `\picture` | What it is |
|---|---|
| `width` `height` | its size. Without one it is as large as what is drawn |
| `minwidth` `minheight` | the least size, where none is given |
| `padding` | room around what is drawn, where no size is given |
| `baseline` | the height in it that stands on the line of the text; its bottom otherwise |
| `cut` | what is so far outside the size is not drawn; `cut=0pt` cuts at the edges. Without it there is a warning |

## Points

A point is two numbers, bare, `{30 40}`, or in parentheses, `{(30, 40)}`. In parentheses each may be a calculation, `(x + 8, 2 * y)`;
bare, a calculation stands in braces of its own, `{{x + 8} y}` or `{{(x + 8) * 2} y}`. A command that takes several points takes them one after another:
`\line{(0, 0) (50, 20)}`.

| Written | Is |
|---|---|
| `(30:20)` | 20 from the origin, at 30 degrees, counter-clockwise from the right |
| `++(10, 5)` | 10 to the right of the last point and 5 above it, and the last point from then on |
| `+(10, 5)` | the same, while the last point stays as it was |
| `++(30:20)` `+(30:20)` | the two with an angle and a distance |

```texish
\picture[width=120pt, height=60pt]{
  \polyline{(10, 10) ++(40, 0) ++(60:30)}          // each from the one before it
  \line{(80, 10) +(90:40)}
}
```

`\coordinate{top}{(0, 100)}` names a point, which is `(top)` from then on, to the end of the group.

**Names.** Every shape, path, connector and content placed with `\at` takes `name=a`, and then

| Written | Is |
|---|---|
| `(a)` | the middle of it |
| `(a.above)` `(a.below)` `(a.left)` `(a.right)` `(a.above-right)` … | the point of its border on that side |
| `(a.30)` | the one at 30 degrees, counter-clockwise from the right |
| `(a.below 20)` | 20 farther out |
| `(a.baseline)` | the start of the line its words stand on; also `baseline-center` and `baseline-right` |
| `(a.start)` `(a.mid)` `(a.end)` `(a.0.25)` | of a line: its ends, its middle, a part of its length |

`\namedas{a}` says whether there is something of the name, `thing` or `point`, and `\ownnames{…}` keeps the names in it to itself, for a macro
that draws.

## Colors and the pen

| Command | What it does |
|---|---|
| `\stroke{navy}` `\nostroke` | the color of lines and arrows, at first that of the text; none of them |
| `\fill{lightblue}` `\nofill` | the color of areas, none at first; no areas |
| `\linethickness{1.5pt}` | how thick lines are, 1pt at first |
| `\linetype{dashed}` | `solid`, `dashed`, `dotted` or `dashdot` |
| `\dash{4 2}` | 4 drawn and 2 left out; `offset` says where in that it begins |
| `\linecap{round}` | the ends of lines: `butt`, `round`, `square` |
| `\linejoin{round}` | their corners: `miter`, `round`, `bevel` |
| `\opacity{0.5}` `\fillopacity{…}` `\strokeopacity{…}` | from 0, clear, to 1: of both, of areas, of lines |
| `\fillrule{evenodd}` | which parts of a path that crosses itself are inside; `nonzero` at first |

An area that has a fill gets an outline only with `\stroke`. What has no inside, a line, an arrow or a connector, is drawn in the color of
lines whatever the fill.

Areas may be filled with more than one color:

| Command | What it does |
|---|---|
| `\lineargradient[from=0 0, to=100 0]{white navy}` | colors from one point to another |
| `\radialgradient[center=50 50, radius=40]{white navy}` | from a point outward; `focus` is where the first color is |
| `\hatch[angle=45, spacing=4, width=0.5, color=navy]{lines}` | `lines`, `cross` or `dots`, with `background` behind them |

## Shapes

| Command | What it draws |
|---|---|
| `\line{x1 y1 x2 y2}` | a line |
| `\rect{x y width height}` | a rectangle from its lower left corner; `radius=4` rounds the corners, or `radius={4 4 0 0}` each |
| `\circle{x y r}` `\ellipse{x y rx ry}` | about a middle |
| `\arc{x y r from to}` `\arcn{…}` | a part of a circle between two angles, counter-clockwise, and clockwise |
| `\polyline{…}` `\polygon{…}` | straight lines through points, open and closed; `radius` rounds the corners |
| `\spline{…}` | a smooth line through points; `[closed]` joins its ends, `tension` goes from 0 to 1, which is straight, and `[monotone]` is a curve that does not overshoot |
| `\grid[step=10]{x1 y1 x2 y2}` | lines across and up between two corners; `step={10 20}` for each |
| `\arrow{x1 y1 x2 y2}` | a line with a head, at its end; `heads=start` or `heads=both` for another |
| `\arrowhead{x1 y1 x2 y2}` | the head alone, at the second point, in the color of lines |

`head` is `triangle`, `stealth`, `bar` or `dot`, and `size` how long the head is, wherever there is one.

## Paths

A path is drawn as one, with one color inside:

```texish
\picture[width=120pt, height=70pt]{
  \stroke{firebrick}\fill{mistyrose}
  \path{\moveto{10 10} \lineto{60 10} \curveto{90 10 90 60 60 60} \lineto{10 60} \close}
}
```

| Command | What it does |
|---|---|
| `\path{…}` | draws what is in the braces; `radius`, `arrow=end`, `head`, `size` and `name` as above |
| `\moveto{x y}` | begins at a point. A path begins with it, or with a shape |
| `\lineto{x y}` | a line to a point |
| `\curveto{x1 y1 x2 y2 x y}` | a curve to the last point, by two that pull it; `\quadto{x1 y1 x y}` by one |
| `\rmoveto` `\rlineto` `\rcurveto` `\rquadto` | the same, counted from where the path is |
| `\close` | back to its beginning |
| `\clip{…}` | what is drawn next is seen only inside this, to the end of the group |

Shapes in a `\path` are a part of it.

These take a path as an argument, which is the commands that draw it, or `\pathof{name}` for something drawn already:

| Command | What it gives or draws |
|---|---|
| `\pathlength{path}` | how long it is |
| `\pathpoint{0.5}{path}` | the point at that part of its length |
| `\pathangle{0.5}{path}` `\pathdirection{0.5}{path}` | which way it goes there, in degrees, or as a point |
| `\pathfraction{point}{path}` | how far along it is nearest to a point |
| `\pmeetpaths{path}{path}` | the points where two meet |
| `\subpath[from=0.2, to=0.8]{path}` | a part of it |
| `\offsetpath{4}{path}` | a line beside it, 4 to its left; `join` for its corners |
| `\wavyline{path}` `\zigzag{path}` `\coil{path}` | a wave, a zigzag or a spring along it. `length` is that of a turn, or `turns` how many there are; `height`; and `ends` the straight part at each end |
| `\curlybrace{path}` | a brace along it, on its left; `height`, and `at`, the part of its length where its point is |
| `\markpath{0.2 0.5}{path}{…}` | draws something at these places, turned as the path goes |
| `\textonpath{path}{…}` | words along it. `start`, `center` or `end` says at which part of its length they begin, have their middle or end, and `offset` how far from the line they stand |

## Words and lines between things

| Command | What it does |
|---|---|
| `\at{point}{…}` | sets words, or anything, with their middle on the point |
| `\at[anchor=left]{point}{…}` | another part of them on the point: `above`, `below`, `left`, `right`, the corners, `baseline` |
| `\at[border=rounded, padding=6]{point}{…}` | in a border: `rectangle`, `rounded`, `stadium`, `circle`, `ellipse`, `diamond`, `parallelogram`, `hexagon`; `minwidth`, `minheight`, `radius` |
| `\at[halo=white]{point}{…}` | with a line of that color around the letters, `halosize` wide |
| `\connector{a}{b}` | a line between two names, from border to border, or between points |
| `\beside{…}` | words beside the connector before it. `at` is the part of its length, `side` is `above`, `below`, `left`, `right` or `on`, `gap` the distance, 3, and `of` another line by its name. It takes `border` and what goes with it, as `\at` does |
| `\glyph{point}{9742}` | one character by its number; `\fontglyph{point}{noto}{12}{9742}` from a font of its own. Its `baseline` is on the point, or what `anchor` says. One that the font lacks is drawn from [the font that text has it from](fonts.md#the-typefaces) |
| `\textpath{point}{…}` | the outline of words as a shape; `\textoutline{point}{…}` gives it as a list. Its middle is on the point, or what `anchor` says |

A connector takes these options:

| Option | What it is |
|---|---|
| `arrow=end` | a head at the `end`, the `start`, or `both` |
| `route=hv` | `straight`, `curve`, or with corners: `hv`, `vh`, `hvh`, `vhv` (across, up). `turn` is where the corner is, and `radius` rounds it |
| `bend=30` | a curve to the left by so many degrees; or `out` and `in`, the angles at its ends |
| `loop=above` | a line from a thing to itself, `reach` far |
| `shift=4` | beside where it would be |
| `gap=3` | room at its ends |

```texish
\picture[padding=4pt]{
  \at[name=a, border=rounded]{(0, 0)}{asks}
  \at[name=b, border=rounded]{(110, 0)}{answers}
  \connector[arrow=end, bend=30]{a}{b} \beside{four}
  \connector[arrow=end, bend=30]{b}{a} \beside{four}
}
```

## Groups and fading

| Command | What it does |
|---|---|
| `\group{…}` | colors, pen, coordinates and clip are afterwards as they were. `opacity=0.5` and `blend=multiply` make it one thing that is clear, or mixed with what is under it |
| `\fade[from=0 0, to=100 0]{…}` | a group that grows clear from one point to another, or with `center` and `radius` from a point outward, which `focus` moves; `opacity={1 0.5 0}` along the way, and `opacity=0.9` from there to clear |
| `\overlay{…}` `\underlay{…}` | the second draws under the first, which came before it |

The values of `blend` are `normal`, `multiply`, `screen`, `overlay`, `darken`, `lighten`, `color-dodge`, `color-burn`, `hard-light`, `soft-light`, `difference`, `exclusion`,
`hue`, `saturation`, `color` and `luminosity`.

## Other coordinates

These change where everything after them is drawn, to the end of the group:

| Command | What it does |
|---|---|
| `\translate{20 10}` | moves |
| `\rotate{30}` | turns, counter-clockwise; `about={50 50}` around a point |
| `\scale{2}` `\scale{2 1}` | larger, both ways alike or across and up; also with `about` |
| `\skew{10 0}` | leans, by degrees across and up; also with `about` |
| `\reflect{x1 y1 x2 y2}` | mirrors at a line |
| `\transformby{a b c d e f}` | any of these by its six numbers: (x, y) goes to (ax + cy + e, bx + dy + f) |

`\topicture{point}` gives where a point is in the whole picture, and `\frompicture{point}` the way back. These bend what is drawn in them:

| Command | What it does |
|---|---|
| `\perspective{x y width height}{x1 y1 x2 y2 x3 y3 x4 y4}{…}` | puts a rectangle on four corners: bottom left, bottom right, top right, top left |
| `\bend{path}{…}` | lays the x axis along a path; `origin` says where 0 is on it |
| `\warp{\macro}{…}` | moves each point as a macro says that is given its two numbers |

## Computing with points

These work anywhere, also in an expression with variables that hold points, `\set a = {\point{(3, 4)}}` and then `padd(a, b)`.
In the text a point is printed, `(4, 6)`, and so is a number; a list is not:

| Command | What it gives |
|---|---|
| `\point{(3, 4)}` | a point, for a variable to keep |
| `\xof{p}` `\yof{p}` | its numbers |
| `\padd{a}{b}` `\psub{a}{b}` | the sum, the difference |
| `\pscale{a}{2}` | a point times a number |
| `\pmid{a}{b}` `\pdist{a}{b}` | the middle between two, how far they are apart |
| `\pperp{a}` `\pnormalize{a}` | a quarter turn, and the point 1 from the origin that way |
| `\pfoot{p}{a b}` | the point of a line nearest to a point |
| `\pmeetlines{a b}{c d}` | where two lines meet |
| `\pmeetlinecircle{a b}{x y r}` `\pmeetcircles{x y r}{x y r}` | where a line and a circle, or two circles meet, as a list |

## Images

| Command | What it does |
|---|---|
| `\includegraphics[width=0.5\linewidth]{bell.png}` | an image, PNG or JPEG, or a page of a PDF file, in a width; also `height` and `scale` |
| `\includegraphics[page=3, width=3in]{report.pdf}` | a page of a PDF file, the first without `page`, as large as it is there unless a size is given. [More below](#a-page-of-a-pdf-file) |
| `\includegraphics{bell.png}` | one at its own size, a pixel being `imageScaling` points, 1. `files:bell` is one that [the manifest names](projects.md#files-in-the-document), as in `\readgeojson` too |
| `\defbitmap{mark}{8}{8}{1}{…}` | a small black image written in the document: its name, width and height in pixels, bits for each, and those in base64 |
| `\usebitmap[width=10pt]{mark}` | sets it, in a `width`, a `height` or both. `\imagessupported` is 0 where no image can be shown |

A file is looked for beside the file that names it and beside the document. In a [project](projects.md#naming-files) it is a path from the root, or from the chapter with `./`.

### A page of a PDF file

```texish
The first page of the report, \includegraphics[height=60pt]{report.pdf}, and the second,
\fbox{\includegraphics[page=2, height=60pt]{report.pdf}}.
```

To have pages of a file as pages of the document, see [`\includepdf`](pages.md#pages-of-a-pdf-file).

- **In a PDF it is the page itself**: its lines stay lines, its text can be searched and copied, its fonts and colors are those it has. What
  several pages of a file share, a font or a logo, is in the document once. What of a page is outside its CropBox is not shown, and a page that is
  kept turned is set as it is shown.
- **In a PNG it is drawn.** A font that is not in the file is shown in another, and a picture packed as JPEG 2000, JBIG2 or fax is a gray
  place, as a shading made of patches is left out. A warning says so for each. In a PDF all of them are as they were.
- **Links to an address work**, `https://…` and the like. Those to another page of its file, form fields, notes and the outline of the file are not taken over.
- **A file with a password is an error**, also where it opens without asking, and so is a damaged one some of whose pages are lost. One whose
  table alone is damaged is read.

## Maps

`\readgeojson[west=…, south=…, east=…, north=…, width=…, detail=…]{coast.geojson}` reads coasts, borders and rivers as lines to draw, or with `only` and `by` those of some names: `by` is the property that has the name, `only` a list of them. The package
[`map`](https://github.com/texish/map/blob/v1.1.0/README.md) does that for you.

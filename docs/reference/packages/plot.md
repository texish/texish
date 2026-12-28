# plot

The package `plot` draws curves, points, bars and the like on two axes, from numbers in the document or from a file.

```text
\use{plot}
```

## Example

```texish
\use{plot}

\set resistance {-20 96.36  -10 55.05  0 32.55  10 19.87  20 12.49  30 8.06}

\plot width:260 height:150 {
  \xaxis {temperature (°C)}
  \yaxis {resistance (kΩ)}
  \function color:gray [by the formula]{10*exp(3827*(1/(x + 273.15) - 1/298.15))}
  \points [measured]{\resistance}
  \reference y:30 [the alarm]
}
```

Six points lie on a falling gray curve. A dashed line crosses the plot at 30, with its words on it. The axes have found
their ranges and round numbers by themselves, and a legend says which is the formula and which was measured.

## \plot

```text
\plot [title] options {…}
```

Draws a plot. The commands below exist only in its braces. It is a word of the line it stands in;
`\begin{center}…\end{center}`, of the package `document`, centers it.

| Option | What it is | Default |
|---|---|---|
| `[title]` | words over the plot | none |
| `width:`, `height:` | the size of the whole, with its words | `plotwidth`, `plotheight` |
| `scale:` | makes all in it smaller or larger, type too; with `width:`, the whole keeps that width | `1` |
| `grid:` | `on` draws lines across for both axes | `plotgrid` |

What comes first lies underneath. The axes lie over the areas, bars and bands that a plot begins with.

## The axes

```text
\xaxis options {words}
\yaxis options {words}
```

An axis finds its own range and its numbers. These commands say more of it, anywhere in the plot. The words stand along the
axis and may be empty.

| Option | What it is | Default |
|---|---|---|
| `from:`, `to:` | the ends of the axis | found from the data |
| `step:` | the distance between its numbers; on [an axis of dates](#dates) `day`, `week`, `month`, `year`, or so many: `{3 months}` | a round one |
| `scale:` | `linear` or `log` | `linear` |
| `ticks:` | numbers at these places alone: `ticks:{0 1.5 6}`; a map gives their words: `ticks:{\map{0 0  3.1416 {$\pi$}}}` | |
| `categories:` | names in place of numbers, at 1, 2, 3 and so on: `categories:{Mon Tue Wed}` | |
| `before:`, `after:` | what stands around each number: `before:{\$}`, `after:{ m}` | nothing |
| `format:` | the pattern of the dates on an axis of dates: `format:{D MMM}` | by the step |
| `minor:` | smaller ticks: into how many parts a step is divided | `0` |
| `grid:` | `on` or `off`: lines across the plot at its numbers | that of the plot |
| `zero:` | `on` or `off`: a line at zero | drawn across for y, not for x |

The y axis begins at zero for bars, and where the least value is small beside the largest.

```texish
\plot grid:on {
  \xaxis from:0 to:{2 * pi} ticks:{\map{0 0  3.1416 {$\pi$}  6.2832 {$2\pi$}}} {angle}
  \yaxis step:0.5 {}
  \function side:right [sin]{sin(x)}
  \function side:right [cos]{cos(x)}
}
```

## What is drawn

Each has the form `\command [words] options {data}`. The words go into the legend.

| Command | What it draws | Data |
|---|---|---|
| `\curve` | a line from point to point | x y x y … |
| `\steps` | a line that goes level to the next x, and then up or down | x y … |
| `\area` | the area between a line and zero | x y … |
| `\bars` | upright bars | x y … |
| `\points` | marks | x y … |
| `\bubbles` | circles whose area is the third number | x y size … |
| `\errorbars` | an upright line as far as the error to both sides, with caps | x y error … |
| `\band` | the area between two values | x low high … |
| `\histogram` | bars that say how many values are in each part of the range | values |
| `\trend` | the straight line that fits the points best | x y … |
| `\function` | an expression in `x` | `{sin(x)}` |

Data is a list: numbers parted by spaces, or a variable that holds them. An x may be a name, `\bars{Mon 3 Tue 5}`, and the
axis then has the names. The rows of a table are data too; see [Data from a file](#data-from-a-file).

All of these take `color:`. Without it the first series has the color of the text, and the others have those of `plotcolors`
in turn. Further options:

| Option | Of | What it is | Default |
|---|---|---|---|
| `line:` | `\curve` `\steps` `\trend` `\function` | `solid`, `dashed` or `dotted` | `solid` |
| `rule:` | the same, and `\errorbars` | the thickness | `plotrule` |
| `side:` | `\curve` `\steps` `\points` `\trend` `\function` | sets the words beside the last point, `above`, `below`, `left` or `right`, and not in the legend | |
| `shape:` | `\points` | `circle`, `square`, `triangle` or `diamond` | `plotmarks` in turn |
| `size:` | `\points` | how wide a mark is | `plotmarksize` |
| `values:` | `\bars` | `on` prints the value over each bar | `off` |
| `bins:` | `\histogram` | how many bars | found, with round ends |
| `from:`, `to:` | `\function` | where the curve begins and ends | the whole axis |
| `name:` | `\trend` | a name for its numbers | |

A plot that has nothing but functions needs the ends of its x axis: `\xaxis from:0 to:3 {}`, or `from:` and `to:` of a
`\function`.

Two series of `\bars` in one plot stand side by side at each x:

```texish
\plot width:280 {
  \yaxis {trains}
  \bars values:on [1960]{Mon 12  Tue 9  Wed 14}
  \bars values:on [1970]{Mon 7  Tue 5  Wed 8}
}
```

With `name:fit`, `\trend` leaves the numbers of its line: `\the{fit.slope}`, `\the{fit.intercept}`, and `\the{fit.correlation}`,
which says how near the points are to the line, from −1 to 1. They hold after the plot too.

```texish
\set growth {0 2.1  1 3.9  2 6.2  3 7.8  4 10.1}
\plot width:240 {
  \points{\growth}
  \trend name:fit {\growth}
}

It grows by \the{round(fit.slope, 2)} each day.
```

## \reference and \annotate

```text
\reference [words] y:30 options
\annotate options {words}
```

`\reference` draws a line across the plot at `y:`, or upright at `x:`. It takes `color:`, `line:` (`dashed` if nothing is
said), `rule:` and `side:` for its words. Both `x:` and `y:` draw two lines.

`\annotate` sets words at a point of the data. The option says on which side of the point they are, and which point:
`above:(20,30)`, `below:`, `left:` or `right:`. It takes `color:` too.

## \legend

```text
\legend at:below-left
```

The legend is there when a series has words. It finds a corner without data, or a place beside the plot. `\legend` says
where it is: `above-right`, `above-left`, `below-right`, `below-left`, `right` for beside the plot, or `auto`.

## Data from a file

`readdata` reads a file whose fields are parted by commas, with a name that ends in `.csv`, or by tabs, with one in `.tsv`.
Its first row names the columns. A list of maps in a [JSON file](../language.md#data-from-a-file) is as good. The options of a series then say which columns it draws:

```text
stations.csv

name,line,opened,sold,Unit price
Harbor,Coast,1994,310.5,4.50
Lighthouse,Coast,2001,122,4.50
Summit,Hill,1988,87.25,6.00
Quarry,Hill,2010,45,6.00
```

```texish
\set stations = {readdata("stations.csv")}

\plot width:300 {
  \yaxis {tickets a day}
  \bars x:name y:sold {\stations}
}
```

The file is looked for beside the document. In a [project](../projects.md#naming-files) its name is a path from the root. A column whose name has a space in it stands in braces, `y:{Unit price}`.

| Command | Options that name columns |
|---|---|
| `\curve` `\steps` `\area` `\bars` `\points` `\trend` | `x:` `y:` |
| `\bubbles` | `x:` `y:` `size:` |
| `\errorbars` | `x:` `y:` `error:` |
| `\band` | `x:` `low:` `high:` |
| `\histogram` | `x:` |

Each of them takes a key too, which is written [as that of `\sort` is](../values.md#order-and-groups): `y:{_.sold * 2}`, or
`y:{r -> r.sold * r["Unit price"]}`. So the items need not be rows of a table, and a group may have one bar:

```texish
\set stations = {readdata("stations.csv")}

\plot width:300 {
  \yaxis {tickets a day}
  \bars x:key y:{total(_.items, by: "sold")} {\groupby by:line {\stations}}
}
```

`\filter` takes some of the rows. With a loop there is a series for each value of a column:

```texish
\set stations = {readdata("stations.csv")}

\plot width:300 {
  \xaxis {opened}
  \yaxis {tickets a day}
  \for\l{Coast Hill}{\points x:opened y:sold [\l]{\filter\s{\stations}{s.line = l}}}
}
```

**An empty field is a gap.** A line, an area and a band stop before it and go on after it, a value between two gaps is a mark, and a
missing bar keeps its place. `{\filter\s{\stations}{given(s.sold)}}` leaves such rows out, and the line then goes over them.
Without its `x:` a row has no place, and that is an error.

```texish
\plot width:260 {
  \curve x:day y:high {\datarows{day high}{1 11  2 13  3 {}  4 16  5 {}  6 12  7 14}}
}
```

A small table may stand in the document. `\datarows` names the columns and then gives the fields, row after row:

```texish
\set readings {\datarows{day low high}{1 4 11  2 6 13  3 5 15  4 8 16}}

\plot width:260 {
  \xaxis {day}
  \yaxis after:{ °C} {}
  \band x:day low:low high:high {\readings}
  \curve x:day y:high {\readings}
}
```

The same rows are a table of the document by `\datatable{stations}`, of the package `document`.

## Dates

Where the values are [dates](../language.md#dates), the axis is one of time: `types:` of `\readdata` makes them of a column, and
`date(…)` of a text. Its marks are at days, Mondays, the first of months or of years, and the year stands where it is new.

```texish
\set members {\readdata types:{joined:date} {members.csv}}
\plot width:300 { \points x:joined y:{r -> r.joined.month} {\members} }

\set tides {\datarows{day high}{2027-05-03 3.9  2027-05-10 4.4  2027-05-17 3.6  2027-05-31 4.1}}
\plot width:300 {
  \xaxis step:week format:{D/M} {}
  \curve x:{date(_.day)} y:high {\tides}
  \reference x:{date("2027-05-24")} [new moon]
}
```

- `from:`, `to:`, `ticks:`, `\reference` and `\annotate` take dates, `from:{date("2027-01-01")}`.
- The names of months are English. In a text of another language the marks are numbers, `2027-05`, and `format:` may say them otherwise.
- A height may be a date for all but `\bars` and `\area`, which stand on zero. Dates and numbers have no axis together, and one of
  dates has no `scale:log` and no `minor:`.
- **A text that is written as a date is a name**, `\bars{2027-05-04 3 2027-05-09 5}`, as `Mon` is: such names stand at equal steps.

## Plots side by side

```text
\plotrow gap:auto letters:on {\plot{…} \plot{…}}
```

Sets the plots in one line, as wide as the text, with their x axes level and (a) and (b) under them. `gap:` is the space
between them, and `letters:off` leaves the letters out.

```texish
\plotrow {
  \plot{\xaxis{x} \function from:0 to:3 {x^2}}
  \plot{\xaxis{x} \yaxis scale:log {} \function from:0 to:5 {exp(x)}}
}
```

## Drawing in a plot

Whatever a `\picture` has can stand in a plot. `\plotx{3}` and `\ploty{5}` are where a place in the data is in the picture,
and `\plotclipped{…}` cuts a drawing off at the edges of the axes:

```texish
\plot width:240 {
  \xaxis from:0 to:10 {}
  \yaxis from:0 to:10 {}
  \plotclipped{\nostroke\fill{lightyellow}\polygon{(\plotx{2},\ploty{0}) (\plotx{4},\ploty{0}) (\plotx{4},\ploty{10}) (\plotx{2},\ploty{10})}}
  \curve{0 1  3 6  10 8}
}
```

The braces of a plot are carried out two or three times: first to find what the axes have to hold, and last to draw. A
counter that is stepped in them goes too far.

## Settings

Set them with `\set` after `\use{plot}`, and a style with `\def`.

| Name | What it is | Default |
|---|---|---|
| `plotwidth` | the width of the whole; `auto` is `26em`, or the line where that is shorter | `auto` |
| `plotheight` | the height of the whole; `auto` is 0.62 of the width | `auto` |
| `plotcolor` | the axes, and the first series | `drawingcolor` |
| `plotfill` | the areas and bars of the first series | `drawingfill` |
| `plotrule` | the thickness of curves | `drawingrule` |
| `plotaxiscolor` | the color of the axes | `plotcolor` |
| `plotaxisrule` | the thickness of the axes, the ticks and the outlines of bars | `0.5pt` |
| `plotcolors` | the colors of the series in turn; `auto` is `plotcolor` | `auto #0072b2 #d55e00 #009e73 #cc79a7 #e69f00 #56b4e9` |
| `plotticksize` | how long a tick is | `0.35em` |
| `plotgrid` | `on` or `off`: lines across the plot | `off` |
| `plotgridcolor`, `plotminorgridcolor` | their colors; `auto` is a light tint of the text | `auto` |
| `plotreferencecolor` | the color of `\reference` | `gray` |
| `plotmarks` | the shapes of `\points` in turn | `circle square triangle diamond` |
| `plotmarksize` | how wide a mark is | `0.45em` |
| `plotbarwidth` | the part of the way to the next bar that one takes, or all those at one x | `0.6` |
| `ploterrorsize` | how wide the cap of an error bar is | `0.6em` |
| `plotbubblesmallest`, `plotbubblelargest` | how wide the smallest and the largest bubble are | `0.6em`, `3.6em` |
| `plotbubbleopacity` | how much a bubble covers, from 0 to 1 | `0.55` |
| `plotbandopacity` | the same for a band | `0.25` |
| `plotsamples` | at how many places a `\function` is worked out | `120` |
| `plotclip` | `off` draws what is outside the ranges too | `on` |
| `plotrowgap` | the space between the plots of a `\plotrow` | `2em` |
| `plottickstyle` | style of the numbers and names along the axes | `drawinglabelstyle` |
| `plotlabelstyle` | style of the words of an axis | `plottickstyle` |
| `plotvaluestyle` | style of the values of bars | `plottickstyle` |
| `plotannotationstyle` | style of `\annotate`, and of words at a curve or a line | `plottickstyle` |
| `plotlegendstyle` | style of the legend | `plottickstyle` |
| `plottitlestyle` | style of the title | the typeface of headings, bold |
| `plotletterstyle` | style of (a) and (b) in a `\plotrow` | `plottickstyle` |
| `plotletter` | a macro that makes the letter from its number | `(\alph{\n})` |

## Messages

A number is missing from a list of points:

```texish error
\plot{\curve{0 1  1 2  2}}
```

```text
\curve: each point is 2 numbers, and the 5 given are no whole number of points (line 1, column 7):
```

Rows of a table, and nothing that says which columns to draw:

```texish error
\set stations = {readdata("stations.csv")}
\plot{\bars{\stations}}
```

```text
\bars: these are rows of a table, and x: and y: must name the columns; there are name, line, opened, sold, Unit price (line 2, column 7):
```

A column that is not there:

```texish error
\set stations = {readdata("stations.csv")}
\plot{\bars x:name y:price {\stations}}
```

```text
\bars: y: names no column 'price'; there are name, line, opened, sold, Unit price (line 2, column 7):
```

Some points are outside the ends that you gave to an axis. This is a warning:

```texish error
\plot{\xaxis from:0 to:3 {} \points{1 1  2 4  5 2}}
```

```text
\points: 1 of 3 points is outside the ranges of the axes (line 1, column 29):
```

Zero, or less, on a logarithmic axis:

```texish error
\plot{\yaxis scale:log {} \curve{0 0  1 10  2 100}}
```

```text
\curve: 0 cannot be on a logarithmic axis, which has only numbers above 0 (line 1, column 1):
```

The names along the x axis have no room. Make the plot wider, or the names shorter:

```texish error
\plot width:150 {\bars{Lighthouse 122 Mountain-top 87 Quarry-side 45}}
```

```text
\plot: the names along the x axis touch; a wider plot or shorter names would mend it (line 1, column 1):
```

## What it does not do

There are no pie charts, no bars that lie level or stand on each other, and no axes in three dimensions. A second y axis at the right
has to be drawn by hand.

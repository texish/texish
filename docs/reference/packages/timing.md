# timing

The package `timing` draws timing diagrams: signals one under another over one axis of time, each written as a string of
letters.

```text
\use{timing}
```

## Example

```texish
\use{timing}

\timingparameter{AS}{35}

\timing {
  \periods{T1 T2 T3 T4}
  \guides{1 2 3}
  \clock{clock}{CLK}{4}
  \bus{address}{A1–A23}{x=..}{ADDRESS}
  \signal{strobe}{/AS}{h.lh}
  \arrow[\timingname{AS}]{clock@1 strobe@2}
}

The strobe follows within \timingvalue{AS}.
```

Three rows stand one under another, with their names at the left: a clock of four periods, a bus that is unknown at first and
then has the value ADDRESS, and a strobe that is low in the third period. The names T1 to T4 are over the rows, and dashed lines
go down at the times 1, 2 and 3. An arrow below the strobe measures the time from the edge of the clock at 1 to that of
the strobe at 2, with the label tAS. The text under the diagram ends in 35 ns.

## \timing

```text
\timing width:auto scale:1 {…}
```

Draws a diagram. The commands below exist only in its braces, and whatever a `\picture` has may stand there too. Time is
counted in periods of the clock, from 0 at the left.

| Option | What it is | Default |
|---|---|---|
| `width:` | how wide the whole is, a length or a number of points, `{hsize / 2}`; the periods are made to fit | as wide as the periods, each `timingperiod`, need |
| `scale:` | the size of the whole, type and all | `1` |

### \signal, \bus, \clock

```text
\signal{name}{label}{wave}
\bus{name}{label}{wave}{values}
\clock{name}{label}{periods}
```

Each draws one row, under the row before it. The name is one word, for arrows. The label stands at the left; one that begins
with a slash, `/AS`, is active low and is printed with a bar over it.

A bus is a signal with values. They are given in the order they come, parted by spaces; a value of several words stands in
braces. `\clock` draws as many whole periods as it is told, each rising first.

### The letters of a wave

Each letter takes one step, `timingstep` periods long. Spaces are for the reader.

| Letter | What it is |
|---|---|
| `h` or `1` | high |
| `l` or `0` | low |
| `p` | a cycle of a clock, rising first |
| `n` | a cycle of a clock, falling first |
| `z` | not driven: a line at the middle |
| `x` | unknown, or of no matter: hatched |
| `=` | the next of the values |
| `2` to `9` | the next of the values, with a tint of its own from `timingtints` |
| `.` | goes on as before |
| `\|` | goes on as before, with a break: time that is left out |

An edge at the time *t* has the middle of its slope exactly at *t*, where `\guides` and `\arrow` put it.

```texish
\timing {
  \signal{clk}{SCK}{l nnnn l}
  \signal{sel}{/CS}{hl...h}
  \bus{out}{MOSI}{x2345x}{D3 D2 D1 D0}
  \signal{in}{MISO}{z.lh.z}
}
```

### \guides

```text
\guides{1 2.5}
```

Draws dashed lines through all rows at these times.

### \periods

```text
\periods from:0 width:1 {T1 T2}
```

Writes names over the diagram, each in the middle of its period. `from:` is the time at which the first begins, and `width:`
how many periods each takes.

### \arrow

```text
\arrow[label] row:name shift:0 {clock@1 strobe@1.25}
```

Draws an arrow with two heads from a time in one signal to a time in another, and dotted lines from both down to it. An end
is the name of a signal, `@`, and the time. More than two ends make a chain of arrows. The arrow runs under the lower of
the two rows, or under that of `row:`; `shift:3pt` moves it up by so much. An arrow may name a signal that comes after it.

## The figures of a data sheet

```text
\timingparameter{AS}{35}
\timingname{AS}
\timingvalue{AS}
\timingboth{AS}
```

`\timingparameter` gives a time a name and a value, once. `\timingname{AS}` prints its symbol, an italic *t* with AS below
the line. `\timingvalue{AS}` prints 35 ns, with the unit of `timingunit`, and `\timingboth{AS}` both, with an equals sign
between them. These work in the text and in the labels of arrows.

## Settings

Set a number, a word or a color with `\set`, a length in `em` or a style with `\def`, after `\use{timing}`.

| Name | What it is | Default |
|---|---|---|
| `timingstep` | how many periods a letter of a wave takes; `0.5` for half ones | `1` |
| `timingcolor` | the ink of the waves | `drawingcolor` |
| `timingrule` | the thickness of their lines | `drawingrule` |
| `timingfill` | the area of a value | `drawingfill` |
| `timingtints` | the eight areas of the letters `2` to `9` | `lemonchiffon lightcyan mistyrose honeydew lavender linen aliceblue whitesmoke` |
| `timingperiod` | the width of a period | `3.2em` |
| `timingrowheight` | from low to high | `1.2em` |
| `timingrowgap` | from row to row, where the arrows run | `1.4em` |
| `timingslope` | how far an edge leans | `0.3em` |
| `timinglabelsep` | from the labels to the waves | `1.2em` |
| `timinglabelwidth` | the width kept for the labels, to have several diagrams alike; `auto` is the widest | `auto` |
| `timingunknown` | how `x` is drawn: `hatch` or `shade` | `hatch` |
| `timingunknownfill` | the area of an `x` that is shaded; `auto` is a gray of the page | `auto` |
| `timinghatchcolor` | the color of the hatching | `gray` |
| `timinghatchgap` | from line to line of the hatching | `0.3em` |
| `timingguidecolor` | the color of the guides | `gray` |
| `timingarrowcolor` | the ink of arrows | `timingcolor` |
| `timingarrowrule` | the thickness of arrows, guides and hatching | `0.5pt` |
| `timingheadsize` | how long an arrowhead is | `0.45em` |
| `timingunit` | what `\timingvalue` writes after a figure | `ns` |
| `timinglabelstyle` | style of the names of the signals | `drawinglabelstyle` |
| `timingvaluestyle` | style of the values of a bus | `drawinglabelstyle` |
| `timingarrowstyle` | style of the labels of arrows | `drawinglabelstyle` |
| `timingperiodstyle` | style of the names of the periods | `drawinglabelstyle` |

## Messages

There are more values than places for them, or fewer. Most often a `=` is missing, or a value of two words has no braces:

```texish error
\timing{\bus{d}{DATA}{x==}{READ DATA OUT}}
```

```text
\bus: the wave of 'd' has 2 places for values, and 3 values are given (line 1, column 9):
```

The waves end at different times: one has a letter too many or too few. End it with `.` to go on:

```texish error
\timing{\signal{a}{A}{hlh} \signal{b}{B}{hl}}
```

```text
\timing: the waves end at different times: a at 3, b at 2 (line 1, column 1):
```

A value is wider than its place. Make `timingperiod` larger, or the value shorter:

```texish error
\timing{\bus{d}{DATA}{=x}{{A LONG VALUE}}}
```

```text
\bus: the value 'A LONG VALUE' of 'd' is wider than its place, and is cut off (line 1, column 9):
```

An arrow names a signal that is not there:

```texish error
\timing{\clock{c}{CLK}{2} \arrow{c@1 d@1.5}}
```

```text
\arrow: 'd' names nothing; there are c (line 1, column 27):
```

## What it does not do

It does not work out times: an edge is where the wave says, and an arrow measures nothing. Analog waves and slopes of
different lengths have no letters; draw them with the commands of `\picture`.

# diagram

The package `diagram` draws things in boxes and the lines between them: block diagrams, flowcharts, automata and
entity-relationship diagrams.

```text
\use{diagram}
```

## Example

```texish
\use{diagram}

\flowchart {
  \start{pass}{The train passes}
  \decision{lamp}{Tail lamp?}
  \process{close}{Close the line}
  \process right:lamp {warn}{Ring 4-5 to Ash}
  \arrow{pass lamp}
  \arrow[yes]{lamp close}
  \arrow[no]{lamp warn}
  \arrow route:vh {warn close}
}
```

Three things stand one below another: a stadium, a diamond and a rectangle. A second rectangle is to the right of the
diamond. Arrows join them, two with a label, and the last goes down from `warn` and then across to `close`.

## The four drawings

```text
\diagram       options {…}
\flowchart     options {…}
\automaton     options {…}
\entitydiagram options {…}
```

Each has commands of its own, which exist only in its braces. All four have `\node`, `\arrow` and `\link` too.

| Drawing | Commands for things |
|---|---|
| `\diagram` | `\node` |
| `\flowchart` | `\start` `\process` `\decision` `\inputoutput` `\subroutine` `\finish` |
| `\automaton` | `\state` |
| `\entitydiagram` | `\entity` `\relationship` `\attribute` |

Their options:

| Option | What it is | Default |
|---|---|---|
| `gap:` | the distance from border to border of neighbors | `diagramgap`; `stategap` in an automaton, `entitygap` in an entity diagram |
| `direction:` | where a thing without a place stands from the one before it: `right`, `below`, `left` or `above` | `right`; `below` in a flowchart |
| `scale:` | the size of the whole, type and all | `1` |
| `equal:` | `on` makes all things of one shape as large as the largest of them; `off` makes each as large as its words need | `on` |

A drawing is a word of the line it stands in. `\begin{center}…\end{center}`, of the package `document`,
centers it.

## Things

```text
\node options {name}{words}
```

Draws the words in a border. The name is one word; arrows and other things use it. The words may have several lines, parted
by `\\`, and may hold a formula or a picture. The other commands for things have the same form and the same options. They
differ in their shape:

| Command | Shape |
|---|---|
| `\node`, `\process`, `\entity` | `rectangle` |
| `\start`, `\finish` | `stadium` |
| `\decision`, `\relationship` | `diamond` |
| `\inputoutput` | `parallelogram` |
| `\subroutine` | `rectangle`, with a bar inside each end |
| `\state` | `circle` |
| `\attribute` | `ellipse` |

### Where a thing stands

The first thing stands at the origin. Each other follows the one before it in the `direction:` of the drawing, unless an
option says where:

| Option | What it is |
|---|---|
| `above:` `below:` `left:` `right:` | the thing, or the point, that this one is beside: `below:lamp` |
| `gap:` | how far from it, border to border; the `gap:` of the drawing where it is left out |
| `at:` | a point for the middle: `at:(120,40)` |

A thing takes one place. `gap:` goes with a side, and not with `at:`.

### How a thing looks

| Option | What it is | Default |
|---|---|---|
| `shape:` | `rectangle`, `rounded`, `stadium`, `circle`, `ellipse`, `diamond`, `parallelogram` or `hexagon` | that of the command |
| `width:`, `height:` | a size of its own, never less than the words need | that of the largest of its shape |
| `fill:` | the color inside | `diagramfill` |
| `color:` | the ink of the border | `diagramcolor` |
| `rule:` | the thickness of the border | `diagramrule` |
| `line:` | `solid`, `dashed` or `dotted` | `solid` |
| `double:` | `on` draws a second border inside the first | `off` |

```texish
\diagram gap:3em {
  \node shape:rounded {in}{Input}
  \node fill:lightyellow {work}{Filter\\and count}
  \node shape:hexagon {out}{Output}
  \node below:work line:dashed {log}{Log}
  \arrow{in work out}
  \link line:dotted {work log}
}
```

## Arrows and links

```text
\arrow [label] options {a b}
\link  [label] options {a b}
```

`\arrow` draws a line from the border of `a` to that of `b`, with a head at `b`. `\link` draws the same without a head. With
more than two ends, `{a b c d}`, each is joined to the next; such a line takes no label. `{a a}` is a loop from a thing to
itself.

An end is the name of a thing, a place on its border such as `a.right`, or any point: `(100,20)`, or `{(a.right 24)}`, which
is 24 points out from the right side of `a`. A point with a space in it stands in braces.

| Option | What it is | Default |
|---|---|---|
| `route:` | the way: `straight`; `hv`, across and then up or down; `vh`; `hvh` or `vhv`; or `curve` | `straight` |
| `radius:` | round corners of this radius for a route with corners | none |
| `turn:` | where the middle part of `hvh` and `vhv` is, as a fraction of the way | halfway |
| `bend:` | a curve that leaves so many degrees to its left | none |
| `shift:` | a line that lies so far to its left | none |
| `loop:` | the side that a loop is on: `above`, `below`, `left` or `right` | `above` |
| `reach:` | the height of a loop | `diagramloopheight` |
| `heads:` | `end`, `start` or `both`; for `\arrow` only | `end` |
| `at:` | where the label is, as a fraction of the way | the middle |
| `side:` | the side of the label: `above`, `below`, `left`, `right`, or `on` the line | found by itself |
| `name:` | a name for the line; `(back.mid)` is then its middle | none |
| `color:`, `rule:`, `line:` | as for a thing | as for a thing |

Two lines between the same things, one each way, are drawn apart with `bend:` or `shift:` on both:

```texish
\diagram gap:6em {
  \node{a}{Ash}
  \node{b}{Birch}
  \arrow bend:20 [ask]{a b}
  \arrow bend:20 [answer]{b a}
  \arrow loop:above [wait]{b b}
}
```

## Automata

```text
\state accepting:off start:side options {name}{words}
```

`accepting:on` gives the state a second border. `start:left` draws the short arrow that says where the automaton starts, at
that side. All other options are those of a thing.

```texish
\automaton {
  \state start:left {even}{$q_0$}
  \state accepting:on {odd}{$q_1$}
  \arrow bend:20 [1]{even odd}
  \arrow bend:20 [1]{odd even}
  \arrow [0]{even even}
  \arrow [0]{odd odd}
}
```

## Entity-relationship diagrams

```text
\entity       weak:off options {name}{words}
\relationship weak:off options {name}{words}
\attribute    kind:plain options {name}{words}
\link         [label] total:off options {a b}
```

`weak:on` draws a weak entity, or the relationship that identifies one, with two borders. `kind:` of an attribute is
`plain`; `key`, underlined; `multivalued`, with two borders; or `derived`, with a dashed one. `total:on` draws a link of two
lines, for an entity each of which takes part in the relationship. The label of a link is the number: `1`, `n`.

```texish
\entitydiagram {
  \entity{station}{Station}
  \relationship{sells}{sells}
  \entity{ticket}{Ticket}
  \attribute kind:key above:station gap:2em {name}{name}
  \link[1]{station sells}
  \link[n] total:on {sells ticket}
  \link{station name}
}
```

## Drawing among the things

Whatever a `\picture` has can stand in a diagram. `(lamp.below)` is a point of the thing named `lamp`:

```texish
\diagram {
  \node{a}{Engine}
  \node{b}{Coach}
  \link{a b}
  \line{\padd{(a.below-left)}{(0,-8)} \padd{(b.below-right)}{(0,-8)}}
}
```

## Settings

Set them after `\use{diagram}`: a word or a color with `\set`, a length in `em` or a style with `\def`.

| Name | What it is | Default |
|---|---|---|
| `diagramstyle` | style of the words in things | `drawingstyle` |
| `diagramlabelstyle` | style of the labels of arrows and links | `drawinglabelstyle` |
| `diagramcolor` | the ink of borders and lines | `drawingcolor` |
| `diagramfill` | the color inside; `\thepagecolor` for that of the page | `drawingfill` |
| `diagramrule` | the thickness of borders and lines | `drawingrule` |
| `diagramgap` | the distance from border to border | `drawinggap` |
| `diagrampad` | the room between the words and the border | `drawingpad` |
| `diagramwidth` | the least width of a thing; a circle goes by the height alone | `4em` |
| `diagramheight` | the least height | `2.4em` |
| `diagramradius` | the radius of the corners of a `rounded` thing | `0.6em` |
| `diagramdoublegap` | the distance between the two lines of what is double | `0.3em` |
| `diagramlabelsep` | the distance from a line to its label | `0.4em` |
| `diagramloopheight` | the height of an arrow from a thing to itself | `1.8em` |
| `diagramhead` | the arrowhead: `stealth`, `triangle`, `bar` or `dot` | `stealth` |
| `diagramheadsize` | its length | `0.7em` |
| `flowchartbarsep` | the distance of the bars of a subroutine from its ends | `0.6em` |
| `stategap` | `diagramgap` in an automaton | `5em` |
| `statestartsize` | the length of the arrow that `start:` draws | `2.4em` |
| `entitygap` | `diagramgap` in an entity diagram | `3.5em` |

## Messages

A name that nothing has yet. Things are written before the arrows that use them:

```texish error
\diagram{\node{a}{Ash} \arrow{a b} \node{b}{Birch}}
```

```text
\arrow: 'b' names nothing so far; there are a (line 1, column 24):
```

Two straight lines between the same things lie on each other. Give both a `bend:`:

```texish error
\diagram{\node{a}{Ash} \node{b}{Birch} \arrow{a b} \arrow{b a}}
```

```text
\arrow: there is a line between 'b' and 'a' already, and this lies on it; bend:20 on both parts them (line 1, column 52):
```

A label is wider than the line it stands beside. Make the `gap:` of the drawing larger, break the label with `\\`, or put it
on a longer line:

```texish error
\diagram{\node{a}{Ash} \node{b}{Birch} \arrow[four trains a day]{a b}}
```

```text
\arrow: the label 'four trains a day' is 62pt wide, and there are 25pt between 'a' and 'b'; a larger gap: makes room (line 1, column 40):
```

A thing lies over another, most often because two were placed beside the same one:

```texish error
\diagram{\node{a}{Ash} \node{b}{Birch} \node right:a {c}{Cedar}}
```

```text
\node: 'c' lies over 'b' (line 1, column 40):
```

## What it does not do

It does not find places for the things by itself: each stands after the one before it or where its options say. A line goes
straight, or by its `route:`, and does not look for a way around what is between its ends.

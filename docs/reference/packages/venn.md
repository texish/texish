# venn

The package `venn` draws Venn diagrams: one, two or three sets as circles that overlap, with regions shaded by an expression,
and words, numbers and crosses in them.

```text
\use{venn}
```

## Example

```texish
\use{venn}

\venn {\shade{A and B}}

\venn sets:{singers actors dancers} {
  \shade{actors and not dancers}
  \mark{singers and actors and dancers}{Jo}
}
```

The first diagram has two circles, with *A* and *B* over them, and the lens that they share is shaded. The second has three: singers
at the top left, actors at the top right and dancers below. The part of the actors that is outside the dancers is shaded, and Jo
stands in the middle, where all three meet.

## \venn

```text
\venn sets:{A B} labels:{…} universe:auto colors:{…} radius:4.5em overlap:0.4 scale:1 {…}
```

Draws a diagram, as large as what is in it. `\shade`, `\mark` and `\cross` exist only in its braces, in any order, and whatever a
`\picture` has may stand there too.

| Option | What it is | Default |
|---|---|---|
| `sets:` | the names of one, two or three sets, each one word of letters and digits. The first is at the top left, the second at the top right, the third below | `{A B}` |
| `labels:` | what is printed for them; one of several words stands in braces | the names, one letter as in a formula |
| `universe:` | a frame around the circles: `on`, `off`, or its name, which is printed in the corner. `auto` draws one when something outside the circles is shaded or marked | `auto` |
| `colors:` | a color for each circle; where circles overlap, the colors mix | none |
| `radius:` | the radius of a circle, a length or a number of points | `vennradius` |
| `overlap:` | the part of a circle's width that lies in the next one, between 0 and 1. With three sets it is more than 0.134, for with less no region is in all three | `vennoverlap` |
| `scale:` | the size of the whole, type and all | `1` |

A diagram is centered by `\centering` or `center`, in a figure as on the page.

```texish
\venn sets:{even prime} labels:{{Even numbers} {Prime numbers}} universe:{Natural numbers} {
  \mark{even and prime}{2}
  \mark{even and not prime}{4, 6, 8 \\ 10, 12, …}
  \mark{prime and not even}{3, 5, 7 \\ 11, 13, …}
  \mark{not (even or prime)}{1, 9, 15, …}
}
```

## Expressions

An expression says which regions are meant. It has the names of the sets, `and`, `or`, `not` and parentheses. `not` binds closer than
`and`, and `and` closer than `or`.

| Expression | In set theory |
|---|---|
| `A or B` | $A \cup B$, the union |
| `A and B` | $A \cap B$, the intersection |
| `A and not B` | $A \setminus B$, the difference |
| `not A` | $A^c$, the complement |
| `A and not B or B and not A` | $A \mathbin{\triangle} B$, in one of the two |

A set that is not named is left open: with three sets, `A and B` has two regions, one inside *C* and one outside it. `only:on` before
the expression leaves out all sets that it does not name, so `only:on {A and B}` is `A and B and not C`.

## \shade

```text
\shade color:auto pattern:solid angle:45 opacity:1 only:off {expression}
```

Shades all regions in which the expression holds, as one area under the lines. There may be several shadings, and a later one lies over
an earlier one.

| Option | What it is | Default |
|---|---|---|
| `color:` | the color of the area, or that of the lines or dots | `vennfill`, or `vennhatchcolor` |
| `pattern:` | `solid`, `lines`, `cross` or `dots` | `vennpattern` |
| `angle:` | how the pattern is turned, in degrees | `45` |
| `opacity:` | from 0, clear, to 1 | `1` |
| `only:` | `on` leaves out the sets that are not named | `off` |

```texish
\venn sets:{A B C} {
  \shade{A and (B or C)}
  \shade pattern:lines {C and not A}
}
```

## \mark

```text
\mark only:off {expression}{words}
```

Sets words, a number or a list in the middle of the region in which the expression holds; `\\` begins a new line. Patterns leave room
around them. Where the expression holds in two regions side by side, the words stand on the line between them. That it holds in more is
an error.

```texish
\venn sets:{A B C} universe:U {
  \mark{A and B and C}{2}
  \mark only:on {A and B}{4}
  \mark only:on {A and C}{5}
  \mark only:on {B and C}{6}
  \mark only:on {A}{7}
  \mark only:on {B}{8}
  \mark only:on {C}{9}
  \mark{not (A or B or C)}{11}
}
```

## \cross

```text
\cross only:off {expression}
```

Draws a cross in the place where `\mark` sets words. In logic it says that something is there.

## Checking a syllogism

Two signs are enough. **Shading says that a region is empty**, and **a cross says that something is in it**. A region without either is one
that we know nothing about.

*All actors dance. Some singers are actors. So some singers dance.* Is that right?

1. Draw a circle for each of the three: singers, actors, dancers.
2. "All actors dance" says that there is no actor who does not dance. So shade the actors outside the dancers. Begin with such
   a premise, one about all or none.
3. "Some singers are actors" says that somebody is in both of these circles. They share two regions, and one of them is
   shaded, so empty. The cross goes into the other.
4. Now look for the conclusion, and draw nothing more. It says that somebody is a singer and dances. There is a cross
   where these two circles overlap, so it follows.

```texish
\venn sets:{singers actors dancers} {
  \shade{actors and not dancers}
  \cross{singers and actors and dancers}
}
```

*Some singers are actors. Some actors dance. So some singers dance.* Here nothing is shaded. The first premise does not say whether the
singer who acts also dances, so its cross stands on the line between the two regions that are left open. So does
that of the second, on the line of the singers. For the conclusion there would have to be a cross that is surely among singers and
dancers. Both may be outside, so it does not follow.

```texish
\venn sets:{singers actors dancers} {
  \cross{singers and actors}
  \cross{actors and dancers}
}
```

## Settings

Set a number, a word or a color with `\set`, a length in `em` or a style with `\def`, after `\use{venn}`.

| Name | What it is | Default |
|---|---|---|
| `vennradius` | the radius of a circle | `4.5em` |
| `vennoverlap` | the part of a circle's width that lies in the next one | `0.4` |
| `venncolor` | the ink of circles, frame and crosses | `drawingcolor` |
| `vennrule` | the thickness of their lines | `drawingrule` |
| `vennfill` | the color of a solid shading; `auto` is a light blue that suits the page | `auto` |
| `vennpattern` | how `\shade` shades: `solid`, `lines`, `cross` or `dots` | `solid` |
| `vennhatchcolor` | the color of lines and dots; `auto` is between the ink and the page | `auto` |
| `vennhatchrule` | the thickness of these lines; dots are twice as wide | `0.5pt` |
| `vennhatchgap` | from line to line, or from dot to dot | `0.4em` |
| `venncolors` | a color for each circle, where `colors:` gives none | none |
| `vennopacity` | how strong the colors of the circles are, from 0 to 1 | `0.3` |
| `vennlabelsep` | from a circle to its name | `0.4em` |
| `vennpad` | from the circles and their names to the frame | `drawingpad` |
| `vennmarksep` | the room around a mark in a pattern or on a line | `0.2em` |
| `venncrosssize` | how wide and high a cross is | `0.55em` |
| `vennlabelstyle` | style of the names of the sets and of the universe | `drawingstyle` |
| `vennmarkstyle` | style of the words of `\mark` | `drawinglabelstyle` |

```texish
\set vennfill {lemonchiffon}
\set vennoverlap {0.5}
\def vennlabelstyle {\fontsize{0.9em}\bfseries}
\venn labels:{Tea Milk} {\shade{A and B}}
```

## Messages

An expression has a name that is no set:

```texish error
\venn {\shade{A and D}}
```

```text
\shade: 'D' is no set; there are A, B, and an expression joins them by and, or, not and parentheses (line 1, column 8):
```

A mark has more than two regions to stand in. Name the other sets too, or write `only:on`:

```texish error
\venn sets:{A B C} {\mark{A}{7}}
```

```text
\mark: 'A' holds in 4 regions; a mark stands in one, or on the line between two (line 1, column 21):
```

The words of a mark are too wide. Break them with `\\`, or make the circles larger:

```texish error
\venn {\mark{A and B}{everybody else}}
```

```text
\mark: the words are larger than the region where 'A and B' holds; radius: makes room (line 1, column 8):
```

## What it does not do

The circles are all of one size, and say nothing about how many elements a set has. Each two of them overlap: that sets have nothing in
common, or that one is within another, is shown by shading the regions that are empty.

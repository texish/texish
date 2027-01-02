# Boxes

A box is set by itself and then stands in the text, or on the page, as one thing: no line and no page ends inside. Frames,
content that is turned or scaled, and measuring are here too. Text that flows around a box is under
[pages](pages.md#text-that-flows-around-a-figure).

## Making a box

| Command | What it does |
|---|---|
| `\mbox{…}` | words on one line, as a part of the text around |
| `\makebox[60pt][r]{…}` | the same in a width; the content is in the middle, at the left with `l`, at the right with `r`, or spread with `s` |
| `\parbox{120pt}{…}` | paragraphs in a width, in the line. `\parbox[t][80pt][b]{…}{…}`: its first line on the line of the text (`t`), its last (`b`) or its middle (`c`, without this); its height; and where the content stands in that. By name they are `pos`, `height` and `inner`, `\parbox[height=80pt]{…}{…}` |
| `\beginminipage[t]{120pt}` … `\endminipage` | the same for an environment, as `minipage` of [`document`](packages/document.md) is |
| `\onbaseline{…}` | in a minipage: content whose line the minipage stands by, whatever its place. It is the first line, or the last where nothing in the minipage is above it. So the captions of pictures side by side are level |
| `\shortstack[l]{a \\ b}` | short lines one under another, in the middle, or at the side named |
| `\hbox{…}` | content side by side. Between paragraphs it is a line of its own |
| `\vbox{…}` | paragraphs and boxes one under another, standing on the last line |
| `\vtop{…}` | the same, hanging from the first line |
| `\vcenter{…}` | in a formula: the same, about the height of a minus sign |

`\mbox`, `\makebox`, `\hbox` and the frames below are boxes of one line. An empty line in one is a space, and `\par` nothing; between two
things in the box both are warned of, as `\\` is. For several paragraphs take `\parbox` or `\vbox`, and for short lines `\shortstack`.

`\hbox`, `\vbox` and `\vtop` take a size in brackets, `\hbox[to=3cm]{…}`, or by how much they are larger than their own, `\vbox[spread=6pt]{…}`. LaTeX's `\hbox to 3cm{…}` is not
there. An `\hbox` also has the options `within`, a width beyond which there is a warning, `order=line`, which has the first thing at the right in a text that is read from there, and
`inmargins`, which has it begin between paragraphs where the lines of the text do, in a quotation too, and not at the edge of the page. With
`reported` there is no warning where the box is wider than the text: it is for a macro that has given a better one itself.

```texish
\hbox[to=\hsize]{left\hfil middle\hfil right}

A \parbox{90pt}{\noindent box of two or three short lines} in the text, and \makebox[80pt][r]{right} after it.
```

A box has the size it is given, whatever is in it. What is wider than its box stands out of it at the right, or below where it is
higher than a `\vbox` or a `\vtop`, over what comes after, and there is a warning. `\hss` at the side where that is wanted, or `\vss`
in a `\vbox`, keeps it quiet. An `\hbox` with nothing in it that stretches, or whose spaces are looser than `hbadness` allows, is warned of too: `\hfil` at the end fills it.

The size of a `\vbox` is its height, and the depth of its last line is below that. That of a `\vtop` is counted so too, from its top to its last line.

`\makebox` has that glue at the side that is open, so its content stands out at the right with `l`, at the left with `r`, and at both sides
without a letter, and nothing is said: `\makebox[0pt][l]{…}` lays something over what follows. With `s` there is a warning where the
content is too wide, and where its spaces are looser than `hbadness` allows. The height of a `\parbox` or a minipage works in the same way, and is that of the whole,
its depth too, so that two of one height are as high as each other.

## Moving a box

| Command | What it does |
|---|---|
| `\raisebox{3pt}{…}` | content higher, or lower for a negative length; the line makes room for it |
| `\raise 3pt \hbox{…}` `\lower 3pt \hbox{…}` | the box is drawn higher or lower, in the room it had |
| `\phantom{…}` | the room of the content, and nothing in it; `\hphantom{…}` its width alone, `\vphantom{…}` its height |
| `\smash{…}` | the content, and no height; `\smash[t]{…}` without what is above the line, `\smash[b]{…}` without what is below it |

## Content that is seen and not copied

`\nocopy{…}` sets content, in one piece as `\mbox` does, that is not in the text of the PDF: who copies the text, searches it or has
it read aloud does not meet it. It is for marks that are beside the text and no part of it, as the numbers of verses or of the lines
of a program. What is on both sides is read as if it were not there, so that a word with a mark in it is found as one word. Between the signs of a formula a reader may see a space there.

```texish
\nocopy{\textsuperscript{16}}The light turns\nocopy{\textsuperscript{17}} twice in the syl\nocopy{·}la\nocopy{·}ble of a wave.
```

It stands wherever a box does, in an `\hbox`, a table and a note in the margin. In a title it is set, and is not in the outline of the PDF. Its letters are
drawn as shapes, some 600 bytes for each, since some readers copy whatever is a letter in the file.

## Frames and colored boxes

| Command | What it does |
|---|---|
| `\fbox{…}` | a frame around words on one line |
| `\framebox[60pt][r]{…}` | the same in a width, that of the frame; the content is placed as by `\makebox`, and warned of where it is too wide |
| `\colorbox{lightblue}{…}` | a color behind them |
| `\fcolorbox{navy}{lightblue}{…}` | a frame and a color |

`fboxrule` is how thick the frame is, 0.4pt, and `fboxsep` the room inside it, 3pt. `\colorbox[opacity=0.5]{…}{…}` has an opacity. Boxes with a
title, over several pages, are in [the package `box`](https://github.com/texish/box/blob/v1.1.0/README.md).

```texish
\set fboxsep {5pt}
\fbox{four beats} and \fcolorbox{navy}{aliceblue}{four more}
```

## Turning and scaling

| Command | What it does |
|---|---|
| `\rotatebox{90}{…}` | turned, in degrees counter-clockwise |
| `\scalebox{1.5}{…}` | larger or smaller; `\scalebox{2}[1]{…}` across and up by themselves |
| `\resizebox{120pt}{!}{…}` | to a width and a height; `!` for one keeps the proportions |
| `\reflectbox{…}` | as in a mirror |

`\fadebox[opacity=0.5]{…}` sets words faded. `toward=right` lets them grow clear to that side, `left`, `up` or `down`: from opaque, from
the one number of `opacity` where it is given, or through all the numbers of `opacity={1 0.8 0}`. `blend` mixes them with
what is under them, in one of the [ways](drawing.md#groups-and-fading) of a drawing.

## Keeping a box

A box may be kept under a name, measured, and set later. The name is a word without
braces. A stop or a comma straight after it is of the text:

| Command | What it does |
|---|---|
| `\setbox name \hbox{…}` | builds a box now and keeps it. With `\global` before it, beyond the group |
| `\copy name` | sets it, and it is kept |
| `\box name` | sets it, and the name is empty again |
| `\unhbox name` `\unvbox name` | sets what is in it without the box, [in a paragraph](#what-was-in-a-box) or down the page, and empties the name |
| `\wd name` `\ht name` `\dp name` | its width, its height above the line, and its depth below it; `wd("name")` in an expression |
| `\isvoid name` | whether there is no box of the name |
| `\vsplit name [to=100pt]` | cuts so much from the top of it, as at the end of a page. Where even the first line is higher, that is the piece. A figure at a margin in it counts as far down as it reaches: where it has no room the cut is above it, and if there is no place above it, the piece is as high as the figure. `minlines=2` is the fewest lines on either side, and `room=200pt` what the piece and its footnotes may take of the page together |
| `\noteroom name` `\noteheight name` | how high the footnotes in it are at the foot of this page, below those that are there, and of a page that has no others. `\noteheight` is the same everywhere; `\noteroom` is asked between paragraphs, and is 0pt in a paragraph or a box, which is on no page yet |
| `\beginvbox name` … `\endvbox` | keeps what stands between them, for an environment. What is opened between them, a brace or another such pair, is closed between them |
| `\boxparts name` | what is in it, as a list of maps for a macro to look at. Each has `kind`, `x`, `y`, `width`, `height`, `depth`, and more by its kind |

A name is a letter, and after it letters, digits and `_` between them, `sign_2`. It ends where they do, so the period in
`\lower 5pt \box sign.` is the text's, and so is the `_` in `\box sign_`. In a formula a `_` after the name of a box begins a
subscript. That holds for every command that takes a name, a hook's too.

Boxes share their names with variables, macros and the commands and settings of texish. A box can be built under the name of
another box, which it replaces, but not under one that means anything else: `\setbox hsize \hbox{…}` is an error, and so is
`\setbox b \hbox{…}`, for `\b` is an accent.

```texish
\setbox sign \hbox{Four beats}
The sign is \the{wd("sign")} wide: \copy sign. Twice: \box sign.
```

### What was in a box

`\unhbox name` sets what a kept `\hbox` was made of as if it had been typed there. A line may end at its spaces, which stretch and shrink
with those of the line, and words are divided; the fonts, colors, links and footnotes are those of the box:

```texish
\setbox bells \hbox{Ash rings the \textbf{seven bells} of the harbor, and Birch answers}
All of it is \the{wd("bells")} long. \parbox{120pt}{\unhbox bells.}
```

`\unvbox name` does it for a `\vbox`: a page may end between its lines, and its spaces stretch with the page. A box in the box stays whole.

## Measuring

These give a value, and set nothing of their content. In the text they print it; in an expression they are functions too,
`isoneline("Harbor")` and `inkleft(0pt, 10pt, "L")`:

| Command | What it gives |
|---|---|
| `\widthof{…}` | how wide the content is on one line |
| `\isoneline{…}` | whether it fits on one line of the page |
| `\inkleft{low}{high}{…}` `\inkright{low}{high}{…}` | where what is drawn between two heights begins and ends |
| `\rehearse{…}{value}` | what the value would be after the content was set |

`\rehearse` sets its content and works the value out while all is as the content has left it: what it sets with `\set`, `\keep` or
`\global\set`, its macros and its counters. Then everything is as it was before, the labels, notes, marks and random numbers in it too, and
nothing in it is warned of. In an expression it is `rehearse("…", value)`.

`\letafter{…}\new\old` rehearses its content too, and gives `\new` the meaning that the macro `\old` has after it: what a style would make of `\old`, without the style having done anything.

```texish
\set n {0}
\set r = {rehearse("\set n {5}", n)}
\r{} in the rehearsal, and \n{} after it.
```

`\whereused{…}` keeps content as it is written until it is used, for a macro whose size goes by the font around it, as a logo.

## Steps

For slides: `\stepmark[from=2, to=3]` says that what comes after it in the box is seen only at those steps, and `\atstep{2}{…}` sets
content as it is seen at one. The package [`slides`](https://github.com/texish/slides/blob/v1.1.0/README.md) makes its steps of these.

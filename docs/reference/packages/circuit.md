# circuit

The package `circuit` draws schematics of electronics, and the gates of digital circuits.

```text
\use{circuit}
```

## Example

```texish
\use{circuit}

\circuit {
  \coordinate{top}{(0,100)}  \coordinate{tap}{(0,50)}  \coordinate{bottom}{(0,0)}
  \supply [4.5 V]{top}       \ground{bottom}
  \resistor [$R_1$ 30 kΩ]{top tap}
  \thermistor [$R_T$]{tap bottom}
  \comparator top:plus right:tap gap:60 pin:plus {K}{}
  \wire{tap K.plus}          \junction{tap}
  \terminal side:right [cold]{K.out}
}
```

A resistor and a thermistor stand one above the other between a supply and the ground. A wire goes from the point between
them, which has a dot, to the plus input of a comparator. The output of the comparator ends in a ring with the word "cold".

## \circuit

```text
\circuit scale:1 direction:right {…}
```

Draws a circuit. The commands below exist only in its braces, and whatever a `\picture` has may stand there too, such as
`\coordinate{name}{(x,y)}`, which gives a point a name. `scale:` is the size of the whole, type and all. `direction:` is
where a placed part without a place of its own stands from the one before it: `right`, `below`, `left` or `above`.

There are two kinds of parts. Those with two ends are drawn between two points. Those with more pins are placed.

## Ends

Wires and parts with two ends take a list of ends. An end is one of these:

| Written | What it is |
|---|---|
| `tap` | a point that `\coordinate` has named |
| `K.plus` | a pin of a part |
| `(0,50)` | a point |
| `(K.above 24)` | the point 24 points out from a border of a part |

## Parts with two ends

```text
\resistor [label] options {a b}
```

The sign is in the middle of the line from `a` to `b`, with leads to both, and turns with the line. With three ends or more
there is a part between each and the next, and no label. All these commands have the same form.

| Command | What it is | `kind:` |
|---|---|---|
| `\resistor` | a resistor | `fixed`, `variable` |
| `\thermistor` | a resistor that depends on heat | |
| `\photoresistor` | a resistor that light falls on | |
| `\potentiometer` | a resistor with a third end, the wiper: `{a b wiper}` | |
| `\capacitor` | a capacitor | `plain`, `polarized` |
| `\inductor` | a coil | |
| `\fuse`, `\lamp` | a fuse, a lamp | |
| `\switch`, `\pushbutton` | a switch, drawn open, and one that is closed while it is pressed | |
| `\loudspeaker` | a loudspeaker | |
| `\buzzer` | a buzzer | `plain`, `polarized` |
| `\battery` | a battery | |
| `\source` | a source of voltage or current | `voltage`, `current`, `alternating` |
| `\ammeter`, `\voltmeter`, `\ohmmeter` | meters | |
| `\diode` | a diode | `plain`, `zener`, `light`, `photo` |

The first kind is the default.

**The order of the ends matters.** Current goes through a part from its first end to its second. The first end of a diode is
its anode, and that of a polarized capacitor or buzzer has the plus. In a battery and a source the plus is at the second.

| Option | What it is | Default |
|---|---|---|
| `[label]` | words beside the sign | none |
| `side:` | where they are: `above`, `below`, `left` or `right` | over a level part, right of an upright one |
| `kind:` | see above | the first kind |
| `color:` | the ink of the part and its label | `circuitcolor` |

```texish
\circuit {
  \coordinate{a}{(0,0)} \coordinate{b}{(0,70)} \coordinate{c}{(80,70)} \coordinate{d}{(160,70)} \coordinate{e}{(160,0)}
  \battery [9 V] side:left {a b}
  \switch [S]{b c}
  \resistor [470 Ω]{c d}
  \diode kind:light [D]{d e}
  \wire{e a}
}
```

## Wires and what stands at one end

### \wire

```text
\wire [label] options {a b c}
```

Draws a line through all the ends.

| Option | What it is | Default |
|---|---|---|
| `route:` | `straight`; by its parts across and up or down `hv`, `vh`, `hvh` or `vhv` | `straight` |
| `turn:` | where the middle part of `hvh` and `vhv` is, as a fraction of the way | `0.5` |
| `line:` | `solid`, `dashed` or `dotted` | `solid` |
| `rule:` | the thickness | `circuitrule` |
| `color:` | the ink | `circuitcolor` |
| `at:` | where the label is, as a fraction of the whole | the middle of the longest straight part |
| `side:` | the side of the label | found by itself |

### \junction, \terminal, \ground, \supply

```text
\junction{a}
\terminal [label] side:left {a}
\ground{a}
\supply [label]{a}
```

`\junction` is the dot where wires are joined. `\terminal` is a ring where the circuit goes on elsewhere; its label is at
`side:`, `left` where nothing is said. `\ground` hangs below its end and `\supply` stands on it. All four take `color:`, and
may have several ends, but then no label.

## Parts that are placed

```text
\transistor options {name}{words}
```

The name is one word. The pins are then points, `Q1.base`, and so is the border, `Q1.above`. The words are printed at the
part, and may be empty.

All placed parts take these options:

| Option | What it is | Default |
|---|---|---|
| `at:` | a point for the middle: `at:(190,60)` | |
| `above:` `below:` `left:` `right:` | the part or the point that this one is beside | after the part before it, in the `direction:` |
| `gap:` | how far from it | `circuitgap` |
| `pin:` | the pin that stands on the point, or level with it, in place of the middle | the middle |
| `color:` | the ink | `circuitcolor` |

| Command | Pins | Own options |
|---|---|---|
| `\transistor` | `base`, `collector`, `emitter`, or `gate`, `drain`, `source` | `kind:npn`, `pnp`, `nmos` or `pmos`; `mirror:on` has the base at the right |
| `\amplifier`, `\comparator` | `minus`, `plus`, `out` | `top:plus` has the plus above the minus |
| `\chip` | those that it is given | `leftpins:{…}` and `rightpins:{…}`, from the top down |
| `\andgate` `\nandgate` `\orgate` `\norgate` `\xorgate` `\xnorgate` | `in1`, `in2`, … from the top down, `out` | `inputs:2`, from 2 to 32 |
| `\notgate`, `\buffergate` | `in`, `out` | |

The collector of an npn and the drain of an nmos are on top, and so are the emitter of a pnp and the source of a pmos. The
supply of an amplifier is connected at `U1.above` and `U1.below`.

```texish
\circuit {
  \transistor at:(114,60) {Q1}{$Q_1$}
  \lamp{(120,130) Q1.collector}
  \supply [12 V]{(120,130)}
  \resistor [10 kΩ]{(30,60) Q1.base}
  \terminal [in]{(30,60)}
  \ground{Q1.emitter}
}
\qquad
\circuit {
  \chip leftpins:{GND TRIG OUT RESET} rightpins:{VCC DISCH THRES CTRL} {U1}{NE555}
}
```

### Gates

This is a half adder. The sum is the XOR of the two inputs, and the carry their AND:

```texish
\circuit {
  \xorgate at:(140,75) {X}{}
  \andgate below:X gap:20 {N}{}
  \terminal [$A$]{(30,80)}
  \terminal [$B$]{(30,60)}
  \wire{(30,80) X.in1}
  \wire{(30,60) (80,60) (80,70) X.in2}
  \wire route:vh {(60,80) N.in1}
  \wire route:vh {(80,60) N.in2}
  \junction{(60,80) (80,60)}
  \wire{X.out (X.right 25)}
  \terminal side:right [sum]{(X.right 25)}
  \wire{N.out (N.right 25)}
  \terminal side:right [carry]{(N.right 25)}
}
```

## The two sets of signs

The signs are those of ANSI and IEEE 315. `\set circuitstandard {iec}` gives those of IEC 60617: a resistor is a rectangle,
and a gate a rectangle with a sign in it.

```texish
\set circuitstandard {iec}
\circuit {
  \resistor [$R$]{(0,0) (70,0)}
  \inductor [$L$]{(70,0) (140,0)}
  \orgate at:(200,0) {G}{}
}
```

## Settings

Set a word or a color with `\set`, a length in `em` or a style with `\def`, after `\use{circuit}`.

| Name | What it is | Default |
|---|---|---|
| `circuitstandard` | the signs: `ansi` or `iec` | `ansi` |
| `circuitcolor` | the ink of signs and wires | `drawingcolor` |
| `circuitrule` | the thickness of their lines | `drawingrule` |
| `circuitgap` | from the border of one placed part to that of the next | `drawinggap` |
| `circuitlabelstyle` | style of the labels | `drawinglabelstyle` |
| `circuitsignstyle` | style of the letter in a meter, and of the sign in a gate of IEC | `drawingstyle` |
| `circuitpinstyle` | style of the names of the pins of a chip | `\fontsize{0.7em}` |
| `circuitlabelsep` | from a sign to its label | `0.4em` |
| `circuitpartheight` | how high a resistor and a diode are | `1.2em` |
| `circuitresistorwidth` | how long a resistor is, without its leads | `2.8em` |
| `circuitinductorwidth` | how long a coil is | `2.8em` |
| `circuitdiodewidth` | how long a diode is | `1em` |
| `circuitfusewidth` | how long a fuse is | `2em` |
| `circuitswitchwidth` | how long a switch is | `2.2em` |
| `circuitplategap` | between the plates of a capacitor | `0.5em` |
| `circuitplateheight` | how high those are, and the long ones of a battery | `1.8em` |
| `circuitcirclesize` | the diameter of a source, a meter and a lamp | `2em` |
| `circuitjunctionsize` | the diameter of the dot of a junction | `0.36em` |
| `circuitterminalsize` | the diameter of the ring of a terminal | `0.44em` |
| `\circuitterminalfill` | the color inside that ring, which is that of what the drawing stands on | the page's |
| `circuitenvelope` | `on` or `off`: the circle around a transistor | `on` |
| `circuitpingap` | from pin to pin of a chip | `1.4em` |
| `circuitpinwidth` | how long the pins of a chip are | `1em` |
| `gatewidth` | how long the body of a gate is; it is no lower than that | `3em` |
| `gateinputgap` | from input to input | `1em` |
| `gateleadwidth` | how long the leads of a gate are | `0.8em` |
| `gatebubblesize` | the diameter of the bubble of a negated output | `0.5em` |

## Messages

At its end a circuit is looked over. Wires that meet, three or more, without a dot are a warning, since a reader cannot tell
whether they are joined. Write `\junction`:

```texish error
\circuit {
  \coordinate{m}{(60,0)}
  \wire{(0,0) m (120,0)}
  \resistor{m (60,-60)}
}
```

```text
\circuit: wires meet at (60, 0) without a \junction (line 5, column 1):
```

Two things overlap, most often a label and a part. Use `side:`, or move one of them:

```texish error
\circuit {
  \resistor [$R_1$]{(0,0) (60,0)}
  \resistor{(0,20) (60,20)}
}
```

```text
\circuit: the label of \resistor at (30, 0) and \resistor at (30, 20) overlap (line 4, column 1):
```

A pin that the part does not have, here because the pins of a gate are `in1` and `in2`:

```texish error
\circuit {
  \andgate{G}{}
  \wire{(-60,0) G.a}
}
```

```text
\wire: 'G' has no pin 'a'; it has in1, in2, out (line 3, column 3):
```

A part with several pins used as an end:

```texish error
\circuit {
  \transistor{Q1}{}
  \wire{(-60,0) Q1}
}
```

```text
\wire: 'Q1' has several pins; one is meant by Q1.base, Q1.collector, Q1.emitter (line 3, column 3):
```

## What it does not do

It does not calculate: it knows no voltages, and a value is only a label. It does not lead wires around parts by itself.
Slanted parts and wires are not looked at for overlaps.

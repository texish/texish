# chemistry

The package `chemistry` sets chemical formulas and reactions, and draws molecules.

```text
\use{chemistry}
```

## Example

```texish
\use{document}
\use{chemistry}

Methane burns, \ce{CH4 + 2 O2 ->[heat] CO2 + 2 H2O}, and propane is \structure{CH3-CH2-CH3}.

\begin{center}
\molecule {
  \atom{C}{H2C}
  \atom{O}{O}
  \bond kind:double {C O}
}
\end{center}
```

The reaction stands in the line with its numbers lowered and "heat" over its arrow. The chain of propane is drawn with lines
for its bonds. Below it, in the middle, is H₂C joined to O by a double bond.

The environments `center` and `align*` are those of the package `document`. The commands of `chemistry` need no other package.

## \ce

```text
\ce balance:on {formula or reaction}
```

Sets a formula or a reaction, in the text and in a formula of mathematics alike. It is written as chemists type it:

| Written | What it is |
|---|---|
| `H2O`, `Ca(OH)2` | a number after a letter or a bracket is a count |
| `2 H2O`, `1/2 O2` | a number at the start says how many |
| `SO4^2-`, `Na+` | a charge stands after `^`, its number first; a sign that ends a formula needs no `^` |
| `Fe^{III}`, `NO2^.` | braces hold any other mark; a point there is an unpaired electron |
| `^14_6C`, `H2^18O` | before a letter, `^` and `_` give the numbers of an isotope |
| `H2O(l)`, `Na+(aq)` | a state: `(s)`, `(l)`, `(g)`, `(aq)`, `(cr)`, `(am)`, `(sln)` or `(ads)` |
| `CuSO4.5H2O` | a point, or a star, parts what crystallizes together |
| `CH2=CH2`, `HC#CH` | `-`, `=` and `#` are bonds |
| `CO2 ^`, `AgCl v` | by themselves, `^` is a gas that escapes and `v` a precipitate that falls |
| `A + B -> C` | the arrows are `->`, `<-`, `<=>`, `<->` and `=>` |
| `->[heat][400 °C]` | words above and below an arrow, which grows with them |
| `$n$`, `C_nH_{2n+2}` | a formula of mathematics, and a count that is no number |

```texish
\ce{Cr2O7^2- + 14 H+ + 6 e^- -> 2 Cr^3+ + 7 H2O}

\ce{N2 + 3 H2 <=>[Fe][400 °C] 2 NH3}, \ce{^14_6C}, \ce{CuSO4.5H2O}, \ce{C_nH_{2n+2}}
```

A line of text may end after an arrow and after a plus, and nowhere else in a reaction.

### Reactions one under another

An `&` before the arrow says where the lines of an `align*` stand under each other:

```texish
\use{document}
\use{chemistry}
\begin{align*}
  \ce{Zn + 2 OH^- &-> ZnO + H2O + 2 e^-} \\
  \ce{Ag2O + H2O + 2 e^- &-> 2 Ag + 2 OH^-}
\end{align*}
```

### Balance

A reaction that does not have as many atoms of each element, or as many charges, on both sides of an arrow is warned of.
Nothing is said of a reaction that has letters which are no elements, isotopes, or a substance written at the arrow.
`balance:off` asks for no warning for one reaction, and `\set chemistrybalance {off}` for all that follow.

## \structure

```text
\structure scale:1 {chain}
```

Draws a chain on the line of the text, with its bonds as lines. `-`, `=` and `#` are bonds of one, two and three lines.

```texish
Ethanol is \structure{CH3-CH2-OH}, and acetylene \structure{HC#CH}.
```

## \molecule

```text
\molecule scale:1 level:atom {…}
```

Draws any other molecule from its atoms, bonds and rings. These commands exist only in its braces. Bonds may be written
before or after the atoms are all there, but only between atoms that have been named. Whatever a `\picture` has can stand in
a molecule too, and `\point{a}` is the place of the atom `a`.

### \atom

```text
\atom options {name}{words}
```

The words are a formula, as in `\ce`. Without words, `\atom{a}{}`, the atom is a corner where bonds meet. An atom stands to
the right of the one before it, or as its options say:

| Option | What it is |
|---|---|
| `right:` `left:` `above:` `below:` | the atom that this one is beside: `above:C` |
| `angle:` | the direction from the atom before, in degrees counterclockwise from the right |
| `from:` | with `angle:`, the atom that it starts from, in place of the one before |
| `at:` | a point: `at:(0,40)` |
| `gap:` | the distance from border to border, where a bond of the usual length is not wanted |
| `center:` | the letter that is on the point, to which the bonds go; it is found by itself: the C of `CH3` and of `H3C`, the O of `HO` |
| `color:` | the color of the letters |

### \bond

```text
\bond options {a b}
```

Draws a bond from atom to atom. `{a b c}` draws two. A later bond between the same two atoms takes the place of the first.

| Option | What it is | Default |
|---|---|---|
| `kind:` | `single`, `double`, `triple`, `wedge` or `hashed`; the last two are narrow at the first atom | `single` |
| `side:` | where the second line of a double bond is: `above`, `below`, `left`, `right` or `center` | inside a ring, and else on the side with more neighbors |
| `line:` | `solid`, `dashed` or `dotted` | `solid` |
| `color:` | the ink | `chemistrycolor` |

### \ring

```text
\ring options {name}{words}
```

Makes the corners of a ring and the bonds between them, clockwise from the top. The corners of `\ring{a}{}` are `a1` to
`a6`. The words are those of its atoms, one for each corner: `\ring sides:5 {a}{{} {} {} {} O}`.

| Option | What it is | Default |
|---|---|---|
| `sides:` | how many corners | `6` |
| `turn:` | how far the ring is turned, in degrees clockwise | `0` |
| `double:` | the bonds that are double, counted from the first corner: `double:{1 3 5}` | none |
| `aromatic:` | `on` draws a circle in the ring | `off` |

It takes the options for the place of an atom too.

```texish
\use{document}
\use{chemistry}
\begin{center}
\molecule {
  \ring double:{1 3 5} {a}{}
  \atom above:a1 {O}{OH}
  \bond{a1 O}
}
\qquad
\molecule {
  \atom{C}{C}
  \atom angle:90 from:C {H}{H}
  \atom angle:210 from:C {F}{F}
  \atom angle:330 from:C {Cl}{Cl}
  \atom angle:290 from:C {Br}{Br}
  \bond{H C F}
  \bond kind:wedge {C Br}
  \bond kind:hashed {C Cl}
}
\end{center}
```

### Molecules in a reaction

`\molecule{…} \ce{->} \molecule{…}` is a reaction. The middle of the first ring of a molecule is level with the arrow.
Without a ring it is the first atom, or the middle of the corners where that atom is one. `level:a` puts the atom or ring
`a` there instead, and `level:middle` the middle of the whole drawing.

## Settings

Set them after `\use{chemistry}`, with `\set`; the style and the colors that follow others with `\def` or `\set`.

| Name | What it is | Default |
|---|---|---|
| `chemistrystyle` | style of the letters of formulas, in drawings too | `\upshape` |
| `chemistrybalance` | `on` or `off`: whether a reaction that does not balance is warned of | `on` |
| `chemistryarrowwidth` | the least width of an arrow | `2em` |
| `chemistrycolor` | the ink of bonds | `drawingcolor` |
| `chemistryrule` | the thickness of a bond | 0.6 of `drawingrule` |
| `chemistrybondwidth` | from atom to atom, where they are one letter or none | `2em` |
| `chemistrybondsep` | between the lines of a double bond | `0.26em` |
| `chemistrylettersep` | from a letter to the end of a bond | `0.16em` |
| `chemistrywedgewidth` | the wide end of a wedge | `0.3em` |

## Messages

A reaction does not balance. This is a warning; the reaction is printed as it is written:

```texish error
\ce{CH4 + O2 -> CO2 + 2 H2O}
```

```text
\ce: 'CH4 + O2 -> CO2 + 2 H2O' does not balance: O is 2 on the left and 4 on the right (line 1, column 1):
```

A charge with its sign first. Write `Ca^2+`:

```texish error
\ce{Ca^+2}
```

```text
\ce: '^+2' in 'Ca^+2' cannot be read; a charge is a number and then a sign, ^2- or ^+, a count or an isotope a number, and anything else stands in braces, ^{III} (line 1, column 1):
```

A bond to an atom that is not there yet, or whose name is not that:

```texish error
\molecule{\atom{C}{C} \bond{C O} \atom{O}{O}}
```

```text
\molecule: 'O' names nothing; there are C (line 1, column 23):
```

## What it does not do

It does not find the shape of a molecule from its name or from a formula in one line: the places of the atoms are yours to
say. It does not check that an atom has as many bonds as it can have.

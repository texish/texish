# chords

The package `chords` draws chord boxes for the guitar, and for other instruments with frets.

```text
\use{chords}
```

## Example

```texish
\use{chords}

\chord fingers:{. 3 2 . 1 .} {C}{x 3 2 0 1 0}
\quad
\chord barre:{1 1 6} fingers:{1 3 4 2 1 1} {F}{1 3 3 2 1 1}
```

Two boxes stand side by side in the line. The first has the name C over it, a cross over the lowest string, rings over the
two open strings, and three dots with the numbers 3, 2 and 1. The second has a bar across all six strings in the first
fret.

## \chord

```text
\chord options {name}{frets}
```

The name stands over the box. A `#` or a `b` in it is printed as a sharp or a flat, as in `F#m`, `Bb` and `G7b9`. A name that
has a command or a formula in it is set as it is written.

The frets have a place for each string, from the lowest at the left to the highest, parted by spaces:

| Written | What it is |
|---|---|
| a number | the fret at which the string is stopped |
| `0` | an open string, with a ring over it |
| `x` | a string that is not played, with a cross over it |

| Option | What it is | Default |
|---|---|---|
| `fingers:` | a place for each string: the finger that stops it, `1` for the index finger to `4` for the little one, or a period for none | the dots have no numbers |
| `barre:` | a finger across several strings: its fret, and the first and the last string that it covers, counted from the lowest | none |
| `scale:` | the size of the whole, its lines too | `1` |

A chord that has room in the first frets is drawn from the nut, the thick line where the neck ends. One farther up has the
number of its first fret at the right:

```texish
\chord{D/A}{x 0 0 2 3 2}
\quad
\chord barre:{5 1 6} {Am}{5 7 7 5 5 5}
```

The box grows with the type around it. Several in a row stand with their nuts on one line.

### Other instruments

`chordstrings` says how many strings there are. This is an ukulele:

```texish
\set chordstrings {4}
\chord{C}{0 0 0 3} \quad \chord{F}{2 0 1 0} \quad \chord{G7}{0 2 1 2}
```

## Settings

Set a number or a word with `\set`, a length in `em` or a style with `\def`, after `\use{chords}`.

| Name | What it is | Default |
|---|---|---|
| `chordstrings` | how many strings the instrument has | `6` |
| `chordfrets` | how many frets are drawn, where a chord does not need more | `4` |
| `chordstringgap` | from string to string | `1.3em` |
| `chordfretgap` | from fret to fret | `1.55em` |
| `chorddotsize` | the diameter of a dot, and the breadth of a barre | `1em` |
| `chordmarksize` | the size of the rings and crosses over the nut | `0.52em` |
| `chordmarksep` | from the nut to those | `0.32em` |
| `chordnamesep` | from those to the name | `0.5em` |
| `chordlabelsep` | from the grid to the number of its first fret | `0.4em` |
| `chordcolor` | the ink of the whole box, its words too | `drawingcolor` |
| `chordrule` | the thickness of the strings and the frets | `0.6pt` |
| `chordmarkrule` | the thickness of the rings and crosses | `0.8pt` |
| `chordnutrule` | the thickness of the nut | `2.4pt` |
| `chordsignfont` | the music font that the sharps and flats are taken from | `bravura` |
| `chordnamestyle` | style of the name | `drawingstyle`, 1.2em, bold |
| `chordsignstyle` | style of the sharps and flats in it | bold, 0.95em |
| `chordlabelstyle` | style of the number of the first fret | `drawinglabelstyle` |
| `chordfingerstyle` | style of the numbers in the dots | 0.75em, bold, in the color of the page |

## Messages

The number of frets is not that of the strings. Each string has a place, those that are not played too:

```texish error
\chord{C}{3 2 0 1 0}
```

```text
\chord: the frets '3 2 0 1 0' are for 5 strings, and there are 6 (line 1, column 1):
```

A barre lies over a string that sounds open:

```texish error
\chord barre:{1 1 6} {F}{1 3 3 2 1 0}
```

```text
\chord: the barre on fret 1 covers string 6, which is open (line 1, column 1):
```

## What it does not do

It does not know the chords: it draws the frets that it is given, and does not check that they sound as the name says. It
prints no melody and no tablature. For a staff with chord names over it there is [music](music.md).

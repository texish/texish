# music

The package `music` sets staff notation: a melody, with words under it and chord names over it.

```text
\use{music}
```

## Example

```texish
\use{music}

\score key:G time:3/4 lyrics:{A -- maz -- ing _ grace, how sweet the sound} {
  d4 | "G" g2 ( [ b8 g8 ] ) | "G7" b2 a4 | "C" g2 e4 | "G" d2. ||
}
```

One staff with a treble clef, a sharp for the key of G and the time 3/4. Two eighth notes are joined by a beam and a slur.
The words stand under their notes, syllable by syllable, and the chord names over them.

## \score

```text
\score options {notes}
```

| Option | What it is | Default |
|---|---|---|
| `key:` | the key by its name, `key:Bb`, a minor one as `key:Am`; one with a `#` stands in braces, `key:{F#m}` | `C` |
| `time:` | the time as a fraction, `time:3/4`, or `C` or `C\|` for the signs of common and cut time | none |
| `clef:` | `treble`, `bass`, `alto` or `tenor` | `treble` |
| `lyrics:` | the words, a syllable for each note | none |
| `width:` | how wide the score is | as wide as its notes, and no wider than the line |
| `scale:` | all of it larger or smaller, words too | `1` |

A score too long for a line is broken at its barlines, and goes on under it.

## The notes

The notes are a list, parted by spaces: `{c d e f g a b c'}`. A note is written without spaces, its parts in this order:

| Part | Written | What it is |
|---|---|---|
| accidental | `+` `-` `n` | a sharp, a flat, a natural before the note; may be left out |
| letter | `c` to `b` | the note; `c` is middle C |
| octave | `'` `,` | up or down by an octave, and may be repeated: `c''` |
| length | `1` `2` `4` `8` `16` … `128` | a whole, a half, a quarter note and so on; a quarter if it is left out |
| dot | `.` | half as long again |
| marks | `>` `!` `=` `*` `;` | accent, staccato, tenuto, marcato, fermata; there may be several |
| tie | `-` | a tie to the next note, which has the same pitch |

So `g,2` is the G below middle C as a half note, and `+c'8>` a sharpened eighth with an accent. An accidental is printed as it
is written. It is not worked out from the key.

These stand between the notes, each parted by spaces:

| Written | What it is |
|---|---|
| `r4`, `r8` | a rest of that length |
| `\|`, `\|\|` | a barline, and a double one |
| `[ c8 d8 ]` | a beam that joins eighths or shorter notes |
| `( c d e )` | a slur |
| `"G7"` | a chord name over the note that follows |
| `!p`, `!mf`, `!sfz` | a dynamic under the staff |
| `< c d e =` | a crescendo as far as the `=` |
| `> c d e =` | a diminuendo |

```texish
\score time:C clef:bass {
  !p < c,4 e,4 g,4 c4 = | !f [ e8! d8! ] c4> r4 g,4- | g,2 c,2; ||
}
```

## Words

Syllables are parted by spaces, and the notes take them in order. Rests take none.

| Written | What it is |
|---|---|
| `de -- cid -- ed` | syllables of one word, joined by hyphens |
| `_` | the syllable before it is held over one note more |

```texish
\score time:4/4 lyrics:{I have de -- cid -- ed} {g4 a4 b4 c'4 | d'2 g2 ||}
```

## Chord names

A name begins at the left edge of its note. A `b` and a `#` after the root become signs, and what follows the root is raised
and smaller, as in G7, Cmaj7 and Gsus4. The bass after a slash, `F/C`, is as large as the root.

## Settings

Set them after `\use{music}` and before `\score`. A length in `em` goes by the type of the text, and a bare number is points.
Set a number or a word with `\set`, a length in `em` or a style with `\def`.

| Name | What it is | Default |
|---|---|---|
| `musicgap` | from one line of the staff to the next; the whole score goes by it | `0.5em` |
| `musicnote` | from a quarter note to the next note | 2.75 times `musicgap` |
| `musicspacing` | how much more room a note of twice the length has; `1` for no more | `1.4` |
| `musicleft` | from the left end to the first note, where only the clef is before it | 5 times `musicgap` |
| `musicpad` | the least room above and below the staff; the clef, the signs, the notes and the words take more where they need it | 3.75 times `musicgap` |
| `musiccolor` | the ink of the whole score, its words too | `drawingcolor` |
| `musicfont` | the music font: `bravura`, or `petaluma`, which looks written by hand | `bravura` |
| `musiclyricgap` | the least space between two syllables | `0.55em` |
| `musiclyricdrop` | from the lowest line of the staff to the words | 3.25 times `musicgap` |
| `musicchordgap` | the least space between two chord names | `0.65em` |
| `musicchordsupscale` | the size of the 7 of G7, as a fraction of that of the name | `0.7` |
| `musicchordsupraise` | how far it is raised, as a fraction of the size of the name | `0.4` |
| `musicchordrise` | from the highest line of the staff to the chord names | 2.75 times `musicgap` |
| `musicwidth` | how wide a score may be | the width of the line |
| `musicsystemgap` | the space between the lines of a long score | `0.6em` |
| `musiclyricstyle` | style of the words | `drawingstyle` |
| `musicchordstyle` | style of the chord names | `drawingstyle`, bold |
| `musicchordsignstyle` | style of the flats and sharps in them | `musicfont`, 0.95em, bold |

## Messages

Where there is a time, a bar that is too long or too short for it is a warning:
`\score: bar 1 lasts 3/4, and the time is 4/4`. Look for a missing length: a note without one is a quarter. The first bar may
be short, as an upbeat, and the last then lacks as much.

A note in a beam that is no eighth. It needs its length, `[ c8 d8 ]`:

```texish error
\score{[ c d ]}
```

```text
\score: the note 'c' in a beam has the length 4, and a beam joins eighths and shorter notes, as c8 and c16 (line 1, column 1):
```

A key with a `#` that has no braces:

```texish error
\score key:F# {f4 g4}
```

```text
\score: a key with a # in its name stands in braces, as in key:{F#} (line 1, column 1):
```

More syllables than notes:

```texish error
\score lyrics:{one two three} {c4 d4}
```

```text
\score: there are 3 syllables, and 2 notes to sing them; what is over is left out (line 1, column 1):
```

A tie to another pitch. For a slur write `( c4 d4 )`:

```texish error
\score{c4- d4}
```

```text
\score: the tie of 'c4-' goes to 'd4', and a tie joins two notes of one pitch; ( and ) make a slur (line 1, column 1):
```

## What it does not do

There is one voice on one staff: no chords of several heads, no second voice, no two staves joined for a piano. There are no
triplets, no grace notes, no repeat signs, and no change of key, time or clef within a score. It makes no sound.

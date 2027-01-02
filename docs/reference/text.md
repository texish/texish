# Text and characters

What is typed in the text, and the commands for characters that are not on a keyboard or have a meaning of their own. How
letters look, bold or in another typeface, is on [the page of fonts](fonts.md).

## Words, spaces and paragraphs

- One space, several, and a single line end are all one space between words.
- A blank line ends the paragraph, and so does `\par`.
- `//` begins a comment that runs to the end of the line and takes that end with it, and the spaces at the start of the next line: a word right before the slashes is joined to
  the first of the next line, so leave a space, `High water. // note`. The slashes of an address, `https://…`, are text, and so is a `//`
  in braces that close on the same line. There is no comment that ends within a line.
- After a command that is a word, a space is there to end its name. After one that sets something, as `\TeX` does, it is also
  a space in the text; after one that sets nothing you see, as `\bfseries`, `\noindent`, `\strut`, `\quad`, `\smallskip` or a macro of your own
  that does no more, it is not. One that only keeps something in mind, as `\label`, leaves the space there would be without it.

| Written | What it is |
|---|---|
| `~` | a space at which no line ends: `Section~4` |
| `\ ` (backslash and space) | a space between words, also where one would be left out; in a [formula](formulas.md#space) too |
| `\space` | a space, for the body of a macro. In a formula it is nothing, as every space there: write `\ ` |
| `\,` `\:` `\;` | thin spaces: 3, 4 and 5 eighteenths of the size of the type; also `\thinspace`, `\medspace`, `\thickspace`. `\negthinspace`, `\negmedspace` and `\negthickspace` go back as far |
| `\!` | takes away 3 eighteenths |
| `\quad` `\qquad` | the size of the type, and twice that; a line may end there |
| `\@` | before a stop: it ends a sentence, though a capital is before it: `at NASA\@.` |
| `\ignorespaces` | leaves out the space that comes next, for the end of a macro; the end of a line in the macro and that of the line it stands on both |

After a full stop, a question mark, an exclamation mark or a colon the space is a third wider than between words, and where a line is
filled it stretches more: three times as much after the first three, and twice after a colon. After a semicolon and a comma
it is as wide as between words, and stretches by a half and by a quarter more. So it is in English, and in text of
no language; in others all spaces are alike. A closing quote or bracket after the mark changes nothing.
`\frenchspacing` makes them all alike to the end of the group, and `\nonfrenchspacing` ends that.

- A stop after a capital is taken for that of an initial, `J. Hale`, and one after `Mr`, `Dr`, `Prof` and other titles, or after a book of the Bible as `Gen`, for that of an abbreviation: the space is
  that between words.

## Characters with a meaning

Six characters mean something wherever they stand, and are written with a backslash when they are to be printed:

| To print | Write | What the bare character means |
|---|---|---|
| `\` | `\textbackslash` or `\backslash` | begins a command |
| `{` `}` | `\{` `\}` | open and close a group |
| `$` | `\$` | begins and ends a formula |
| `~` | `\~{}` or `\textasciitilde` | a space at which no line ends |
| `//` | `/{}/` | begins a comment |

The others are themselves in the text, and mean something in one place only: `&` in a table and in the formulas that have columns, as `align`
and a matrix, `#` in a table, `_` and `^` in a formula.
`\&`, `\#`, `\_` and `\%` print them anywhere. `%` is only ever a percent sign.

`\\` is no backslash: it ends the line. `\~` before a letter is [an accent](#accents) on it.

```texish
Fish \& chips, 100% fresh, for \$4 at a_b\_c, at the sign of the \{crab\}.
```

## Dashes, quotation marks and dots

Several characters typed one after another are made into one:

| Typed | Set |
|---|---|
| ` `` ` and `''` | “ and ” |
| `` ` `` and `'` | ‘ and ’, which is the apostrophe too |
| `--` | – , for ranges: `1998--2004` |
| `---` | —, a dash in a sentence |
| `...` | … |
| `fi` `fl` `ff` `ffi` `ffl` | the joined letters, where the typeface has them |

In Alegreya, Alegreya Sans, Gentium Book Plus, Charm, Nosifer and Rubik Wet Paint also `->` `<-` `<->` `-->` `<--` `<-->` and the same with
`=` become arrows.

A straight `"` stays straight. The characters themselves, “ ” — …, may be typed as well. In a monospaced font nothing is
joined. No line ends at the space before a dash; with `\set emdashtie {0}` it may.

`\enquote{…}` sets a quotation in the marks of its language, and one in another in the inner ones: see [Quotations](fonts.md#quotations).

```texish
``Four beats,'' she said --- `not three' --- and the years 1998--2004 passed...
```

`\-` in a word is a place where it may be parted at the end of a line, and then the only one: `data\-base`.
`\discretionary{pre}{post}{unbroken}` says what stands before the break, after it, and where there is none.
More of this is under [breaking lines](paragraphs.md#breaking-lines).

## Accents and letters

A document is read as UTF-8, so `é`, `ß`, `ø`, `Ж` and `漢` are typed as they are. For a keyboard that has none of them:

| Written | Set | | Written | Set | | Written | Set |
|---|---|---|---|---|---|---|---|
| `\'{e}` | é | | `\={o}` | ō | | `\c{c}` | ç |
| `` \`{e} `` | è | | `\.{z}` | ż | | `\k{a}` | ą |
| `\^{e}` | ê | | `\u{g}` | ğ | | `\d{s}` | ṣ |
| `\"{o}` | ö | | `\v{s}` | š | | `\b{d}` | ḏ |
| `\~{n}` | ñ | | `\H{o}` | ő | | `\t{oo}` | o͡o |
| `\r{a}` | å | | `\accent ' e` | é, by the mark | | `\i` `\j` | ı ȷ, without their dots |

The braces may be left out after a sign, `\'e`. The letters by name are `\ss` ß, `\ae` æ, `\AE` Æ, `\oe` œ, `\OE` Œ, `\aa` å,
`\AA` Å, `\o` ø, `\O` Ø, `\l` ł, `\L` Ł, `\dh` ð, `\DH` Ð, `\th` þ, `\TH` Þ, `\dj` đ, `\DJ` Đ, `\ng` ŋ, `\NG` Ŋ.
A space or the end of the line after such a name only ends it, for the letter may stand inside a word:

```texish
Stra\ss e, na\"\i ve, K\o benhavn. A macro is a word of its own: \newcommand{\street}{Stra\ss e}\street in Bern.
```

After a sign, as `\S` or `\copyright`, and after a macro a space is a space.

A variable of yours that has one of these short names, as the `\i` or `\c` of a loop, goes before the letter or the accent.

`\char{233}` is the character with that number in Unicode, and [`\chr`](values.md#texts) the same as a value.

## Signs

| Written | Set | | Written | Set | | Written | Set |
|---|---|---|---|---|---|---|---|
| `\S` | § | | `\copyright` | © | | `\textbullet` | • |
| `\P` | ¶ | | `\textregistered` | ® | | `\textdegree` | ° |
| `\dag` | † | | `\texttrademark` | ™ | | `\textemdash` | — |
| `\ddag` | ‡ | | `\pounds` | £ | | `\textendash` | – |

`\ldots` and `\dots` are the three dots, in the text as in a formula. Any other sign is typed as itself, `→` or `☕`; where the
typeface of the text does not have it, it is taken from one that does.

## Marks on words

| Command | What it does |
|---|---|
| `\textsuperscript{…}` `\textsubscript{…}` | small and raised, or small and lowered: `4\textsuperscript{th}` |
| `\underline{…}` `\overline{…}` | a line under or over the words, on which no line ends |
| `\cancel{…}` `\bcancel{…}` `\xcancel{…}` | a stroke through them rising, falling, or both |
| `\ruby{characters}{reading}` | small type over characters; see [readings over characters](../ruby.md) |

The strokes are `cancelrule` thick, 0.4pt, in the color `cancelcolor`, that of the text where it is not set. `\rubystyle` is
the macro with the look of a reading, half the size of the text, and is replaced with `\renewcommand{\rubystyle}{…}`. The same commands work in formulas.

```texish
\set cancelcolor {firebrick}
The 4\textsuperscript{th} bell is H\textsubscript{2}O proof, \underline{always}, and costs \cancel{\$90} \$60.
```

For emphasis see [`\emph`](fonts.md#shapes).

## Text as it is typed

| Command | What it does |
|---|---|
| `\verb\|x_1 \set\|` | the characters between the two signs exactly as they are, in the monospaced font; any sign may stand on both sides |
| `\texttt{…}` | words in the monospaced font, in which commands still work |
| `\detokenize{…}` | the source of its argument as text, in the font of the text |
| `\breakanywhere{…}` | a long number or a checksum, which may go on on the next line after any character, without a hyphen |

In `\texttt`, as anywhere, a backslash is `\textbackslash` and a tilde `\textasciitilde`: `\texttt{C:\textbackslash{}bin}` prints C:\bin. With
`\\` the line would end there, of which a warning tells inside a word. `\verb` may stand in the argument of another command
and in an option that is a text, `\caption[\verb|\c|]{…}`, with a brace or a bracket between its signs too. It ends on the line that it begins on,
and its signs are written out after it: a macro whose body ends with `\verb` cannot take them from what comes after the macro.

Whole blocks of code are on [their own page](code.md). `\url` and `\href` are with [the links](references.md#links).

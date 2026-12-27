# usfm

`usfm` sets Scripture from a file in USFM, the format in which Bible translations are kept: with chapter and verse numbers, headings, poetry, footnotes, cross-references and figures.

```text
\use{usfm}
```

It loads [`document`](document.md).

## A small example

```texish
\use{usfm}
\usfm{ruth.usfm}
```

The examples of this page use this file, `ruth.usfm`:

```text
\id RUT A short piece for the examples
\h Ruth
\mt1 Ruth
\c 1
\s1 Naomi Loses Her Family
\p
\v 1 In the days when the judges ruled, there was a famine in the land.\f + \fr 1:1 \ft A time of hunger.\f* A man of Bethlehem went to live in Moab.
\v 2 His name was Elimelech, and his wife was Naomi.
\c 2
\s1 Ruth in the Field
\p
\v 1 Naomi had a relative named Boaz.
\q1
\v 2 Let me go to the field,
\q2 and gather the ears.
```

This gives the title of the book in the middle of the page, the headings in bold, the number of each chapter as a figure two lines high at the beginning of its text, small raised verse numbers, two lines
of poetry set in, and the footnote at the foot of the page. The number of verse 1 is left out, as the chapter figure stands there.

## Setting a file

```text
\usfm{file}
\usfm[chapters:15]{file}
\usfm[chapters:15:11-32]{file}
```

Sets a whole book, some of its chapters, or some verses. A part is set without the title and the introduction of the book.

```texish
\usfm[chapters:2]{ruth.usfm}
```

The file is not changed. All decisions about the look are made in the document, before `\usfm`. The typeface is chosen with `\docfont` before `\use{usfm}`, and the text has it too:

```texish
\def docfont {ebgaramond}
\use{usfm}
\set usfmsalign {center}
\addto usfmsstyle {\color{navy}}
\set usfmqindent {24}
\set usfmnotes {0}
\usfm{ruth.usfm}
```

## What is left out

Each of these is 1, and with 0 leaves something out.

| Setting | What it is about |
|---|---|
| `usfmintro` | the introduction of the book |
| `usfmfigures` | the figures |
| `usfmnotes` | the footnotes |
| `usfmxrefs` | the cross-references at the foot of the page |
| `usfmverses` | the verse numbers |
| `usfmredletter` | the color of the words of Jesus |

`\set usfmragged {1}` has prose ragged at the right, as suits a narrow page. `\set usfmnotesby {page}` numbers the footnotes anew on each page, `chapter` in each chapter; the default is `book`.

## Readings over characters

`\rb 哀|あい\rb*` sets the gloss as a [reading](../text.md) over the characters, and `\rb 哀歌|gloss="あい:か"\rb*` a part of it over
each. A `\rb` that has no gloss is warned of.

## A running head

`\usfmbook` is the name of the book, and `\usfmrange` the verses that are on the page, as 1:16–39.

```texish
\def headline {\inplace\headlinestyle\usfmbook\hfil\usfmrange}
\usfm{ruth.usfm}
```

## Settings and styles

[Styling](../../styling.md) explains the names. A name here is `usfm`, the marker, and the part: `\usfmsstyle` is the look of `\s`, `usfmsabove` the space above it. All levels of a marker, `\s1` and `\s2`, share
them, but for the title: `\mt1` has `usfmmt…`, and `\mt2` and the others, the subtitles, have `usfmsubmt…`.

### Headings

Each has `\…style`, `…align` (`left`, `center` or `right`), `…above` and `…below`.

| Name | Marker | Style | Align |
|---|---|---|---|
| `usfmmt` | `\mt1`, the title | `headingfont` 22 bold | center |
| `usfmsubmt` | `\mt2` and so on, subtitles | `headingfont` 13 regular | center |
| `usfmms` | `\ms`, a division of the book | `headingfont` 14 bold | center |
| `usfmmr` | `\mr`, its references | `docfont` 10 italic | center |
| `usfms` | `\s`, a section | `headingfont` 11 bold | left |
| `usfmr` | `\r`, parallel passages | `docfont` 9 italic | left |
| `usfmd` | `\d`, the title of a psalm | `docfont` 10 italic | left |
| `usfmsp` | `\sp`, who speaks | `headingfont` 10 bold | left |
| `usfmqa` | `\qa`, the letter of an acrostic | `headingfont` 11 bold | left |
| `usfmcd` | `\cd`, what a chapter is about | `docfont` 9 italic | left |
| `usfmcl` | `\cl`, "Psalm 23" | `headingfont` 13 bold | center |
| `usfmimt`, `usfmis`, `usfmiot` | titles in the introduction | `headingfont` 12 and 11 bold; as `usfmis` | center; left |

### Chapters and verses

| Name | What it is | Default |
|---|---|---|
| `\usfmcstyle` | the chapter figure; its size follows from its lines | bold |
| `usfmclines` | how many lines it spans | 2 |
| `usfmcsep`, `usfmcabove` | the space beside it, and above a chapter | 5; 6pt plus 2pt minus 2pt |
| `\usfmclayout num` | its arrangement | an initial |
| `\usfmcllayout label num` | the line "Psalm 23", for a file with `\cl` | label, number |
| `\usfmversestyle` | the number of a verse | `docfont` 7 bold |
| `\usfmverseraise`, `usfmversesep` | how far it is raised, and the space after it | 0.3em, 1.5 |
| `\usfmverselayout num` | its arrangement | raised |
| `\usfmcalayout num`, `\usfmvalayout num` | the numbers in another way of counting | in brackets |
| `\usfmrangelayout chapter verse tochapter toverse` | what `\usfmrange` prints | 1:40–2:12 |

### Paragraphs, poetry and lists

| Name | What it is | Default |
|---|---|---|
| `usfmpindent` | the indent of the first line of `\p` | 15 |
| `usfmpiindent`, `usfmmiindent` | how far `\pi` and `\mi` are set in, for each level | 12 |
| `usfmpmindent` | how far a text in the text, `\pm`, is set in at both sides | `usfmpiindent` |
| `usfmphindent`, `usfmphhang` | how far `\ph` is set in, and its other lines | 18, 12 |
| `usfmqindent`, `usfmqlevelindent` | how far poetry is set in, and each further level | 18, 18 |
| `usfmqhang` | how much further in a long line of poetry goes on | 1.5 of `usfmqlevelindent` |
| `usfmbabove` | the space of `\b`, between stanzas | 3pt plus 1pt minus 1pt |
| `usfmsdabove` | the space of `\sd` | 12 |
| `usfmliindent`, `usfmlihang` | how far an item of a list is set in, and its other lines | 18, 12 |
| `usfmipiindent`, `usfmioindent`, `usfmiohang`, `usfmiliindent` | the same in the introduction | 18, 12, 12, 18 |
| `\usfmesbopen`, `\usfmesbclose` | what is set over a sidebar, `\esb`, and under it | |
| `usfmesbabove`, `usfmesbbelow` | the space around it | 9pt plus 3pt minus 3pt |

### Words, notes, figures and tables

| Name | What it is | Default |
|---|---|---|
| `\usfmwjstyle`, `usfmwjcolor` | the words of Jesus, and their color | #c0281e |
| `\usfmndstyle` | `\nd`, the name of God | small capitals |
| `\usfmaddstyle`, `\usfmbkstyle`, `\usfmtlstyle` and so on | the other markers of words | italic, or as the text |
| `\usfmfootnotestyle` | the notes | `docfont` 8 regular |
| `\usfmxrefstyle` | cross-references | as the notes |
| `\usfmcallerstyle` | the letter of a note that is not a number | italic |
| `\usfmfrstyle`, `\usfmfqstyle`, `\usfmfqastyle` | the reference in a note, a quotation, another rendering | bold, italic, italic |
| `\usfmfiglayout file width caption` | a figure | as wide as the text, the caption below |
| `\usfmfigcaptionstyle`, `usfmfigcaptionabove` | its caption | `docfont` 8 italic; 3pt plus 1pt minus 1pt |
| `usfmfigabove`, `usfmfigbelow` | the space around it | 0pt; 6pt plus 2pt minus 2pt |
| `\usfmthstyle`, `\usfmtcstyle` | the head and the cells of a table | bold; nothing |
| `usfmtableabove`, `usfmtablebelow` | the space around it | 6pt plus 2pt minus 2pt |

For a script that Latin Modern Roman does not have, set `\docfont` before `\use{usfm}`: `\def docfont {hebrew}`.

## Messages

**`there is no chapter 9 in the file`** and **`there is no verse 1:9 in the file`**. The part that is asked for is not there.

```texish error
\usfm[chapters:9]{ruth.usfm}
```

```text
\usfm: ruth.usfm: there is no chapter 9 in the file, which has 1 to 2 (line 1, column 1):
```

**`cannot read file '…'`**. The message says where it was looked for. A file stands beside the document. In a [project](../projects.md#naming-files) its name is a path from the root.

## What it does not do

- It does not check the file against the rules of USFM.
- It sets one file at a time. Write a `\usfm` for each book of the Bible.
- A cross-reference is no link: only its text is printed.
- The lines `\toc` of the file are not printed.

# letter

`letter` sets a letter whose address shows in the window of its envelope.

```text
\use{letter}
```

## A small letter

```texish
\use{letter}

\sender{Ann Lee \\ 4 Harbor Street \\ Portland, ME 04101}

\begin{letter} to:{The Harbor Office \\ Quay 2 \\ Portland, ME 04101} date:{May 4, 2027}
  subject:{Berth 12} greeting:{Dear Mr. Hale,} closing:{Yours sincerely,}
The gate at berth 12 does not close. Would you have somebody look at it?

It has been so since April.
\end{letter}
```

This gives one page. The name of the sender stands large at the top left and the address at the right; under it are the address of the reader and the date, the subject in bold, the
greeting, the text, the closing, and the name of the sender under the room for a signature.

## The sender

```text
\sender{name \\ line \\ line}
```

Stands before the letters. The first line is the name; the others are the address, the telephone and the like. `\sender{}` says that the paper has all that printed on it.

## The letter

```text
\begin{letter} to:{…} date:{…} subject:{…} greeting:{…} closing:{…} signature:{…} enclosures:{…} copies:{…}
…
\end{letter}
```

Every option can be left out. What is written with several lines has them parted by `\\`.

| Option | What it is |
|---|---|
| `to:` | the address. Its first line is also at the head of the later pages |
| `date:` | the date, as it is to be printed; `date:{}` prints none. Without it the letter has the date that `\date{…}` before the letters gives, and without that the day it is set, as `\today` writes it |
| `subject:` | a line in bold over the greeting |
| `greeting:` | the first line, with the comma or colon that belongs after it |
| `closing:` | the last line, with its comma |
| `signature:` | the name under the signature. Without it, the first line of the sender |
| `enclosures:` | what comes with the letter |
| `copies:` | who else gets it |

```texish
\sender{Harbor House \\ Quay 1 \\ Portland, ME 04101}
\begin{letter} to:{Ann Lee \\ 4 Harbor Street \\ Portland, ME 04101} date:{May 9, 2027}
  greeting:{Dear Ms. Lee,} closing:{Yours sincerely,} signature:{Thomas Hale \\ Harbor master}
  enclosures:{A plan of the berths \\ A key} copies:{The night watch}
The gate has been mended.
\end{letter}
```

A document may have several letters. Each begins on a new page, which is page 1. A letter of several pages has a line at the head of the later ones with the reader, the date and the
number of the page, and the closing never stands on a page without some of the text.

The text may have lists, tables and all else that [`document`](document.md) has.

## The envelope

The place of the address follows from the paper.

| `letterenvelope` | Used for | Where the address is |
|---|---|---|
| `american` | letter and legal paper | in the window of a number 10 envelope, the sheet folded in three |
| `din` | A4 paper | in the window of a DIN long envelope, by DIN 5008, form B. The sender's address stands small over it, and marks at the left edge show where to fold |
| `none` | any other paper | under the sender |

The default is `auto`, which chooses by the paper. To choose yourself, `\set letterenvelope {none}`.

```texish
\geometry paper:a4
\sender{Ann Lee \\ Hafenstraße 4 \\ 20457 Hamburg}
\begin{letter} to:{Hafenamt \\ Kai 2 \\ 20457 Hamburg} date:{4. Mai 2027} greeting:{Guten Tag,} closing:{Mit freundlichen Grüßen}
Das Tor am Liegeplatz 12 schließt nicht.
\end{letter}
```

`\geometry` after `\use{letter}` changes the paper and the margins.

## Settings and styles

[Styling](../../styling.md) explains the names. Where two values stand for a measure, the first is for the American envelope and the second for that of DIN.

| Name | What it is | Default |
|---|---|---|
| `letterenvelope` | `auto`, `american`, `din` or `none` | `auto` |
| `letterfolds` | `on` or `off`: the marks where to fold | `off`; `on` |
| `lettersendertop` | from the top of the paper to the sender | 0.75in; 17mm |
| `lettersideleft` | from the left edge to the sender's address and the date | 5.375in; 125mm |
| `letteraddresstop`, `letteraddressbottom` | where the address begins, and where it has to end | 2.5in and 3.16in; 62.7mm and 90mm |
| `letteraddresswidth` | its width | up to 4.375in from the edge; up to 100mm |
| `letterwindowtop` | where the window begins at the highest; the sender has to end above it | 2.05in; 50mm |
| `lettertexttop` | from the top of the paper to the text | 3.75in; 98.46mm |
| `letterreturnsep` | from the small line of the sender to the address | 9pt |
| `lettersubjectbelow`, `lettergreetingbelow` | the space below them | 3pt, 0pt |
| `letterclosingabove`, `lettersignatureabove`, `letternotesabove` | the space above them | 7pt, 40pt, 16pt |
| `\letternamestyle` | the name of the sender | `headingfont` 17 regular |
| `\lettersenderstyle` | the sender's address | `docfont` 9 regular, lines 12pt apart |
| `\letteraddressstyle` | the address | lines 1.1em apart |
| `\letterreturnstyle` | the small line over it | `docfont` 7 regular |
| `\letterdatestyle`, `\letterclosingstyle` | the date; the closing and the name | nothing |
| `\lettersubjectstyle` | the subject | bold |
| `\letternotesstyle` | enclosures and copies | `docfont` 9 regular, lines 12pt apart |
| `\letterheadstyle` | the head of the later pages | `docfont` 9 regular |
| `\letterheadlayout to date page last` | its arrangement | the reader and the date at the left, the page at the right |
| `\letterreturn` | the small line of the sender | the first three lines of `\sender` |
| `\letterpagename`, `\letterofname` | the words in that head | Page, of |
| `\letterenclosuresname`, `\lettercopiesname` | the words under the letter | Enclosures, Copies |

The text is in `docfont` 11 regular, with lines 14pt apart and 7pt between paragraphs. `\def docfont {ebgaramond}` before `\use{letter}` has all of the letter in that typeface.

## Messages

**`there is no \sender before it`**. Write one, or `\sender{}` for paper with a printed head.

```texish error
\begin{letter} to:{Ann Lee}
Text.
\end{letter}
```

```text
Warning: \begin{letter}: there is no \sender before it; \sender{} says that the paper has one printed (line 1, column 1):
```

**`there is no to:, so the window of the envelope shows no address`**. The option is missing.

**`the sender has 9 lines, and the last would be seen in the window of the envelope`** and **`the address has 9 lines, and the window of the envelope shows …`**. Leave lines out, or
choose `\set letterenvelope {none}`.

## What it does not do

- It does not print envelopes or labels.
- It has no picture of a signature. Put an `\includegraphics` into `signature:`.
- It has no page number on a letter of one page.

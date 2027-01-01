# Getting started

texish reads a text file with commands in it and writes a PDF, or images of the pages.

## Installing

On a Mac, with [Homebrew](https://brew.sh):

```sh
brew install edadma/tap/texish
```

This brings the program `texish`, all the packages, and the typefaces that a document starts with: Latin Modern with its
mathematics, New Computer Modern, JetBrains Mono, Noto Serif, Noto Sans, Alegreya Sans, signs, emoji, and a font for music. More typefaces,
among them EB Garamond, Alegreya, Gentium, Cinzel and those for Hebrew, Arabic, Chinese, Japanese, Korean and the scripts of
India, are in a formula of their own:

```sh
brew install edadma/tap/texish-fonts
```

A document that asks for one of these without them stops with a message that says so.

## A first document

Write this in a file named `bell.texish`:

```texish
\usepackage{document}

\title{The Harbor Bell}
\author{Ann Lee}
\date{May 4, 2027}
\maketitle

\section{Four beats}\label{beats}
The bell at berth 12 rings \emph{four} times when a line is clear. It weighs $m = 240$ kg, and
its note is close to
$$f = \frac{1}{2\pi} \sqrt{\frac{k}{m}}.$$

\begin{itemize}
\item Ash rings.
\item Birch answers.
\end{itemize}

\section{The keepers}
Section~\ref{beats} tells what they listen for.
```

and set it:

```sh
texish bell.texish
```

The program answers `wrote bell.pdf`. The page has the title in the middle, two numbered sections, a formula on a line of its
own, a list with bullets, and the page number at the foot. It looks as LaTeX's class `article` would make it: the same margins, type sizes and spaces, all of which
[can be changed](pages.md#paper-and-margins).

What is in it:

- **A command** begins with a backslash: `\section{…}`. What it works on stands in braces after it, and its options in
  brackets before that, as in `\hbox[to=60pt]{…}`.
- **`\usepackage{document}`** loads the package `document`, which has the title, the sections, the lists and the page number. The
  document begins at its first line: there is no other opening, and nothing to write at the end.
- **`\date`** is the day in the title. Without it the day of the run stands there, and `\date{}` leaves it out.
- **A blank line** ends a paragraph. Any other line end is a space.
- **`$…$`** is a formula in the line, and `$$…$$` one on a line of its own.
- **`~`** is a space at which no line ends.
- **`//`** begins a comment, which runs to the end of the line. `%` is a percent sign, as printed.

## The command

```text
texish [options] [<input file>]
texish new [<folder>]
texish add <package>... | remove <name>... | update [<name>...] | packages | vendor
```

Without an input file it sets the main file of the [project](projects.md) that the working directory is in. Outside of a project,
and with `-` for the file, it reads what is piped to it and writes `out.pdf`. Typed there with nothing piped to it, it stops with
`there is nothing to set: name a file, as in texish main.texish, or go to the folder of a project, which has a texish.hocon. texish --help says more`.

The second form makes a [project](projects.md#new): `texish new harbor-lines` asks for the title, the author and a few more, and writes a manifest and a
document to begin with. With `--yes` it takes the defaults.

The third form is for the [packages](projects.md#the-commands) of a project: `add` and `remove` change which it has,
`update` takes newer releases, `packages` lists them and `vendor` copies them into the project. The only option that these
commands take is `--offline`. A file that has the name of a command is set with `./` before it, as in `texish ./add`.

| Option | What it does | Default |
|---|---|---|
| `-o`, `--output <file>` | the file to write; its ending, `.pdf` or `.png`, says which kind | the name of the input file, with that ending |
| `-t`, `--type <pdf\|png>` | what is written, where `-o` does not say | `pdf` |
| `-p`, `--paper <name\|WxH>` | the size of the paper | `letter` |
| `-r`, `--resolution <sd\|hd\|fhd\|number>` | the resolution of images: 96, 150 or 300 pixels to the inch, or a number of them | `hd` |
| `--root <folder>` | reads no file outside the folder, but for what comes with texish and the [packages](projects.md#packages) that are fetched: for a document that is [not your own](projects.md#naming-files) | none |
| `--offline` | fetches no [package](projects.md#packages) of a project, and uses those that are on this machine | |
| `--date <YYYY-MM-DD>` | the day that `\today` gives, and that the PDF names as the day it was made | the date of the project, or the day it is |
| `--view` | opens what has been written in the program that the system shows such files in | |
| `--write-labels <file>` | writes the labels of the document to a file as well, for [another document](references.md#labels-in-another-document) to refer to | |
| `--help`, `--version` | say what they are called | |

- An option and its value may be written `-o file`, `--output=file` or `--output:file`.
- With `-t png`, a document of one page gives `bell.png`, and one of more pages `bell_1.png`, `bell_2.png` and so on. The
  images that an earlier run wrote for pages that are no longer there are taken away. Each image has a note in it, which
  does not show, that says which page of which output it is; a file of such a name without that note is never taken away.
- The papers with a name are `letter`, `legal`, `executive`, `a3`, `a4`, `a5`, `a6`, `us-trade`, `digest`, `royal` and
  `crown-quarto`. Any other is written as width and height: `6x9` in inches, or `148x210mm`. A document can say it itself,
  with [`\geometry`](pages.md#paper-and-margins), and that goes before the option.
- With `--date` the same source gives the same file, byte for byte. The variable `SOURCE_DATE_EPOCH` of the environment, a
  number of seconds since the beginning of 1970, does the same; `--date` and the date of a [project](projects.md) go before it.
  A PDF whose day is given by `--date` or by the project says that it was made at noon of that day in UTC, so that a reader
  nearly anywhere shows that day, and one of `SOURCE_DATE_EPOCH` at that second.

`texish --view bell.texish` is the usual way to work: set, and look.

## Reading messages

A mistake stops the document. The message says what is wrong, where, and shows the line:

```texish error
\usepackage{document}
\section{Four beats}
The bell rings \empf{four} times.
```

```text
texish: bell.texish: Unknown command: \empf (line 3, column 16):
The bell rings \empf{four} times.
               ^
```

Nothing is written then, and the PDF or the images that an earlier run left under that name are taken away, so that an old
page is not mistaken for the new one. Correct the first mistake and run it again: there is one at a time.

A **warning** is something that was set but may not look right. The document is written all the same:

```texish error
\hbox[to=60pt]{The bell at berth 12}
```

```text
Warning: bell.texish: overfull \hbox (24.48pt too wide): "The bell at berth 12" (line 1, column 1):
\hbox[to=60pt]{The bell at berth 12}
^
```

The ones met most often:

| Message | What it means |
|---|---|
| `Unknown command: \section` | the package that has the command is not loaded; here `\usepackage{document}` is missing. Or the name is misspelled |
| `Unknown environment 'itemize'` | the same, for a `\begin{…}` |
| `overfull \hbox (12.3pt too wide)` | something stands out of the line by that much: a long word, a wide box, or an address. Reword it, or give the line [more freedom](paragraphs.md#breaking-lines) |
| `overfull line: a picture 600.00pt wide does not fit the 345.00pt measure in paragraph` | a picture, a box or a rule is wider than the text, in a line or as a paragraph of its own. Make it narrower |
| `overfull display: the formula is 483.78pt wide, …` | a displayed formula, or a line of an `align`, a `gather` or a `multline`, is wider than the text. Break it into lines |
| `overfull tabular (14.00pt too wide): …` | the columns of a table take more than its `width` |
| `\begin{itemize} is never ended` | an `\end{itemize}` is missing |
| `a formula cannot have a blank line in it` | a `$` that begins a formula has none that ends it, or one before it has none, and the message says where the first is. A dollar sign in the text is `\$` |
| `there is no typeface '…' here` | do what the message says: install `texish-fonts`, or add the typeface to a [project](projects.md#typefaces) |
| `there is no typeface 'lora'` | the name is misspelled, or the typeface is still to be added: a family of [Google Fonts](projects.md#google-fonts) with `texish add "google:Lora"` |
| `the document has no pages` | nothing in it is set |

## Where to go next

- [Projects](projects.md): a document of several files, and one place for its title, author and date. `texish new` makes one.
- [The language](language.md): macros, variables, conditions, loops, and data from files.
- [The package `document`](packages/document.md) has headings, lists, figures, tables and the table of contents, and
  [`book`](https://github.com/texish/book/blob/v1.1.0/README.md) what a book has besides.
- [All pages of this reference](README.md), by what you want to do.
- [How a document's look is changed](../styling.md).

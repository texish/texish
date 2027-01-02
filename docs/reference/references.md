# Links, labels and lists

How one place of a document names another, and what is gathered from all of it: the table of contents, an index, the outline that
a reader of PDF shows. The headings, captions and citations that use these are in the packages
[`document`](packages/document.md), [`book`](https://github.com/texish/book/blob/v1.1.0/README.md) and [`bibliography`](https://github.com/texish/bibliography/blob/v1.1.0/README.md).

## Links

| Command | What it does |
|---|---|
| `\url{https://example.com/a_b}` | an address, printed and a link; it may go on on the next line |
| `\href{https://example.com}{the site}` | words that are a link. A command in the address gives its text |
| `\hyperref[beats]{this section}` | words that are a link to the place of a [`\label`](#labels), before it or after it |
| `\hypertarget{bell}{…}` | content that a link can lead to. Of two with one name the last has the links, and texish warns |
| `\hyperlink{bell}{…}` | a link to it. Where nothing in the document has the name, texish warns; `\hyperlink[optional]{bell}{…}` says nothing |
| `\nolinkurl{…}` | an address in the font of the text, broken into lines as one, and no link |

In an address `%`, `#`, `~` and `//` are themselves. That of `\href` and `\nolinkurl` may have commands in it, as may one that a macro is given:

```texish
\newcommand{\harbor}{https://example.com/harbor}
\newcommand{\notice}[name]{\href{\harbor/\name}{\name}}
\href{\harbor/tides?day=1#noon}{The tides} and the \notice{ferry}.
```

A command there that gives no text is an error. A backslash of the address itself is [written as in a text](text.md). `\url` prints
its address as it is typed, so nothing in it is carried out, and a macro in it is warned of.

An address says what it is at its start: `https://`, `mailto:`. Without that a viewer looks for a file beside the document, so `\url` warns:

```texish error
The times are at \url{example.com/tides}.
```

```text
Warning: harbor.texish: \url: 'example.com/tides' has no scheme such as https:, so a viewer takes it for a file beside the document; write https://example.com/tides (line 1, column 18):
The times are at \url{example.com/tides}.
                 ^
```

`\href{tables.pdf}{the tables}` is such a file, and right. What can be none is warned of there too: `www.example.com`, `example.com/tides`,
`//example.com`, `example.com:8080`, `ann@example.com` and `#tides`.

`\hyperref` takes the name of a label, and its words stay words where the label is nowhere, with a warning as from `\ref`, or is [in another document](#labels-in-another-document):

```texish
\usepackage{document}
\section{Beats}\label{beats}
The bell is struck twice.

\section{Tides}
As \hyperref[beats]{the section on the \emph{beats}} says, it is struck twice.
```

`urlcolor` is the color of addresses, a blue where it is not set, and `linkcolor` that of links in the document, the color of the text.

## Labels

| Command | What it does |
|---|---|
| `\label{beats}` | gives a name to the last heading, caption or numbered formula |
| `\ref{beats}` | its number |
| `\subref{beats}` | of a [part of a figure](packages/document.md#parts-of-a-figure) its letter alone: a |
| `\eqref{beats}` | its number in parentheses |
| `\autoref{beats}` | the word and the number: Section 3.2 |
| `\pageref{beats}` `\autopageref{beats}` | its page, and with the word that `\pagename` is, `page` if there is none: page 84 |
| `\nameref{beats}` | its title |
| `\haslabel{beats}` | whether there is one, for a condition |
| `\hasnumber{beats}` | whether there is one with a number; that of `\section*` has none |

A reference may stand before the label: the document is set several times until all are right. One that is nowhere prints `??`, with a
warning:

```texish error
See Section~\ref{baets}.
```

```text
Warning: harbor.texish: \ref: there is no label 'baets' (line 1, column 13):
See Section~\ref{baets}.
            ^
```

`\haslabel` and `\hasnumber` give no warning, so a macro may ask before it refers:

```texish
\newcommand{\seen}[name]{\if {hasnumber(name)}\autoref{\name}\else\if {haslabel(name)}\nameref{\name}\else elsewhere\fi\fi}
```

What a `\label` names is held by three variables, which a macro may set itself: `currentlabel`, the number, `currentlabeltype`, the word
before it, and `currentlabelname`, the title. `\refstepcounter{order}` steps a counter and sets the first two, to what `\theorder` prints and to
the word that `\ordername` is, if there is one:

```texish
\newcounter{order}
\newcommand{\ordername}{Rule}
\newcommand{\order}[words]{\refstepcounter{order}\par\textbf{Rule \theorder.} \words}
\order{Nobody speaks.}\label{silence}

By \autoref{silence} it is quiet.
```

## Labels in another document

`texish --write-labels part1.labels part1.texish` writes what `part1.texish` has. Another document reads that with
`\input{part1.labels}`, and `\ref` then finds the labels of both. Each line of the file is a `\newlabel{name}{number}{kind}{title}{page}`, with `[part=a]` before the name for a part of a figure, which may also be
written by hand.

## Counters

| Command | What it does |
|---|---|
| `\newcounter{rule}` | a counter, at 0, and the macro `\therule`, which prints it; `\newcounter{rule}[section]` is set back by the counter `section` from the start |
| `\stepcounter{rule}` | adds 1, and sets back those within it |
| `\refstepcounter{rule}` | the same, and a `\label` after it has the number of the rule |
| `\addtocounter{rule}{2}` `\setcounter{rule}{7}` | adds a number, or sets it |
| `\value{rule}` | what it is, `value("rule")` in an expression |
| `\counterwithin{rule}{section}` | the second sets the first back, and `\therule` has the number of the second before its own, 2.1; `\counterwithout` ends that |
| `\counterparent{rule}` | the one that sets it back |
| `\counterexists{rule}` | whether there is one |

A counter belongs to the whole document, whatever group it is changed in. All but `\newcounter` and `\counterexists` are an error where there
is no such counter. Two are there from the start: `page`, the number of the page, and `footnote`, that of the last footnote. To number the
footnotes of each page from 1 use the setting [`footnoteperpage`](pages.md#footnotes-and-notes-in-the-margin), since a page is only known to have ended when text of the next has been read.

A name is that of one counter: a second `\newcounter{rule}` is an error, but for the same one met again, as in a loop. `\therule` may be
defined anew, `\newcommand{\therule}{\Roman{rule}}`, and then it is printed so everywhere. One that you have defined before the counter stays.

`\arabic{rule}`, `\roman{rule}`, `\Roman{rule}`, `\alph{rule}`,
`\Alph{rule}` and `\fnsymbol{rule}` print a counter that is at 4 as 4, iv, IV, d, D and §. They take a number too, `\roman{4}`, and a
variable, which goes before a counter of the same name.

A counter is no variable. `\setcounter{rule}{7}` gives it a value, and `\set rule {7}` does not: that makes a variable `rule` beside it, as
`\newcommand{\rule}{7}` makes a command and `\setlength{\rule}{7pt}` a length. Nor does `rule` in an expression read the counter, which
`value("rule")` does. A parameter, the variable of a loop and any other variable may so have the name of a counter, `table` or `page`. Where
nothing reads the variable, or the counter is a setting of a package, there is a warning:

- `\set page {7}`: `page is a counter, and this does not set it; \setcounter{page}{7} gives it a value`
- `\set tocdepth {1}` before `\usepackage{document}`: `\usepackage{document} makes "tocdepth" a counter, and what the document gave it before is lost; write \setcounter{tocdepth}{1} after the \usepackage`

The limits on [floats](pages.md), `topnumber` and its kin, are settings and counters both, and `\set` and `\setcounter` give them the same value.

## Lists made of the whole document

| Command | What it does |
|---|---|
| `\addlistentry{contents}{1}{\value{rule}}{Nobody speaks}` | adds a line to a list: its level, number and title. The list may be one of your own |
| `\contentsentry{1}{…}{…}` | the same for the list `contents` |
| `\contentslist{rules}{ruleline}` | sets the lines of a list, each by a macro that is given the level, the number, the title and the page. Where nothing is ever filed in the list, texish warns; `\contentslist[optional]{…}{…}` says nothing |
| `\listentries{contents}` | the same for a list of the package `document`, by its macro `contentsformat` |
| `\indexlist{index}{format}` | the lines of a list in the order of the alphabet, each once with all its pages. Of its options `group`, `continued` and `levelsep` name macros: for the heading of a letter, for an entry that goes on in the next column, and for what parts an entry from its subentry. `ranges=marked` leaves pages in a row apart, and `optional` is as for `\contentslist` |
| `\indexterm{…}` | what an entry of an index is filed as |

```texish
\newcommand{\ruleline}[level, num, title, page]{\hbox[to=\hsize]{\num\quad\title\dotfill\page}}
\contentslist{rules}{ruleline}

\addlistentry{rules}{1}{1}{Nobody speaks}The first rule.\vfill\newpage
\addlistentry{rules}{1}{2}{Nobody sleeps}The second.
```

A document makes its table of contents with `\tableofcontents` and its index with `\index` and `\printindex`, all of `document`.
`\filedsource` and `\keptpart` stand in what the engine writes for itself in such lists, and are not for documents.

## The outline and the properties of the PDF

| Command | What it does |
|---|---|
| `\pdfbookmark[1]{title}{name}` | an item in the outline that a reader shows beside the pages, one level down; one deeper than `outlinedepth` is left out. A `\hyperlink{name}{…}` leads here. The name may be left out, which LaTeX does not allow, and stands straight after the title: a group after a space is text. Lines of `contents` are in the outline by themselves; `\addlistentry[outline=false]{contents}…` keeps one out |
| `\hypersetup{pdftitle={The Harbor Bell}, pdfauthor={Ann Reed}}` | the title and the author that the file has; also `pdfsubject`, `pdfkeywords` and `pdfcreator`, and `linkcolor` and `urlcolor`, which are the settings of these names; nothing else. A value with a comma in it stands in braces. In a [project](projects.md) the manifest gives the first two and the keywords |

The language that the PDF says it is in is that of most of its text, by [`\selectlanguage`](fonts.md#languages).

`outlinedepth` is the deepest level that is in the outline, 1, which are the sections. A heading with a star, as `\subsection*{…}`, is in the outline at its level, though it is not in the contents.

## Printing something twice

`\reprint{…}` sets again what has its own place elsewhere, as a title in a running head: without its footnotes, labels and lines in lists.

`\onlyonce{…}` is for what a macro does of that kind: its code is run where the text has its place, and not where that is read for the
contents or set again by `\reprint`, so that what it counts is counted once.

## Text for another place

`\later{…}` is a value: text that is kept where it is written and set where a variable with it is used.

```texish
\newcounter{beat}\setcounter{beat}{2}
\set hint {\later{Two bells are \thebeat{} beats.}}
\setcounter{beat}{4}
\hint{} Four bells are \thebeat.
```

Its own variables, macros, counters and its language are those of the place where it is written, the font and the size those of the place
where it is set, as in an [endnote](packages/document.md#endnotes). `\later[unset={The hint is not printed}]{…}` warns at the end of the document, at the place of
the text, if it has been set nowhere; of several with the same warning it names the first.

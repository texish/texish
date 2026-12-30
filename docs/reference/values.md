# Values, lists and files

The commands that compute and that handle data. How they are used in macros, conditions and loops is told on
[the page of the language](language.md); this one lists them all.

Every command of this page that gives a value may be written as a command, `\nth{\xs}{2}`, and as a function in an expression,
`nth(xs, 2)`; `\filter` and its kin, whose last argument is worked out for each item, only as a command. Items are counted from 1. In a
command a variable is written with its backslash, `{\xs}`. A list or a map may be named without it, `\nth{xs}{2}`; any other word is
a text, which counts as the list of its characters. A name with a backslash that is not set is an error. In an expression a variable is the bare name.

## Variables and macros

| Command | What it does |
|---|---|
| `\set name {…}` `\set name = {…}` | keeps a text as it is written, or what an expression gives; there need be no space around the `=`. The name may have a `_` between its letters, `unit_price`; that of a command may not |
| `\the{…}` | prints what an expression gives |
| `\newcommand{\name}[a, b: value, c=3]{…}` | a macro; see [macros](language.md#macros). An error where there is a command or a variable of the name |
| `\renewcommand{\name}[…]{…}` | replaces one there is |
| `\providecommand{\name}[…]{…}` | makes one only where there is none |
| `\newcommand{\name}[a, b: value, c=3]{…}` | a macro, whether or not there is one of the name |
| `\keep` `\global` | before a `\set`, `\newcommand` and the two like it, `\newcommand`, `\let`, `\addto` or `\mapset`: it holds to the end of the group around the macro, or of the document |
| `\newcommand` | is `\global\newcommand` |
| `\let\new\old` | another name for a command; `\let\new\old` is the same |
| `\addto\name{…}` | puts code at the end of a macro |
| `\UseName{name}` | runs the command whose name is worked out, in a formula a sign too, `\UseName{alpha}` |
| `\inplace\name` | runs a macro as if its body were written here, so that what it sets holds after it; nothing where there is no such macro, as `\inplace{name}` with a name worked out |
| `\newlength{\gap}` `\setlength{\gap}{6pt}` `\addtolength{\gap}{2pt}` | a length, set and added to; `\set gap = {gap + 2pt}` does the same |
| `\detokenize{…}` | its argument as it is written, nothing in it run |
| `\scantokens{…}` | the reverse: reads a text as source. `dir:` is where the files in it are looked for |

## Conditions and loops

| Command | What it does |
|---|---|
| `\if {condition} … \else … \fi` | one of two; `\else` may be left out |
| `\ifx\a\b … \fi` | whether two names mean the same |
| `\for\x{items}{…}` | the body for each item. `\forloop` says where the loop is: `forloop.index`, `.first`, `.last`, `.length`, and `.rindex` from the end |
| `\while {condition} {…}` | for as long as it holds |

A conditional has its `\fi`, and at most one `\else`: one that is never ended is an error at its `\if`, and so is an `\else` or a `\fi`
with no `\if`. Macros may hold a part of one each, `\newcommand{\whenbig}[n]{\if {n > 5}}` and then `\whenbig{7}…\fi`; but the part that is not taken is passed over and not
run, so the `\else` or `\fi` that ends it is written out. What an argument, a value or the body of a
loop holds is whole.

`\done` does nothing, and may close a loop for the eye.

## Numbers

| Command | What it gives |
|---|---|
| `\fixed{3.14159}{2}` | exactly so many places: 3.14 |
| `\minimum{\xs}` `\maximum{\xs}` `\total{\xs}` | of a list |
| `\isnumber{\x}` | whether it is a number, or a text that writes one |
| `\randomint{1}{6}` `\randomreal{0}{1}` | a whole number at random, both ends among them, and any number from the one to just below the other |
| `\randomitem{\xs}` `\shuffle{\xs}` | an item at random, and all of them in an order at random |
| `\randomseed{7}` | begins a series that is the same every time |

[Dates](language.md#dates), `date("2027-05-04")`, are values of their own: `\format{\d}{D MMMM YYYY}` writes one.

`\arabic`, `\roman` and the others that print a number in another way are with [the counters](references.md#counters), `\numeral` with
[the languages](fonts.md#languages). The functions that only an expression has, as `round` and `sqrt`, are listed in
[the language](language.md#numbers-and-lengths).

## Lists

| Command | What it gives |
|---|---|
| `\seq{3 1 2}` | a list of these; an item with spaces stands in braces |
| `\range{1}{5}` | the numbers from one to the other |
| `\words{Ash and Birch}` | the words of a text |
| `\size{\xs}` | how many |
| `\nth{\xs}{2}` `\head{\xs}` `\last{\xs}` `\tail{\xs}` | an item, the first, the last, all but the first; an item past the end is nothing |
| `\slice{\xs}{2}{3}` | from the second, three |
| `\append{\xs}{\x}` `\prepend{\xs}{\x}` `\put{\xs}{2}{\x}` | with one more at the end, at the beginning, or with the second replaced |
| `\concat{\xs}{\ys}` `\reverse{\xs}` `\chunk{\xs}{2}` | two joined, backward, in groups of two |
| `\contains{\xs}{\x}` `\indexof{\xs}{\x}` | whether it is there, and where; 0 is nowhere |
| `\sort{\xs}` | in order: numbers as numbers, words as the language of the document has them |
| `\sort[by=sold, order=descending]{\rows}` | in the order of a field, or of a key: [order and groups](#order-and-groups) |
| `\groupby[by=line]{\rows}` | in groups that have the same there: a list of maps with `key` and `items` |
| `\sortedgroups\x{xs}{text}` | in the order of words, in groups with a letter: a list of maps with `label`, `kind` and `items` |
| `\filter\x{xs}{condition}` `\filter{xs}{_ > 1}` | those for which it holds; without a name the item is [`_`](#the-item-as-_) |
| `\transform\x{xs}{expression}` `\transform{xs}{_ * 2}` | what the expression gives for each |
| `\join{\xs}{, }` | one text, with something between |

Each of these takes the items written out too, `\total{1 2 3}`, `\minimum{3 9 1}`, `\maximum{2pt 1in}`, `\nth{red green}{2}`, as `\for`
does; an item with spaces stands in braces. A single word that names no list is a text, and its items are its characters.
`\size`, `\contains` and `\indexof` ask about a text, and take what is written out as one, spaces and all: `\contains{to be}{o b}`.
A variable with a text of several words stands for the words where a list is asked for, `\join{\line}{-}`; for the commands that
take an item or a part of a text, `\nth`, `\head`, `\last`, `\tail`, `\slice`, `\reverse` and `\put`, it is the text.

```texish
\set xs {\seq{3 1 2}}
\join{\sort{\xs}}{, }; \the{size(xs)} of them, \the{total(xs)} in all; \for\x{\reverse{\xs}}{\x\if {not forloop.last}--\fi}.
```

### Order and groups

`by:` says what `\sort`, `\minimum`, `\maximum`, `\total` and `\groupby` go by. Without it that is the item itself.

| Written | Goes by |
|---|---|
| `by=sold` | the field `sold` of each item, which is a map such as a row of a table |
| `by={line sold}` | the first field, and the second where the first is the same; a name with a space stands in braces, `by={{Unit price}}` |
| `by={_.sold * 2}` | what the expression gives for each item, which is the `_` in it; without a space it needs no braces, `by=_.sold` |
| `by={r -> r.sold / r.days}` | the same, where the item has the name `r` |
| `by={line {-_.sold}}` | several of these, each with a space in it in braces of its own |

```texish
\set stations = {readdata("stations.csv")}
\for\s{\sort[by=line sold, order=ascending descending]{\stations}}{\s.name, \s.line: \s.sold \\ }
\set best {\maximum[by=s -> s.sold * s["Unit price"]]{\stations}}
\best.name\ takes the most. All sell \total[by=sold]{\stations}.
\for\g{\groupby[by=line]{\sort[by=name]{\stations}}}{\the{g.key}: \join{\g.items.name}{, }. }
```

- `order:` of `\sort` is `ascending` or `descending`, one for all or one for each field. Equal items keep the order they had in
  either, and those with nothing there come last.
- What is compared are numbers if all are, a text of digits too; else truth values if all are, or dates if all are; else texts. So 9 is before 10, and
  in a list with `1a` in it all three are texts. Texts go in the order of the language of the document, Évans beside Evans, or
  of the one that `sortlanguage` names; `order=characters`, alone or beside a direction, takes them by their characters.
- `\minimum` and `\maximum` give the item, the first of equals, and nothing of an empty list; `\the{best.sold}` is its field.
- `\groupby` has its groups in the order in which their keys first come. The key of several fields is a list.
- `\column[by=sold]{\stations}` is the list of what each item has there, with nothing where it is empty. A
  [package](#files-and-packages) reads its own options so: `\column[command=curve, option=y, by=\y]{\rows}` names `\curve` and `y:` in its
  messages, and takes one name of several words, `Unit price`, for one field. `\fieldname[by=\y]` is the name of the field, and nothing for a key.
- In an expression a field stands in quotes, `sort(rows, by: "sold")`, and a key as it is, `sort(rows, by: _.sold)`.

#### The item as `_`

`_` is the item in `by:`, and in `\filter`, `\transform` and `\sortedgroups` where they give it no name:

```texish
\set stations = {readdata("stations.csv")}
\for\s{\sort[by=-_.sold]{\stations}}{\s.name }
\join{\transform{\filter{\stations}{_.line = "Hill"}}{MakeUppercase(_.name)}}{, }
\the{total(stations, by: _.sold)} in all.
\for\g{\sort[by={total(_.items, by: _.sold)}]{\groupby[by=line]{\stations}}}{\g.key }
```

- Each `_` is the next item, and there is one item, so it is written once. An expression that needs it twice names it,
  `r -> r.sold / r.days`.
- It belongs to the innermost function around it: above, the first `_` is a group and the second a station.
- It may be an argument in parentheses, `by={MakeUppercase(_.name)}`, and so a macro is called `by={key(_)}`. The braces of a command may hold a
  text, and there a `_` is no item: `by={\key{_}}` is an error that says so, and `by={r -> \key{\r}}` does it with a name.
- In quotes, in a formula and within a name, `unit_price`, a `_` is what it always is.

```texish error
\set stations = {readdata("stations.csv")}
\set best {\maximum[by=_.sold * _["Unit price"]]{\stations}}
```

```text
_ stands for one item each time: name it, r -> r.sold / r.days (line 2, column 34):
\set best {\maximum by:{_.sold * _["Unit price"]} {\stations}}
```

A field that no item has is an error that names those there are:

```texish error
\set stations = {readdata("stations.csv")}
\set best {\maximum[by=sould]{\stations}}
```

```text
\maximum: no item has a field 'sould'; there are name, line, opened, sold, Unit price (line 2, column 12):
\set best {\maximum by:sould {\stations}}
```

## Maps

| Command | What it does |
|---|---|
| `\map{Ash 4 Birch 5}` | gives a map of keys and values; `days["Ash"]` and `days.Ash` are an entry, and `\days.Ash` prints it |
| `\mapset days {Cedar} {6}` | adds or changes one |
| `\mapdel days {Ash}` | takes one out |
| `\keys{\days}` `\values{\days}` | the keys, and the values, as lists |

## Texts

| Command | What it gives |
|---|---|
| `\cat{a}{b}` | two joined; as a function any number, `cat("a", b, "c")` |
| `\MakeUppercase{…}` `\MakeLowercase{…}` | in capitals, in small letters. The fonts, colors and boxes in it stay, and formulas are as they were |
| `\trim{…}` | without spaces at its ends |
| `\split{a,b}{,}` | the parts between a sign |
| `\replace{text}{from}{to}` | every place where a text occurs |
| `\startswith{text}{part}` `\endswith{text}{part}` | whether it does |
| `\repeat{ab}{3}` | ababab |
| `\characters{…}` | its characters as a reader sees them, an accent with its letter |
| `\ord{A}` `\chr{65}` | the number of a character in Unicode, and the character |
| `\nearname{written}{\names}` | the name that somebody may have meant, for a message |

## Files and packages

| Command | What it does |
|---|---|
| `\usepackage{box}` | loads a package, once: one that came with texish, or `box.texish` beside the document; `\usepackage{box, math}` loads two. A package takes no options: its settings are given after it. `\usepackage{./box}` looks beside the document first. A [project](projects.md#packages-in-a-folder) can have packages in folders |
| `\input{chapter1}` | reads a file as if it stood here, `chapter1` or `chapter1.texish` |
| `\whenused{box}{…}` | runs code when that package has been loaded, or never |
| `\readdata{stations.csv}` | what a file of data holds, CSV, TSV, JSON, JSONL or SIFT; see [data from a file](language.md#data-from-a-file) |
| `\datarows{\names}{fields}` | the same written in the document |
| `\readbibtex{refs.bib}` | the works in a file of BibTeX, as a map, for the package [`bibliography`](https://github.com/texish/bibliography/blob/v1.0.0/README.md) |
| `\usfm{john.usfm}` | sets a book of Scripture; it needs the package [`usfm`](https://github.com/texish/usfm/blob/v1.0.0/README.md). With `usfmintro` 0 its introduction is left out |

## Environments

| Command | What it does |
|---|---|
| `\begin{name}` … `\end{name}` | sets what stands between in an environment, which is a group |
| `\newenvironment{name}[a, b=3]{begin}{end}` | makes one, with the parameters of a [macro](language.md#macros), or a number of them. Both codes have them, as they were given to `\begin`. `\newenvironment[endinpar]{name}…` lets the end code run in the last paragraph |
| `\renewenvironment` | changes one there is |
| `\newrawenvironment{name}{code}` | one whose body is not run: the code finds it as text in `rawbody`, and the directory of its file in `rawdir` |
| `\renewrawenvironment` | changes such a one |

```texish
\newenvironment{remark}[who]{\par\textbf{Note.} }{ \textit{\who}\par}
\begin{remark}{Ann}
The gate does not close.
\end{remark}
```

## Hooks and messages

| Command | What it does |
|---|---|
| `\AddToHook{name}{…}` `\UseHook{name}` | adds code to a list, and runs all of it, for packages that leave a place for others |
| `\typeout{…}` | prints a line where texish runs |
| `\warning{…}` | prints a warning with the place |
| `\error{…}` | stops with a message |
| `\errorat{\text}{5}{…}` | the same, at the fifth character of what a parameter `<text>` was given |
| `\warningat{\text}{5}{…}` | a warning at that place |
| `\codesyntax` | in a package: spaces and line ends in what follows are only layout |

## Other names

Some commands have a second name, which does the same:

| Name | Also |
|---|---|
| `\textbf` `\textit` `\textsl` `\textsc` | `\textbf` `\textit` `\textsl` `\textsc` |
| `\textsf` `\textrm` `\texttt` `\em` | `\textsf` `\textrm` `\texttt` `\em` |
| `\vspace{…}` `\hspace{…}` | `\vspace` `\hspace`, whose length may stand without braces |
| `\input` `\usepackage` | `\input` `\usepackage` |
| `\clearpage` `\-` `\/` | `\clearpage` `\-` `\/` |
| `\selectlanguage` `\foreignlanguage` `\languagename` | `\selectlanguage` `\foreignlanguage` `\languagename` |
| `\begin{multicols}` `\begin{landscape}` | `\begin{multicols}{n}…\end{multicols}` `\begin{landscape}…\end{landscape}` |
| `\typeout` `\UseName` `\AddToHook` `\UseHook` | `\typeout` `\UseName` `\AddToHook` `\UseHook` |
| `\MakeUppercase` `\MakeLowercase` | `\MakeUppercase` `\MakeLowercase` |
| `\verbatiminput` `\nolinkurl` `\addlistentry` | `\verbatiminput` `\nolinkurl` `\addlistentry` |
| `\hypersetup{pdftitle={…}}` | `\hypersetup{pdftitle={…}}` |
| `\linethickness` in a drawing | `\linewidth` |

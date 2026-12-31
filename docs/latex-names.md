# LaTeX's names

The design for giving texish LaTeX's names, and LaTeX's way to write arguments and options. What was asked for is in
[requests](requests.md#latexs-names-for-what-comes-from-plain-tex-or-latex); the typefaces of a document have
[a design of their own](document-typefaces.md), and this one leaves their commands to it.

```texish
\usepackage{document}
\geometry{margin=1in, paper=a5paper}

\newcommand{\bell}[name, beats: value, color=navy]{\textcolor{\color}{\name} rings \the{beats * 2}}

\bell{Ash}{4}. \bell[color=firebrick]{Birch}{n + 2}.\vspace{6pt plus 2pt}
\rule{60pt}{1pt} \includegraphics[width=0.5\linewidth]{bell.png}
```

**LaTeX's form wins where the choice is arbitrary, and only there.** texish does not recreate LaTeX. Each difference is tested by this:

| The difference is | Then | As |
|---|---|---|
| arbitrary: a name, the order of arguments, the spelling of an option | LaTeX's, also where ours is the prettier | `\textbf`, `{r}{120pt}` of `wrapfigure`, `[name=value]`, `true` |
| one where texish is better on its merits | texish's stays | parameters with names, expressions, `//` for comments, errors at their place |
| a command of LaTeX that does something weaker or stranger | LaTeX's name, texish's behavior | `\vspace` at the head of a page stays; `\fontsize` works at once |

Three rules follow, all decided: the present names are removed, with no aliases; a command takes LaTeX's arguments with its name; a name
of plain TeX goes where LaTeX has its own (`\vspace`), and stays where it has none (`\kern`, `\hbox`).

## 1. What is renamed

### How the list was made

`tools/docs-commands.zsh` asks the engine for its commands, by trying each word of its source, and adds the signs of formulas and the settings. It was run
with texish 0.0.4 and agrees with [the index](reference/commands.md): 1186 commands and signs, 149 settings. 30 environments were found by opening each
name that LaTeX, amsmath and longtable have, and by the places in the source that register one. The names in the packages are those defined in their files.

Each name was then looked up in TeX itself with `\ifcsname`: in plain TeX, in LaTeX with the class `article`, and with each of some forty packages loaded, among them
amsmath, amssymb, mathtools, amsthm, graphicx, xcolor, hyperref, booktabs, longtable, geometry, multicol, natbib, babel. What a name means in the packages that
are not installed here (siunitx, lettrine, wrapfig, needspace, cancel, glossaries, biblatex) is from their documentation. A name
that LaTeX lacks was compared by what it does.

| Of the engine | Commands and signs | Settings | Environments |
|---|---|---|---|
| renamed | 34 | 3 | 0 |
| goes with [the typefaces](#what-the-typefaces-take) | 6 | 6 | 0 |
| keeps its name, and its arguments change | 34 | 0 | 0 |
| kept, LaTeX has the same | 700: 515 signs of formulas, 20 commands that are a sign, 165 others | 55 | 29 |
| kept, plain TeX has it too | 159, of which 12 write their options or names in another way | 2 | 0 |
| kept, texish's own | 253, of which 67 write their options in brackets or a name in another way | 83 | 1, `code` |
| together | 1186 | 149 | 30 |

Two environments are new, `multicols` and `landscape`, which were commands. Of the packages in the engine:

| Package | Public names | Renamed | Arguments change | LaTeX's or plain TeX's already | texish's own |
|---|---|---|---|---|---|
| `base` | 72 | 0 | 0 | 34 | 38 |
| `document` | 303 | 39, of which 22 are `\dropcap` and its settings | 5 | 53 | 206 |
| `drawing`, `blocks`, `currentlabel` | 20 | 0 | 1, `\levelwords` | 0 | 19 |
| `typefaces` | 2, `\docfont`, `\headingfont` | with the typefaces | | | |

### The engine's commands

| Now | Then |
|---|---|
| `\bold{x}` `\italic{x}` `\slanted{x}` `\smallcaps{x}` | `\textbf{x}` `\textit{x}` `\textsl{x}` `\textsc{x}` |
| `\mono{x}` `\sans{x}` `\serif{x}` | `\texttt{x}` `\textsf{x}` `\textrm{x}` |
| `\emshape` | `\em` |
| `\vskip 6pt plus 2pt` | `\vspace{6pt plus 2pt}` |
| `\hskip 6pt` | `\hspace{6pt}` |
| `\include{part.texish}` | `\input{part}` |
| `\use{box}` | `\usepackage{box}`, also `\usepackage{box, math}` |
| `\def name … {…}` | `\newcommand{\name}[…]{…}`, `\renewcommand`, `\providecommand`: [section 3](#3-defining-commands) |
| `\gdef` | `\global\newcommand`, `\global\renewcommand` |
| `\eject` | `\clearpage`: it sets the figures that wait, which is what LaTeX's does |
| `\softhyphen` `\italiccorrection` | `\-` `\/` |
| `\language{fr}` `\foreign{de}{…}` `\thelanguage` | `\selectlanguage{fr}` `\foreignlanguage{de}{…}` `\languagename` |
| `\columns gap:18pt {2}{…}` | `\begin{multicols}[gap=18pt]{2}…\end{multicols}`; `balance:off` is `multicols*` |
| `\landscape{…}` | `\begin{landscape}…\end{landscape}` |
| `\message{…}` | `\typeout{…}` |
| `\usename{name}` | `\UseName{name}` |
| `\addtohook name {…}` `\usehook name` | `\AddToHook{name}{…}` `\UseHook{name}` |
| `\upcase{…}` `\downcase{…}` | `\MakeUppercase{…}` `\MakeLowercase{…}`, in an expression too |
| `\verbatimfile{log.txt}` | `\verbatiminput{log.txt}` |
| `\breakaddress{…}` | `\nolinkurl{…}` |
| `\image{bell.png}` | `\includegraphics{bell.png}`, which does the same without options |
| `\pdfinfo{title}{…}` | `\hypersetup{pdftitle={…}, pdfauthor={…}}`, with `pdfsubject`, `pdfkeywords`, `pdfcreator`, `linkcolor`, `urlcolor` and no others |
| `\linewidth{1pt}` in a drawing | `\linethickness{1pt}`; `\linewidth` is the length alone |
| `\addcontentsline{contents}{1}{4}{…}` | `\addlistentry{contents}{1}{4}{…}`; `\addcontentsline{toc}{section}{…}` is a command of `document`, [below](#the-package-document) |

A box of ink, `\vrule width:60pt height:1pt depth:0pt`, is `\rule{60pt}{1pt}`, or `\rule[-2pt]{60pt}{1pt}` for one that is lowered. `\vrule` stays for the line that is as high as
what is around it: without a `depth:` it goes down as far as the line does, so such a one is no `\rule`.

What the new names do that the old ones did not: `\input` finds the file without its `.texish`; what is after the braces of a length or a glue is text, `\vspace{6pt} plus 2pt`;
`\nolinkurl` reads its address as `\href` does, so that `//` and `%` are themselves; `\MakeUppercase` leaves a formula as it is.

### Commands whose arguments change

| Now | Then |
|---|---|
| `\geometry margin:1in paper:a4 landscape:on` | `\geometry{margin=1in, a4paper, landscape}`; `paper=a4paper` too |
| `\includegraphics width:3in {…}` | `\includegraphics[width=3in]{…}`, the one form |
| `\parbox pos:t height:80pt {120pt}{…}` | `\parbox[t][80pt]{120pt}{…}`, and `[pos=t, height=80pt]` |
| `\fontsize{11}`, then `\set baselineskip {13}` | `\fontsize{11}{13}`, and `\fontsize{11}` where the lines are to be 1.2 times that |
| `\color[0.5]{navy}`, and the six commands like it | `\color[opacity=0.5]{navy}` |
| `\frac left:( right:) rule:0pt {a}{b}` | `\frac[left={(}, right={)}, rule=0pt]{a}{b}` |
| `\hline thickness:2pt`, `\toprule thickness:2pt` | `\hline[2pt]`, `\toprule[2pt]`; `[thickness=2pt]` too |
| `\rowcolors{white}{pink}` | `\rowcolors{1}{white}{pink}`: the row from which they begin. The colors go by the number of the row, odd and even; before a table it is that of the table, which is where LaTeX has the command, and at the start of a row that row is 1 |
| `\tabular width:200pt {l X}` | `\begin{tabular}[width=200pt]{l X}` |
| `\pdfbookmark level:2 {…}` | `\pdfbookmark[2]{…}{name}`: the name is one that `\hyperlink` can lead to. It may be left out, and stands straight after the title |
| `\addvspace more:4pt {12pt}` | `\addvspace[more=4pt]{12pt}` |
| `\hyperlink optional:on {bell}{…}` | `\hyperlink[optional]{bell}{…}` |
| `\alph{\value{enumi}}` | `\alph{enumi}`: `\arabic`, `\roman`, `\Roman`, `\alph`, `\Alph` and `\fnsymbol` take the name of a counter. A number is still taken: no counter begins with a digit |
| `\newcounter{line}`, `\counterwithin{line}{page}` | `\newcounter{line}[page]` as well |
| `\newlength{gap}` `\setlength{gap}{6pt}` | `\newlength{\gap}` `\setlength{\gap}{6pt}`; `\setlength{\parindent}{0pt}` is so already |
| `\newenvironment name a [b:3] {…}{…}` | `\newenvironment{name}[a, b=3]{…}{…}` |
| `\text to:3cm {…}` | `\text[to=3cm]{…}` |

`\set name {…}` stays as it is: it is the language's own, and `\setlength` is there beside it for lengths.

**What plain TeX brings keeps its name, and has its options in brackets**, as every command: `\hbox[to=3cm]{…}`, `\vrule[width=1pt]`, `\halign[to=\hsize]{…}`, `\vsplit a [to=100pt]`.
TeX's own `\hbox to 3cm{…}` would be a second way to write options, for a handful of commands that few who know LaTeX write. It gives an error that shows
the form in brackets, as it gives one today that shows the colon.

`\let\new\old` has both names with a backslash; `\let\new=\old` is taken too. `\setbox a \hbox{…}`, `\copy a`, `\wd a` stay.

### texish's own commands

They keep their names, and their options move into brackets: `\rect name:a radius:4 {5 15 50 30}` is `\rect[name=a, radius=4]{5 15 50 30}`, `\sort by:sold {\rows}` is
`\sort[by=sold]{\rows}`. A command that takes the name of a command takes it with its backslash: `\addto\sectionstyle{…}`, as babel has its `\addto`, and `\inplace\boxstyle`.

These have options: `arc arcn arrange arrow arrowhead at beginfloat beginminipage bend beside carryover circle closeup codefile coil column connector contentsentry contentslist
curlybrace cutout dash ellipse fade fadebox fence fieldname fontglyph glyph grid group groupby hatch indexlist line lineargradient marginalnote maximum
minimum numeral offsetpath path perspective picture polygon polyline radialgradient readdata readgeojson rect rotate scale sort spline stepmark subpath textonpath
textoutline textpath total usebitmap warp wavyline zigzag`, and `scantokens` and `shipout` of TeX's.

### Settings

| Now | Then |
|---|---|
| `\global\set pageno {7}` | the counter `page`: `\setcounter{page}{7}`, `\value{page}`, `value("page")` |
| `\global\set footnoteno {0}` | the counter `footnote`: `\setcounter{footnote}{0}` |
| `\set raggedbottom {1}`, `{0}` | `\raggedbottom`, `\flushbottom`. Today `\raggedbottom` prints a 0 |

The other settings are the parameters of TeX under TeX's names, those of LaTeX under LaTeX's (`tabcolsep`, `fboxsep`, `textfloatsep`, `bottomfraction`), and texish's own.
`hsize` and `vsize` stay: LaTeX has several names for what is one length here, and `\textwidth`, `\columnwidth` and `\textheight` are read as before and may be set with `\setlength`. `\linewidth` is set so too, and read it is the width of the lines where it stands, less in a list or a quotation.

### The package `document`

| Now | Then |
|---|---|
| `\itemizelabeli` … `iv`, `\enumeratelabeli` … `iv` | `\labelitemi` … `iv`, `\labelenumi` … `iv` |
| `\bibliographyname` | `\refname`, in `book` too |
| `\listoffiguresname` `\listoftablesname` | `\listfigurename` `\listtablename` |
| `\seealsoname` `\acronymsname` | `\alsoname` `\acronymname` |
| `captionabove` `captionbelow` `itemlabelsep` | `abovecaptionskip` `belowcaptionskip` `labelsep` |
| `\dropcap lines:3 {O}{nce}` | `\lettrine[lines=3]{O}{nce}`; its settings follow, `lettrinelines`, `\lettrinestyle` |
| `\begin{wrapfigure} side:right width:120pt shape:circle` | `\begin{wrapfigure}[shape=circle]{r}{120pt}`; `wraptable` too |
| `\begin{thebibliography}` | `\begin{thebibliography}{99}`, whose argument is the widest label |
| `\addcontentsline{contents}{1}{4}{…}` | `\addcontentsline{toc}{section}{…}`, with `lof` and `lot`; `[number=4]` gives it a number |
| `\printindex note:{…}` `\datatable columns:{…} {…}` | `\printindex[note={…}]` `\datatable[columns={…}]{…}` |

The names of [the pattern](styling.md#the-names), `sectionabove`, `\captionstyle`, stay. They can be guessed, which is a merit and no matter of taste.
Only a measure that is exactly one of LaTeX's has LaTeX's name.

### What the typefaces take

`\typeface`, `\font`, `\loadfont`, `\fontfeatures`, `\sfdefault`, `\ttdefault` and the settings `monofont`, `monoscale`, `codefont`, `verbatimfont`, `codefeatures`, `verbatimfeatures`
become `\setmainfont`, `\fontspec`, `\setmonofont` and the like of [the other design](document-typefaces.md#3-the-commands). Those are there, beside these, and read their options by
the rules of [section 2](#2-options). `\newfontfamily` and its kin define a name by the rules of [`\newcommand`](#3-defining-commands), with `\renewfontfamily` in the message for a name that is taken.
There is no `\fontfamily`. `\selectfont` is still to come: it does nothing, and lets `\fontsize{11}{13}\selectfont` work as written.

### The doubtful ones

| Name | Decided | Why |
|---|---|---|
| `\upcase` | `\MakeUppercase` | the name is arbitrary. LaTeX's keeps `\textbf` in its argument, and ours sets a plain text; piece 3 makes it keep the fonts where it is set in the text |
| `\breakaddress`, `\image`, `\pdfinfo`, `\message` | renamed | each has a command in LaTeX with the same purpose, and `\pdfinfo` is something else there |
| `\columns`, `\landscape` | environments | LaTeX has them so, and a body of many pages is better in one |
| `\dropcap` | `\lettrine` | the same arguments in the same order |
| `pageno`, `footnoteno` | counters | the engine sends a writer of `\setcounter{page}` to `pageno` today |
| `code`, `\codefile` | kept | LaTeX has no one name: listings and minted differ, and texish's follows neither |
| `\error`, `\warning` | kept | `\PackageError` takes the name of a package and a help text; ours shows the place |
| `\addto` | kept | it adds to macros with parameters, which `\g@addto@macro` cannot |
| `\setbox`, `\copy`, `\box`, `\unhbox`, `\wd` | kept, as TeX's `\hbox` | they take boxes of every kind. `\usebox` and `\sbox` do for one kind of box what `\copy` and `\setbox` do for all |
| `\over`, `\atop`, `\matrix`, `\eqno`, `\halign`, `\raise` | kept | they do more than a command of LaTeX, or something else than one |
| `\nobreak`, `\allowbreak`, `\penalty` | kept | LaTeX has them too; `\nolinebreak[n]` and `\pagebreak[n]` are requests with a strength, a feature of its own |
| `\topinsert` and its kin, `\mark`, `headline`, `footline` | kept as plain TeX's | LaTeX has environments and page styles in their place, no other name |
| `\frac` with fences | kept | `\genfrac{(}{)}{0pt}{1}{n}{k}` says it by position and number |
| `sectionsnumbered` | kept | LaTeX's `secnumdepth` counts levels, which is a feature more |

## 2. Options

**There is one form in the whole language: `[name=value, name=value]`.** It is that of built-in commands, macros, environments and texish's own commands.
`name:value` goes. For the reader it is also the better form: the brackets show where the options begin and end, a
value with spaces needs no braces, and a word of the text is never an option by accident, `12:30` or `note: words`. Macros, `\includegraphics`, lists and listings read brackets today.

```texish
\sort[by=sold, order=descending]{\rows}
\hbox[to=hsize / 2 - gap]{half a line\hfil less a gap}
\begin{exam}[title=Bells, and how they ring, points={2, 3}]
\setmainfont{Harbor-Regular.otf}[
  BoldFont=Harbor Bold,
  RawFeature={+swsh, -kern},
]
```

**The rules:**

1. **A comma parts two options**, and only a comma. A comma in braces, in parentheses, in brackets or in a formula `$…$` parts nothing, `max(a, b)`. A parenthesis
   without its partner counts for nothing, `label=a), start=3`. A comma that neither a name with `=` nor the name of a switch follows belongs to the value
   before it, so `title=Bells, and how they ring` is one title, and `margin=1in, landscape` is two options. One may stand after the last option.
2. **The first `=` ends the name.** The rest is the value, `by=r -> r.line = "Coast"`. White space around name and value does not count. A line may end anywhere; a blank line in brackets is
   an error at the `[`.
3. **Braces around a whole value hold what would be misread**: a comma before a name with `=`, a bracket without its partner, an empty value. They are no part of it.
4. **Brackets in brackets are counted**, so `xs[1]` and `\sqrt[3]{x}` may stand in a value. Today the first `]` ends it all.
5. **The option says how it is read, not the sign.** One for a number or a length takes a calculation, with braces or without: `width=0.5\linewidth`, `width=hsize / 2`. One
   for a text takes the text. So the `=` in brackets does not mean "computed", as it does in `\set n = {…}`; it only parts name and value.
6. **A switch is `true` or `false`**, as in LaTeX and in expressions, and its name alone is `true`: `\geometry{landscape}`, `twoside=false`. `on` and `off` go.
7. **An option that is itself a list of names with values** is written in the same way, in braces: `types={sold=number, opened=date}`. Lists of the language keep their spaces, `columns={name sold}`.

**What has no name is the value of the first option**, `\section[Short]{…}`, `\toprule[2pt]`, `\begin{figure}[ht]`. It stands first in the brackets, and options may follow it: `\beginfloat[ht, kind=figure]`. Several
brackets fill several options in their order, `\makebox[60pt][r]{…}`. Text that begins like an option is put in braces: `\item[{width=3}]`. A command says whether
it has such an option at all. If not, or where the name is nearly one of its options, a name that it does not know is an error with what it takes. A first option that is free text, as a macro's is, takes
`x = 3` as that text; where the macro has no other option it takes all that is in the brackets, `\begin{enumerate}[label=(\alph*), start=3]`. An option given twice is an error, in one bracket or in two.

**Where brackets stand.** Named options stand after the name of the command; those that a command declares after an argument, stand there: `\newtheorem{lemma}[theorem]{Lemma}`, `\setmainfont{…}[…]`.
There named options may stand in either place.

**A `[` that is text.**

- Before an argument in braces, a `[` after spaces or a line end is an option, as in LaTeX. No text can stand there.
- After the last argument it is one only if it stands straight after the brace, so `\bell{Ash} [sic]` is text. After a command that sets nothing, as `\setmainfont`, there may be white space before it.
- After a command without arguments (`\item`, `\\`, `\toprule`, `\printindex`) white space may stand before it, as in LaTeX. `\item {[x]}` sets a bracket. A bracket is read only while an option without a
  name is left for it: `\item[a] [b]` sets `[b]`.
- **`\hline` has its bracket straight after it**, `\hline[2pt]`, since the row that comes next may begin with one, `\hline [a] & b`. So has `\\` in a formula, where a row may begin with an interval, `\\ [0, 1]`.
- **Where an argument is wanted and the command takes no options, a `[` is an error**: `\marginpar takes no options in brackets here; a bracket itself is written {[}`. LaTeX's `\marginpar[left]{right}` and
  `\framebox[60pt]{x}` print a bracket today, and say nothing.

**`\begin{name}[…]{…}`** follows the same rules, as the command `\name` would.

**Packages** take no options: `\usepackage[draft]{box}` is an error that says that the settings stand after it. The options of a package's commands are those of its macros, by these rules.

**In an expression an option is written with a colon in the parentheses of a function**, `numeral(15, in: "hebrew")`, `sort(rows, by: _.sold)`. It is the one place where the form in brackets cannot
work: `=` compares there. A command in an expression has its brackets, `{\numeral[in=hebrew]{15}}`. After a variable, and after a macro that takes no options, `[1]` stays the index. What follows the brackets of a macro without arguments has a space before it, `\gap[2] + 1`.

**The colons that go otherwise.** `\newenvironment name endinpar:on …` is `\newenvironment[endinpar]{name}…`. `\scantokens dir:…` is `\scantokens[dir=…]`.

What it costs: two signs more for a single option, and braces around `(` or a comma where they were not needed. What goes from the engine: the rules for a word that may be an option or text, `checkOption`, `bareOption`,
the look ahead for arguments in braces and the joining of `0.5\hsize`, in `texish/lang/arguments.avin` and `quantities.avin`.

## 3. Defining commands

```texish
\newcommand{\TheBell}{The bell}                                  // no parameters
\newcommand{\bell}[name, color=navy]{\textcolor{\color}{\name}}  // an argument, and an option
\newcommand{\sq}[x: value]{\the{x * x}}                          // an argument that is computed
\renewcommand{\figurename}{Fig.}
```

**What the command takes stands in brackets after its name, by name.** This is the main form, and the one the reference teaches.

| In the brackets | Is | Now |
|---|---|---|
| `name` | an argument, given in braces | `name` |
| `color=navy` | an option with what it is by itself; `short=` is empty by itself | `[color:navy]`, `[short:]` |
| `beats: value` | an argument that is an expression, computed at the call | `beats=` |
| `pad: value = 3pt` | an option that is | `[pad=3pt]` |
| `at place=middle` | an option `at=` that is `\place` in the body | `[at place:middle]` |
| `code: verbatim` | an argument that is read as it is written | `<code>` |
| `site: address` | the same, with the commands in it carried out | `<site=>` |
| `*`, first | a star after the command; `\star` in the body is 1 or 0 | `*` |

The order of the list is that of the call. An option declared before an argument is given before it, and by its name it may stand in the brackets that are the first after the command in any case; without its
name it stands where it was declared.
The signs `:` and `=` do each one thing here: `:` says what kind it is, `=` what it is by itself.

- **Every comma parts two parameters**, and one may stand after the last. So a default with a comma in it has braces, `sep={, }`.
- A name has letters, and `_` between them, which an expression reads. A digit is an error, since `\x1` would be `\x` and a 1. A name that is there twice is an error, `star` beside a star too.
- **`loud=false` and `loud=true` declare a switch, whose value is `true` or `false`** and no text, so `\if {\loud}` asks for it, `\if {loud}` as well.
  `loud: switch = rings` declares one that has what a setting says until a call gives it.
- What is read as it is written is an argument and never an option.
- What a definition does stands in braces. A word there is an error that shows the brackets, since `\newcommand{\greet} person {…}` would define `\greet` as "person".
- `\newcommand*` is an error that says to leave the star out: in LaTeX it forbids a paragraph in an argument, which nothing here does.

`\newcommand\bell[…]{…}`, without the braces, is the same. The name may be a parameter that holds a name, `\newcommand{\name}{…}` in a macro with a parameter `name`, as `\def\name` today.

### `\newcommand`, `\renewcommand`, `\providecommand`

**`\newcommand` refuses a name that has a meaning**, `\renewcommand` one that has none, and `\providecommand` defines only where there is none. `\def` took any name, so `\def sectoinstyle {…}` defined a macro that nobody runs, and `\def size {…}` broke
every package that uses `\size`; both without a word. So:

- `\newcommand{\size}{…}`: `there is a command \size already, of texish; \renewcommand{\size} replaces it`. For a macro the message says the place where it was defined.
- `\renewcommand{\sectoinstyle}{…}`: `there is no command \sectoinstyle to replace; did you mean \sectionstyle?`
- **The same definition once more is no error**, as with `\newenvironment` today: a package may be read twice, and a loop defines in each turn what is written in it.
- **In a macro, only what the same call has defined counts, and what texish itself has.** A definition there ends with the macro, so a name that the document has too is hidden for a moment and not lost. Without this a
  package would break in the document that happens to have a `\row`. With `\keep` or `\global` before it, the names outside count.
- That holds for the code of an environment and of a hook too. `\renewcommand` in a macro replaces, and `\providecommand` finds, what can be seen there, from outside as well.
- A macro that defines what it is given, with `\global`, is no loop: the same name with other contents is refused.
- **A macro that texish runs, `\headline`, `\thepage`, `\rubystyle` and the seven others, has a meaning from the beginning**, so it is `\renewcommand{\headline}` that defines it. Else `\newcommand{\headline}` for a macro of one's own would change
  every page without a word.
- A variable counts as a meaning. `\newcommand` for a setting, or `\set` for a command, is the error that it is today.
- A letter with an accent is a command, `\b`, `\d`, `\v`, and refused, as in LaTeX. 193 of the 4357 definitions in our sources replace a command of the engine, most of them such a letter in a test.

`\newenvironment{name}[…]{begin}{end}` and `\renewenvironment` have the same parameters, in both codes; `\newrawenvironment{name}{code}` too, without parameters.
Until the old form goes, a name without braces has its parameters one after another, and so has one in braces where they cannot be a list: a parameter without brackets, two pairs of brackets, or a colon before a default, `[b:3]`.

`\def` and `\gdef` go. `\let` stays, since `\NewCommandCopy` is longer and no better known. `\keep` and `\global` stand before `\newcommand`, `\renewcommand`, `\providecommand`, `\let`, `\addto` and `\set`. In LaTeX
`\global\newcommand` does not work; here it does what it says.

### Numbered parameters

`\newcommand{\greet}[2][Ann]{#1 greets #2}` works as written, called `\greet[Bob]{Eve}` or `\greet{Eve}`. **A number in the brackets makes it a definition by numbers**: so many parameters, `#1` to `#9`, of which the first is an option if a second pair of brackets follows.
The same holds for `\newenvironment{aside}[1]{…}{…}`. They are texts, as a plain parameter is: in an expression `#1` is a number if it is written as digits, and is not computed. What wants a value, a second option or an option with a name uses names.

`#` is an ordinary character in texish, and stays one everywhere but in the body of a definition by numbers. There:

- `#1` to `#n` are the arguments, also in an address, `\href{https://doi.org/#1}{…}`, and in the braces of an expression. A number beyond n is an error.
- **`#` and six hexadecimal digits is a color**, `\textcolor{#14213d}{#1}`, and no parameter 1 before `4213d`. In LaTeX a color is not written so.
- `##` is a `#`. So `##1` is the parameter of a definition by numbers inside of this one. With names nothing is doubled.
- `#` before anything else is itself, before a 0 too. Seven such digits are no color, nor are six with a letter after them.
- What `\verb` and `\code` have is as it is written.

The option of such a definition has no name, so what is in its brackets is all its text, `\greet[a=1, b=2]{Eve}`.

In a body without numbers `#` is as in the text, with one check: `#1` alone, a single digit, is an error: `#1 is no parameter here; \newcommand{\greet}[1]{…} has one, and \#1 is the text`. LaTeX refuses it too, and today it is printed. Inside a definition by numbers in that body it is that one's.
There `##1` is an error that says to write `#1`: only a definition by numbers around it halves the signs.

**What it costs the engine**: one step when a definition is read, which replaces the signs with parameters named `#1` to `#9`, names that nobody can write otherwise; after it nothing differs, neither calls, scopes nor messages. The addresses that are kept as written have
to be filled in, as `\href` does already. It adds four rules to the language, for one kind of body.

## 4. Clashes

Every new name was looked up in the engine and in all packages, and every name of texish in LaTeX. Two of the new names are in use in the engine: `\landscape`, which becomes the environment, and `raggedbottom`, a setting that becomes a command.
No package defines a command or a variable with one of them. Several have a parameter `rule`, `note` or `num`. That is no clash: in the body the parameter goes before the command, as with any name.

**The same name with other arguments or another meaning.** The middle column is what happens today to what LaTeX's users write.

| Written | Today | Then |
|---|---|---|
| `\color[HTML]{14213d}`, `\textcolor[rgb]{…}` | the `[HTML]` is passed over without a word, `[rgb]` is an error about something else | an error that shows `\color{#14213d}` and `\rgb`; the opacity has a name |
| `\addcontentsline{toc}{section}{Preface}` | an error about `\section` | works |
| `\theoremstyle{definition}` | prints "definition" | works, for the theorems made after it, and the option `style` goes. The style of all theorems, which had the name, is `\theorembodystyle` |
| `\newtheorem{lemma}[theorem]{Lemma}`, `…{Theorem}[section]` | an error that shows `shares:` | works |
| `\begin{thebibliography}{99}` | prints 99 | works |
| `\raggedbottom` | prints 0 | works |
| `\newcounter{sub}[section]` | prints [section] | works |
| `\arabic{section}` | an error | works |
| `\rowcolors{1}{white}{pink}` | an error | works |
| `\linewidth{1pt}` | the pen of a drawing | `\linethickness`, as in LaTeX's pictures |
| `\number{1500}` of `units` | TeX's `\number` is something else | `\num`, of siunitx |
| `\vspace*{2in}`, `\hspace*{6pt}` | | the star is taken. A space at the head of a page stays without it, so it adds nothing to `\vspace` |
| `\include{part}` | reads the file | gone. The message says that `\input` reads it, and `\clearpage` before it begins a page |

**The same name for something else, and left so**, since texish's is a different thing and a good one. The reference says it at each:

| Name | In texish | In LaTeX |
|---|---|---|
| `\vspace` in the midst of a paragraph | ends it | puts the space under the line |
| `\fontsize` | works at once | waits for `\selectfont` |
| `\put`, `\line`, `\circle`, `\picture` | a function of lists, and drawings with coordinates in braces | the environment `picture` |
| `\path`, `\rotate`, `\split`, `\column` | a path, a turn, functions | an address, an environment of rotating, one of amsmath, one of beamer |
| `\if {…}` | takes a condition | compares two tokens |
| `\repeat`, `\fill` | a function; the color of areas | the end of a `\loop`; a length |
| `\footnote[*]{…}` | a mark | a number |
| `\part` of `book`, `\paragraph`, `\cite` | as in LaTeX | |

`\bf`, `\it`, `\sc`, `\tt` are in neither: LaTeX's own guides have advised against them for thirty years. The message says `\bfseries`.

## 5. Messages for the names that went

**Worth having.** They cost a line each in `insteadOfCommand` of `texish/lang/misspelling.avin`, which does this for `\calc` already, and they are asked only when a name is unknown:

```text
Unknown command: \bold; it is \textbf{…}
Unknown command: \def; a command is defined with \newcommand{\greet}[…]{…}, and replaced with \renewcommand
Unknown command: \vskip; it is \vspace{…}
```

- One for each name that is removed, of the engine and of `document`: about 60. A removed setting has one where it is set.
- `name:value` straight before an argument: `options stand in brackets: \hbox[to=3cm]{…}`, with the document's own words in it.
- One for what LaTeX has and texish writes otherwise: `\documentclass`, `\begin{document}`, `\[`, `\(`, `\foreach`, `\bf` and its kin. `\usepackage` of a package whose work the engine does (graphicx, xcolor, amsmath, hyperref, booktabs, geometry, longtable, inputenc and some
  fifteen more) says so: `graphicx: images are in texish itself; leave the line out`.
- A document may define any of these names itself, `\newcommand{\bold}…`. Nothing is reserved.

The table is for people who know texish, so its first part can go with version 1.

## 6. The conversion

`tools/convert-names.py` does it. It parts a source into commands, groups and text, learns all macros from their definitions in the packages and the files read, in the old form and in the new, and then rewrites. What it cannot decide
it leaves and lists on stderr with file, line and reason, and a person does those. `--dry` shows the changes and writes nothing. **The list of the first run is to be kept**: what was changed and has to be looked at is not listed by a second one.

**What it does by itself:**

- the names, in text, in expressions (`upcase(` to `MakeUppercase(`), and as `\ifx\bold`;
- options: it knows from the engine's list and from the definitions which command has which options, puts them in brackets, joins several brackets, takes away braces that are no longer needed, and turns `on` and `off` of switches into `true` and `false`;
- `\def` to `\newcommand` or `\renewcommand`, by whether the name is known where it stands: the engine's names, those of the packages that the file loads, those defined before it at the same level;
- parameters to the list in brackets;
- switches of macros, `[loud:off]` to `[loud=false]`, with the conditions that ask for them, `\if {\loud = "on"}` to `\if {loud}`, and the variables that are given to a switch of a command and to nothing else;
- `\vskip` and `\hskip` with `plus` and `minus` into one argument; `\vrule` and `\hrule` to `\rule` where the depth is given or 0, since without one they take that of the line;
- `\columns` and `\landscape` to environments;
- sources in strings of avin's tests, where a backslash is doubled or the string is raw, and blocks of code marked `texish` in pages, with inline code between backticks;
- with `--typefaces`, the commands of typefaces, as far as it is certain what was meant. It is an option since these commands come by themselves.

**What it lists for a person:**

- a definition of which it cannot see whether the name is there: in a branch of an `\if`, in a loop, after `\keep`, in a file that another loads;
- names put together, `\usename{\cat{the}{…}}`, `\cat{\env}{style}`, and names in quotes;
- an option that is `on` or `off` and is not only asked for in a condition: handed on, compared with a third word, or read by another macro;
- `pageno` in an expression inside a text that is printed later;
- messages expected in tests, in which it changes the names of commands alone, examples of mistakes in pages, and prose about the old forms;
- a `[` at the beginning of a text after a command that will take brackets;
- a star that is not first, a lone `#1` in the body of a `\def`, a variable with the name of a command that texish has now, and a macro that a package loaded after it defines too;
- code that a page prints, in `\verb` and in listings; `--printed` converts it, and then the pages differ, as they should.

Strings of the engine's source that are no tests are not touched, only comments. `docs/reference/commands.md` is generated and is not to be converted.

**How it is checked.** The page is the proof: `tools/render-reference.zsh` before and after for all scripts, the tests of each package, the examples of the documentation, and `tools/compare-pages.zsh` with nothing different. A second run of the tool changes nothing.

How much there is, counted by pattern. *Names* are uses of the renamed commands of the engine without `\def`; *faces* those that go with the typefaces; *options* are commands with `name:value`:

| Where | Files with any | Names | Faces | `\def` | Options |
|---|---|---|---|---|---|
| packages in the engine | 6 | 65 | 23 | 341 | 37 |
| scripts | 66 | 607 | 209 | 116 | 619 |
| tests | 259 | 1582 | 151 | 1455 | 1516 |
| documentation | 32 | 368 | 75 | 156 | 257 |
| comments and messages in the engine's source | 72 | 87 | 25 | 15 | 82 |
| tools, `packaging`, grammars | 14 | 19 | 44 | 5 | 1 |
| 24 packages in repositories of their own | 110 | 687 | 97 | 2426 | 1504 |

What `tools/convert-names.py --dry --count` says of the same, without `--typefaces`:

| Where | Files | Changed | Lines changed | Listed |
|---|---|---|---|---|
| packages in the engine | 6 | 6 | 533 | 15 |
| scripts | 66 | 66 | 1318 | 19 |
| tests | 491 | 245 | 3885 | 208 |
| documentation, with the generated `commands.md` | 38 | 33 | 742 | 342 |
| comments in the engine's source | 368 | 44 | 85 | 0 |
| tools, `packaging`, grammars | 13 | 6 | 14 | 0 |
| 24 packages in repositories of their own: the packages | 24 | 24 | 2873 | 50 |
| their pages | 24 | 24 | 352 | 222 |
| their tests | 63 | 60 | 1269 | 18 |

Books and booklets, each converted when it moves to the new version and until then set with the one it has:

| Where | Files | Names | Faces | `\def` | Options |
|---|---|---|---|---|---|
| `dev/course` | 70 | 20874 | 86 | 68 | 4243 |
| `dev/tour` | 19 | 3457 | 9 | 16 | 121 |
| `christian-evangelism-media` | 22 | 2677 | 289 | 301 | 75 |
| `books/what-we-meant` | 43 | 717 | 23 | 62 | 1034 |
| `dev/isa79/manual` | 36 | 610 | 57 | 532 | 393 |
| `books/logic`, `books/health` | 65 | 114 | 612 | 43 | 549 |

### The packages in their own repositories

Names that come from a LaTeX package and change, beside those of the engine that they use. A package that is not named under "changes" has none of its own.

| Package | Its commands that change | Names | `\def` | Options |
|---|---|---|---|---|
| `bibliography` | biblatex: `\bibliographydata{…}` to `\addbibresource{…}`; of `\printbibliography` `kind` to `type`, `without` to `notkeyword` | 53 | 243 | 68 |
| `book` | none; `\chapter`, `\part`, `\frontmatter`, `\epigraph` are LaTeX's | 58 | 101 | 70 |
| `box` | none; `framed` is LaTeX's | 35 | 32 | 34 |
| `glossary` | glossaries: `\glossaryentry` to `\newglossaryentry{key}{name=…, description=…}`, `\term` to `\gls`, `\terms` to `\glspl`, `\resetterms` to `\glsresetall`; `\newacronym` stays | 33 | 56 | 61 |
| `letter` | the class letter: `\sender` to `\address`, `to:{…}` to `\begin{letter}{…}` | 24 | 66 | 29 |
| `math` | amsthm: `\newtheorem` with its brackets, `\theoremstyle{definition}` | 46 | 93 | 30 |
| `slides` | beamer: `\notes` to `\note`, `\titleslide` to `\titlepage`; `slide` stays, which LaTeX's class slides has | 18 | 95 | 44 |
| `units` | siunitx: `\quantity` to `\qty`, `\number` to `\num`; `\unit` stays | 16 | 29 | 0 |
| `barcode` | qrcode: `correction` to `level`; `\qrcode` stays | 13 | 106 | 75 |
| `chemistry` | none; `\ce` is mhchem's | 46 | 103 | 76 |
| `calendar` `chess` `chords` | none | 18, 14, 8 | 47, 166, 37 | 45, 77, 17 |
| `circuit` `diagram` `exercises` | none | 29, 30, 42 | 120, 66, 38 | 164, 131, 8 |
| `map` `music` `plot` | none | 25, 8, 57 | 70, 180, 208 | 93, 77, 315 |
| `railroad` `resume` `timing` | none | 29, 15, 19 | 100, 25, 64 | 14, 8, 18 |
| `usfm` `venn` | none | 39, 12 | 309, 72 | 3, 47 |

## 7. The work

Each piece is one agent's work, with its tests and rows in `decisions.md`, and leaves `dev` green. **The old forms stay beside the new ones until piece 8**, so that packages, tests and documents can move one after another. They
are in no release together: the next version of texish comes out after piece 8, with the new versions of all packages.

| | Piece | Size, about |
|---|---|---|
| 1 | **Brackets.** One reader of `[name=value, …]` for macros, environments and built-in commands, by the rules of section 2; `true` and `false`; the error for a `[` where none is taken; options in braces for `\geometry` | 40 files of the engine, 94 commands with options; 10 of tests |
| 2 | **Defining.** `\newcommand` and its kin, the parameter list with its kinds, definitions by numbers, the refusals | 8 files of the engine, 5 of tests |
| 3 | **The names of the engine.** The 34, the arguments of the 34 others, three settings, the two environments, `\MakeUppercase` that keeps fonts | 25 files, 12 of tests |
| 4 | **The tool** `convert-names.py`, tried with `--dry` on everything, with tests of its own | 1 file, about 1000 lines |
| 5 | **The engine's packages and scripts**, `document` with its new names, compared page by page | 72 files, 670 names, 460 `\def`, 660 options |
| 6 | **The tests and the documentation**, as two agents: 259 files; and 32 pages with the index, `for-ai-models.md`, the grammar of texish, comments in the source | 363 files, 2040 names, 1630 `\def`, 1860 options |
| 7 | **The packages in their repositories**, as four agents with six each: `plot` `circuit` `diagram` `venn` `timing` `map`; `music` `chords` `chess` `barcode` `calendar` `railroad`; `usfm` `bibliography` `glossary` `book` `chemistry` `units`; `math` `exercises` `box` `letter` `resume` `slides` | 110 files, 687 names, 2426 `\def`, 1504 options |
| 8 | **The old forms go**, and the messages of section 5 come | 30 files, 6 of tests |
| 9 | **Books and booklets**, one agent for each, after the release | the table above |

1 and 2 come first, 2 after 1, since the parameter list is read by the reader of brackets. 3 may be made beside 2. 4 needs 1 to 3; 5, 6 and 7 need 4, and 7 also 5. In 7 each repository has its branch until all four are ready, since the tests of the engine read the packages beside it.

**With the typefaces.** Their pieces 1 to 3 are apart from this. Their piece 4 needs piece 1 here. Their piece 5 changes the styles of all packages, as 5 and 7 here do, so it is done by the same agents in the same pass: `\font \headingfont 14 bold` becomes `\normalfont\headingfont\fontsize{14}{17}\bfseries` there.

## 8. Decided by the user

Both on 2026-12-30, as proposed.

**1. Definitions by numbers work**, beside those with names:

```texish
\newcommand{\greet}[2][Ann]{#1 greets #2}
\newcommand{\greet}[who=Ann, whom]{\who{} greets \whom}
```

It costs the engine little. For the language it is a second way to do one thing, and the worse one: nobody sees in the body what `#2` is, and a body with numbers has rules of its own for `#`. But it is kept in: a document without it never meets a rule of it, `#` stays an ordinary
character everywhere else, and the reference gives it one paragraph. What people bring from LaTeX most are their own small commands.

**2. Parameters are listed in one pair of brackets**, and not as they stand after `\def`:

```texish
\newcommand{\bell}[name, beats: value, color=navy]{…}
```

It looks as LaTeX's `[2]` does, is written as the options in a call are, and one sign means one thing. `\newcommand{\bell} [color:navy] name beats= {…}` would have changed nothing for who knows it, and is shorter for `beats=`, which our packages have 810 times.
But `[color:navy]` with a colon would be called with `color=red`, and `=` would mean "computed" there and not in the call.

**Decided on this page**, and to be changed by a word: `\hbox[to=3cm]` in place of TeX's `\hbox to 3cm`; `true` and `false` for switches; `\newcommand` refuses a name that is taken, and in a macro only that macro's own; `\fontsize` with one size or two, at once; `\lettrine`, `\MakeUppercase`,
`\UseName`; the environments `multicols` and `landscape`; the counters `page` and `footnote`; the pattern `sectionabove` stays; `code` stays; packages take no options; the old forms stay until all is converted, and in no release.

# Writing texish: a page for language models

texish sets documents to PDF or PNG: `texish paper.texish` writes `paper.pdf`. Its source looks like LaTeX, but it is another language.
What you know of LaTeX's paragraphs, sections, lists, tables, floats, references, typefaces and formulas holds, but for what is in the table below: a command that is in both has the name and the
arguments of LaTeX. What you know of its classes, its packages, and how it computes, decides and repeats does not. Read this page to the end before writing; then write only commands that are
on it, or that you have looked up in [the list of all commands](reference/commands.md) or the page of a package.

## A whole document

```texish
\usepackage{document}                          // the package with title, sections, lists, figures
\geometry{a4paper, margin=1in}                 // where it is not said: letter paper, with the margins of LaTeX's article

\title{The Harbor Bell}
\author{Ann Lee}
\date{May 4, 2027}                             // without it the day of the run is printed, and \date{} prints none
\maketitle

\section{Beats}\label{beats}
The bell rings \emph{four} beats, 5% louder at night.  // a comment; % is a percent sign

\begin{itemize}
\item Ash asks.
\item Birch answers.
\end{itemize}

\begin{figure}
\centering
\begin{tabular}{l r}
\toprule Bell & Beats \\ \midrule
Ash & 4 \\
Birch & 2 \\ \bottomrule
\end{tabular}
\caption{The bells.}\label{bells}
\end{figure}

By \autoref{bells} and \autoref{beats}, $n = 4$, so
\begin{equation}
t = \frac{n}{2} + 1. \label{t}
\end{equation}
```

There is no `\documentclass`, no preamble and no `\begin{document}`: settings stand at the top, and the text follows. Without `\usepackage{document}`
there are no sections and no lists.

**The look is that of LaTeX's class `article` at 10pt**: a text 345pt wide, Latin Modern, the sizes from `\tiny` to `\Huge`, the spaces around headings, lists, formulas and figures. So do not set these to
get the usual page. What is wider than 345pt, a picture or a table, needs a narrower drawing or `\geometry{margin=1in}`, which makes the lines 468pt long on letter paper. The options `11pt` and `12pt` do not exist.

Where the folder has a `texish.hocon`, [the manifest of a project](reference/projects.md), its section `defaults` may say the paper, the margin, the fonts,
hyphenation and marks in the margin for all its documents: `defaults { paper = "a5", margin = "18mm", mainfont = "EB Garamond", hyphenation = false }`. It acts as
the commands do on a line before the first, so look there before you say these again. What the document says holds over it.

`texish new harbor-lines --yes --title "Harbor Lines" --author "Ann Lee" --kind book` makes such a folder, with a `main.texish` to write over, and asks nothing. The
kinds are `article`, `book`, `letter`, `slides` and `resume`; `--language` and `--paper` are the other answers.

What the document needs from elsewhere is named in the manifest and never fetched by a command: packages in `packages`, and in `grammars`, `codethemes` and `files` the rest, each with one of
`git` (with `version` or `commit`, and `file`, or in `files` a `folder`), `path`, or `url` with `https://`: `files { stations { url = "https://data.example.org/stations.csv" } }`.
The document calls such a file `files:stations`, and one in a folder `files:maps/harbor.png`, wherever a command reads data or a picture: `readdata("files:stations")`. Not in `\input`, `\usepackage` or `\setmainfont`.
`texish add` writes the entry and fetches it: `texish add music`, and for the rest `texish add grammar:https://github.com/ann/klingon-syntax/blob/main/klingon.tmLanguage.json`,
`codetheme:../house/harbor-color-theme.json` or `file:https://data.example.org/stations.csv`, each with the address in the browser. `texish remove file:stations` and `texish update file:stations` take the same names.

## What differs from LaTeX

| Not this | but this |
|---|---|
| `\documentclass{article}` | `\usepackage{document}`; `\usepackage{book}` has `\chapter` |
| `\usepackage{graphicx}` | nothing: images, colors, links, tables, formulas and code are in the engine. `\usepackage{name}` loads one of [the packages below](#the-packages), and there are no others |
| `\begin{document}` `\end{document}` | nothing |
| `\usepackage{hyperref}` | nothing. `\href{https://…}{words}`, `\url{https://…}`, `\hyperref[label]{words}`, `\hypertarget` and `\hyperlink` are there. An address begins with its scheme, `https://` or `mailto:`, or it is taken for a file beside the PDF |
| `% a comment` | `// a comment`. A `%` is printed. In an address use `\url{…}` |
| `\newcommand{\greet}[2][Ann]{#1 greets #2}` | it works; with names it is clearer, and takes more than one option: `\newcommand{\greet}[who=Ann, whom]{\who{} greets \whom}`, called `\greet{Eve}` or `\greet[who=Bob]{Eve}` |
| `\newcommand*{\greet}{…}` | `\newcommand{\greet}{…}` |
| `\setlength{\parindent}{0pt}` | it works, and so does `\set parindent {0pt}` |
| `\usepackage[margin=1in]{geometry}` | `\geometry{margin=1in}` before the first words. No package takes options in brackets |
| `\usepackage{fontspec}` `\usepackage{times}` | nothing: `\setmainfont{Noto Serif}`, `\setsansfont`, `\setmonofont`, `\newfontfamily`, `\fontspec` and `\addfontfeatures` are there, with `[Scale=0.9, BoldFont=…, Numbers=OldStyle]` |
| `\fontsize{11}{13}\selectfont` | `\fontsize{11}{13}`, which works at once. For the whole document it stands after `\usepackage{document}` |
| `{\bf x}` `{\it x}` `{\tt x}` | `{\bfseries x}` `{\itshape x}` `{\ttfamily x}` |
| `\ifnum\n>2 … \fi` | `\if {n > 2} … \else … \fi` |
| `\advance` `\numexpr` `\pgfmathsetmacro` | `\set n = {n + 1}` |
| `\foreach \x in {1,2,3} {…}` | `\for\x{1 2 3}{…}`: spaces, no commas |
| `\thetask` for a counter of your own | `\arabic{task}` |
| `\lstlisting` `minted` | `\begin{code}[python]…\end{code}` |
| a style of `minted`, `\lstset` | `\set codetheme {dracula}`, with `\set codebackground {theme}` for its background; a theme file of VS Code, `harbor-color-theme.json`, beside the document or in `codethemes/` is `harbor` |
| `\lstdefinelanguage` | a TextMate grammar, `klingon.tmLanguage.json`, beside the document or in `grammars/`; its `fileTypes` serve `\codefile` |
| `tikzpicture` | `\picture{…}`, or the packages `diagram`, `plot`, `circuit` |
| `\usepackage{algorithm}` `\usepackage{algpseudocode}` | `\usepackage{algorithm}` alone has both, and the commands of `algpseudocode` |
| `algorithm2e`, `\STATE` `\IF` | the package `algorithm`, which has the commands of `algpseudocode`; a word is set anew with `\renewcommand` |
| `\bibliography{refs}` | `\usepackage{bibliography}`, `\addbibresource{refs.bib}`, `\cite{key}`, `\printbibliography` |
| `\[ … \]` `\( … \)` `eqnarray` | `$$ … $$`, `$ … $`, `align`; `equation`, `align`, `gather` and their forms with a star are there |
| `\bm{x}`, `\DeclareMathOperator` | `\boldsymbol{x}`, `\operatorname{lcm}` |
| `\usepackage{unicode-math}` | nothing: `\setmathfont{New Computer Modern Math}` is there, and formulas in EB Garamond are in Garamond-Math by themselves |
| `\usepackage[protrusion=true]{microtype}` `\SetProtrusion{…}{…}` | nothing: marks at the ends of lines hang in the margin by themselves, and `\microtypesetup{protrusion=false}` turns it off; `\setmainfont{EB Garamond}[Protrusion={A={50,50}, {,}={,500}}]` for single characters |
| `\author{Ann Lee \and Ben Hale}` | `\author{Ann Lee \\ Ben Hale}` |
| `\usepackage{subcaption}`, `{subfig}` | `subfigure`, `subtable`, `\subcaptionbox`, `\subref` and `\ContinuedFloat` are in `document`. The captions of a row are level without `[t]` or `[b]`, and rows need no `\vspace` between them |
| `\usepackage[disable]{todonotes}` | `\usepackage{todonotes}` and `\setuptodonotes{disable}`; `\todo`, `\missingfigure` and `\listoftodos` are there |
| `\begin{figure}[H]`, `\usepackage{float}` | `[H]` is there without a package, and `[htbp]` and `[!t]` are as in LaTeX; without places it is `tbp` |
| `\BeginAccSupp{ActualText={}}…\EndAccSupp{}` | `\nocopy{…}`, content that is seen and not copied |
| `\renewcommand{\topfraction}{0.9}` | `\set topfraction {0.9}`, and so for `textfraction`, `floatpagefraction` and the like |
| `\setlength{\leftmargini}{12pt}`, `\usepackage{enumitem}` | `\set leftmargini {12pt}`; `\begin{itemize}[noitemsep]` and `[nosep]`, `[label=(\alph*)]`, `[start=3]` are there. Close lists everywhere: `\set itemsep {0pt}` and `\set parsep {0pt}` |
| `\titlespacing`, `\titleformat` | `\set sectionabove {12pt}`, `\renewcommand{\sectionstyle}{\normalfont\large\bfseries}` |
| `\pagestyle{empty}`, `fancyhdr` | `\renewcommand{\footline}{}`, `\renewcommand{\headline}{…}` |
| `\pagebreak` `\linebreak` | `\newpage`, `\\` |
| `\definecolor{ink}{HTML}{14213d}` `red!50` | `\set ink {#14213d}` and `\textcolor{\ink}{…}`, `\mixcolor{red}{white}{0.5}` |

`#`, `&`, `_`, `^` and `%` are printed as they are in the text, though `\#`, `\&`, `\_` and `\%` do no harm. Only `\ { } $ ~` have a meaning
there, and `//`, which begins a comment. Type accents and signs as themselves: é, ß, €, →. Quotation marks are typed curly, or as ``` ``these'' ```, for a straight `"` stays straight.

## The language in one block

```texish
\set n = {3}                            // with = : computed, a number
\set gap = {2 * 6pt}                    // a length
\set title {Songs of the sea}           // without = : a text as it is
There are \the{n + 1} songs in \title.  // \the prints an expression, \name a variable

\if {n > 2 and title != "Psalms"}many\else few\fi

\for\x{Ash Birch Cedar}{\x\if {not forloop.last}, \fi}
\for\i{\range{1}{n}}{\the{i * i} }       // counts from 1 to n: 1 4 9
\the{fixed(10 / 4, 2)}, \the{n % 2}      // 2.50, with both places (round gives 2.5); the remainder, 1

\set beats {\map{Ash 4 Birch 5}}
\set xs {\seq{3 1 2}}
\the{beats["Ash"]}, \the{xs[1]}, \the{size(xs)}, \the{total(xs)}, \join{\sort{\xs}}{; }

\newcommand{\bell}[color=navy, loud=false, name, beats: value]{\textcolor{\color}{\name} rings \the{beats * 2}\if {loud}!\fi}
\bell{Ash}{4}. \bell[color=firebrick, loud]{Birch}{n + 2}.     // name is a text, beats is computed, loud is a switch

\newenvironment{aside}[who]{\par\begin{quote}\textbf{\who:} }{\end{quote}}
```

Two rules explain it:

1. Braces hold **text**, unless something says *expression*: an `=` before them, `\the{…}`, `\if {…}`, `\while {…}`, and places that take
   only a number. There a word is the name of a variable, without its backslash, and a text stands in quotes. `=` compares; `and`, `or`,
   `not`, `in`; `2 * n`, never `2n`.
2. **Options** stand in brackets before the arguments, `\picture[width=2 * n, height=40pt]{…}`. A value with a comma in it stands in braces, and the name of a switch alone turns it on.
   In an expression an option has a colon, `sort(rows, by: "sold")`.

More rules that are easily missed:

- A name takes letters only. `\title{}s` ends it before an s.
- What a macro, a group `{…}` or an environment sets is gone when it ends: a sum made in the rows of a `tabular` is 0 again after it. `\keep\set x …`
  in a macro holds to the end of the group around, `\global\set x …` everywhere. A loop and an `\if` are no groups.
- `\else` is the only other branch of an `\if`: a third is an `\if` in it, with its own `\fi`. `\set n = {n + 1}` is the only way to count up.
- Commands that take a value need the backslash, `\nth{\xs}{2}`; in an expression it is `nth(xs, 2)`. Items are counted from 1.
- A list is written with spaces, no commas and no `..`: `{1 2 3}`, `\seq{1 2 3}`. An item with a space in it stands in braces: `{Ash {Old Birch}}`.
- `\par` goes inside the group when a size or an alignment is to hold for a paragraph: `{\small Words.\par}`.

## The usual forms

```texish
\usepackage{document}
\textbf{b} \textit{i} \texttt{m} \textsc{s} \underline{u} \textcolor{navy}{c} \href{https://example.com}{a link}
A note\footnote{At the foot.} and code, \verb|x_1|.

{\Large Larger.\par}
\begin{center}
In the middle.
\end{center}

\begin{enumerate}
\item One.
\item Two.
\end{enumerate}

\begin{description}
\item[Ash] The first bell.
\end{description}

\begin{code}[python]
def ring(beats): return beats * 2
\end{code}

\begin{multicols}[gap=18pt]{2}Text that runs in two columns, balanced at the end.\end{multicols}

\fcolorbox{navy}{lightyellow}{A box around words.}

\begin{align}
a &= b + c \label{one} \\
  &= d \notag
\end{align}
See \eqref{one}. $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, $\text{if } x \in \mathbb{R}$.

\newpage
\begin{tabular}{l S p{120pt}}
\toprule
Name & Number & Words \\ \midrule
Ash & 4.25 & Text in a column of this width goes on in further lines. \\
\multicolumn{2}{c}{both} & \\ \bottomrule
\end{tabular}

\picture[width=160pt, height=60pt]{      // points, y goes up
  \stroke{navy} \fill{lightblue}
  \rect[name=a, radius=4]{5 15 50 30}
  \circle[name=b]{130 30 18}
  \connector[arrow=end]{a}{b}
  \at {(a)}{Ash} \at {(b)}{B}
  \for\i{1 2 3}{\line{(i * 10, 0) (i * 10, 5)}}   // a calculation stands in parentheses
}
```

An image is `\includegraphics[width=0.5\linewidth]{bell.png}`. Data from a file: `\set rows = {readdata("bells.csv")}`, then
`\datatable{rows}`, or a loop with `\r.name` for a column of the name `name`.

The usual settings, each `\set name {…}`: `parindent`, `parskip`, `baselineskip`, `linkcolor`, `codebackground`. The language
is chosen with `\selectlanguage{fr}`.
In a drawing or a table a color is a name of the web, `navy`, or a code, `#14213d`.

## The packages

Each has [a page](reference/packages/README.md) with all it can do. `bibliography` and `glossary` are used with `document` or `book`; the others need no
other.

| Package | For | Example |
|---|---|---|
| `document` | articles and reports | `\section{Beats} Four.` |
| `book` | books: `\frontmatter`, `\mainmatter`, `\part`, `\chapter`, `\backmatter` | `\chapter{The Bell} It rings.` |
| `letter` | letters | `\address{Ann Lee \\ 4 Harbor Street} \begin{letter}[date={May 4, 2027}, greeting={Dear Mr. Hale,}, closing={Yours sincerely,}]{The Harbor Office \\ Quay 2} The gate does not close. \end{letter}`; without `date` it has the date of `\date`, or else that of the day |
| `resume` | a résumé | `\name{Ann Lee} \contact{Portland, Maine} \section{Work} \begin{entry}[Engineer, place=Harbor Office, dates=2021–2027] Rebuilt the bells. \end{entry}` |
| `slides` | a talk | `\title{Bells} \author{Ann Lee} \titlepage \begin{slide}[Four beats] Ash rings, \pause and Birch answers. \end{slide}`; in a list `\pause` stands before the `\item`, and a line is 380pt wide |
| `algorithm` | pseudocode, as with `algpseudocode` | `\begin{algorithm} \caption{Countdown} \begin{algorithmic}[1] \While{$n > 0$} \State $n \gets n - 1$ \Comment{one less} \EndWhile \State \Return $n$ \end{algorithmic} \end{algorithm}`; without `[t]` it stands where it is written. Blocks of your own are `\newalgorithmblock{Name}{EndName}[c]{first line}{last line}` |
| `bibliography` | citations from BibTeX, | `\addbibresource{refs.bib} Worms are deaf \cite[27]{darwin1881}. \printbibliography` |
| `box` | framed boxes over pages | `\begin{framed}[For the night shift] Words. \end{framed}` |
| `math` | theorems, proofs | `\begin{theorem}[Euclid]\label{e} There are infinitely many primes. \end{theorem} \begin{proof} Multiply, and add 1. \end{proof}` |
| `exercises` | exercises and solutions | `\begin{exercise} Reverse a list. \end{exercise} \begin{solution} Fold it. \end{solution} \printsolutions` |
| `glossary` | terms and abbreviations | `\newacronym{doi}{DOI}{digital object identifier} A \gls{doi}. \printacronyms` |
| `units` | quantities | `\qty{1.5}{V} and \qty{-10..50}{°C}` |
| `calendar` | months | `\calendar[mark=3 10, weekstart=monday]{2027}{6}` |
| `barcode` | codes to scan | `\qrcode[width=1in]{https://example.com}` |
| `diagram` | flowcharts, automata, trees | `\flowchart{\start{a}{Train passes} \decision{b}{Tail lamp?} \process{c}{Close} \arrow{a b} \arrow[yes]{b c}}` |
| `venn` | one to three sets | `\venn[sets=singers actors]{\shade{actors and not singers} \mark{singers and actors}{Jo} \cross{singers and not actors}}` |
| `plot` | curves, points, bars | `\plot[width=260, height=150]{\xaxis{hour} \yaxis{beats} \function{sin(x) * 2} \points[measured]{0 1  1 2  2 1.5}}` |
| `circuit` | electronics | `\circuit{\coordinate{top}{(0,60)} \coordinate{bottom}{(0,0)} \supply[5 V]{top} \resistor[$R_1$]{top bottom} \ground{bottom}}` |
| `timing` | signals over time | `\timing{\clock{clock}{CLK}{4} \signal{strobe}{/AS}{hl.h}}` |
| `railroad` | grammars | `\railroad{list ::= item ("," item)*}` |
| `chemistry` | formulas and molecules | `\ce{CH4 + 2 O2 ->[heat] CO2 + 2 H2O}, \structure{CH3-CH2-CH3}` |
| `map` | maps, from GeoJSON files | `\drawmap[west=18.2, south=-34.4, east=18.9, north=-33.8, width=260]{\graticule[step=0.2] \place{18.42 -33.92}{Cape Town}}` |
| `music` | staff notation | `\score[key=G, time=3/4]{d4 \| g2 b4 \| a2. \|\|}` |
| `chords` | chord boxes | `\chord[fingers=. 3 2 . 1 .]{C}{x 3 2 0 1 0}` |
| `chess` | games and positions | `\newgame \moves{1.e4 e5 2.Nf3 Nc6} \board[mark=f3 c6]` |
| `usfm` | Scripture | `\usfm{ruth.usfm}` |

## Mistakes, and what is said of them

These stop the run:

| Written | Message |
|---|---|
| `\section{x}` without `\usepackage{document}` | `Unknown command: \section`, and `Unknown environment 'itemize'` for a list |
| `\begin{document}` | `Unknown environment 'document'` |
| `\usepackage{tikz}` | `tikz: drawing is in texish itself; leave the line out`, and for `algpseudocode` that the package is `algorithm`; for a package that nobody knows `module 'name' not found` |
| `\set x = 5` | `what is computed stands in braces: \set x = {5}` |
| `\set n += {1}` | `what is computed stands in braces: \set n = {n + …}` |
| `\color[HTML]{14213d}` | `a colour is written with its code or its parts and no model, as \color{#14213d}` |
| `\set margin {1in}` | a warning: `it is an option of \geometry, as in \geometry{margin=…}` |
| `\set color {red}` | a warning: `\color is a command, and a variable does not take its place` |
| `\for\x{1,2,3}{…}` `\for\x{1..3}{…}` | a warning, and one turn: `{1 2 3}`, `{\range{1}{3}}` |
| `\if \n > 2` | `a condition stands in braces: \if {n > 2} … \fi` |
| `\if {n == 2}` | `equality is written with one =` |
| `\the{2n}` | `expected an operator before 'n'; 2 times n is written 2 * n` |
| `\set w {n + 1}\the{w * 2}` | `w is the text "n + 1", not a number; \set w = {n + 1} computes it` |
| `\if {style = bold}` | `'bold' is not set; a text in an expression stands in quotes, "bold"` |
| `\[ x \]`, `\and`, `\definecolor`, `\bf`, `\pagestyle` | `Unknown command: \[` |
| `\usepackage[draft]{document}` | `a package takes no options in brackets` |
| `\newcommand*{\greet}{…}` | `\newcommand takes no star` |
| `\hbox[too=100pt]{x}` | `unknown option 'too' (it takes to, …); did you mean to?` |
| `\fbox[60pt]{x}` | `\fbox takes no option in brackets; a frame of a width is \framebox[60pt]{…}` |
| `\fbox \begin{center}…` | `\fbox takes an environment only in braces` |
| `7 mod 2` | `write '%', not 'mod'` |
| `\begin{table}[Ht]` | `H stands alone`; the other places are `h`, `t`, `b`, `p` and `!` |
| `\renewcommand{\topfraction}{0.9}` | `topfraction is a setting, and no macro is read there; write \set topfraction {…}` |
| `it costs $5` | `a formula cannot have a blank line in it`; a dollar sign is `\$` |
| `\textcolor{reddish}{x}` | `color code not recognized: reddish` |

These give **no message**, and a page that is wrong. Look for them before you hand the document over:

| Written | What comes out |
|---|---|
| `% a comment` | the comment, printed |
| `\set sum = {…}` in a table, used after it | the value from before the table; write `\global\set` |
| `word// note` and a word on the next line | the two words joined: a comment takes the end of its line. Leave a space before it |

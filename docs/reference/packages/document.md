# document

`document` sets an article, a report or a paper: a title, an abstract, numbered sections, lists, figures, tables,
listings, a table of contents, references and an index.

```text
\usepackage{document}
```

The text is in Latin Modern Roman at 10 points, with 12 points from line to line, a first-line indent and a page number at the
foot of each page. The sizes and the spaces are those of LaTeX's class `article` at 10 points, but for [a few](../../latex-defaults.md#exceptions). All of it can be changed.

For chapters and parts, use [`book`](https://github.com/texish/book/blob/v1.1.0/README.md), which builds on this package. For a talk, use [`slides`](https://github.com/texish/slides/blob/v1.1.0/README.md); for a letter,
[`letter`](https://github.com/texish/letter/blob/v1.1.0/README.md).

- [A small document](#a-small-document)
- [The title](#the-title)
- [The abstract](#the-abstract)
- [Sections](#sections)
- [References to numbered things](#references-to-numbered-things)
- [The table of contents](#the-table-of-contents)
- [Lists](#lists)
- [Quotations and verse](#quotations-and-verse)
- [Alignment](#alignment)
- [Type sizes and spaces](#type-sizes-and-spaces)
- [Figures and tables](#figures-and-tables)
- [Figures with text around them](#figures-with-text-around-them)
- [Tables of data](#tables-of-data)
- [Tables over several pages](#tables-over-several-pages)
- [Listings](#listings)
- [Numbered equations](#numbered-equations)
- [Initials](#initials)
- [Notes in the margin](#notes-in-the-margin)
- [Endnotes](#endnotes)
- [A minipage](#a-minipage)
- [The index](#the-index)
- [A list of references](#a-list-of-references)
- [The page number and the running head](#the-page-number-and-the-running-head)
- [Printing on both sides](#printing-on-both-sides)
- [Settings and styles](#settings-and-styles)
- [For writers of packages](#for-writers-of-packages)
- [Messages](#messages)
- [What it does not do](#what-it-does-not-do)

## A small document

```texish
\usepackage{document}

\title{The Beach at Low Water}
\author{Ann Lee}
\date{May 2026}
\maketitle

\begin{abstract}
We walked the beach on nine mornings and wrote down what the tide had left.
\end{abstract}

\section{The walk}\label{walk}

We set out at \textit{first light}, when the sand is firm.

\section{What we found}

\begin{itemize}
\item shells, most of them broken;
\item one glass float.
\end{itemize}

The route is described in \autoref{walk}.
```

This gives one page: the title, the author and the date centered at the top, the abstract in smaller type under them, two
numbered sections with bold headings, a list with bullets, and the words "Section 1" in the last line.

The document needs no `\begin{document}`. What stands after `\usepackage` is the text. A blank line begins a new paragraph.

## The title

```text
\title{text}
\subtitle{text}
\author{text}
\date{text}
\maketitle
```

The first four record their text and print nothing. `\maketitle` prints them, centered, in the order title, subtitle, author, date.
A long title is broken into centered lines; `\\` ends a line where you want it. The title and the author are also written into the
properties of the PDF.

The date is what you write. Without `\date` it is `\today`, the day on which the document is set, and `\date{}` prints none. A document that is to be the same
on any day says its date, or is set with [`--date`](../start.md#the-command). A subtitle or an author that is not given takes no line and no space.

In a [project](../projects.md) the manifest gives the four, and what the document says itself goes before it.

`\thetitle`, `\thesubtitle`, `\theauthor` and `\thedate` give the recorded texts back, for a running head or a last page.

```texish
\title{Tides \\ and Their Tables}
\subtitle{An introduction}
\author{Ann Lee}
\date{May 4, 2027}
\maketitle

This is \textit{\thetitle}, by \theauthor.
```

To arrange the four in another way, define `\titleblocklayout`, which is given all of them:

```texish
\renewcommand{\titleblocklayout}[title, subtitle, author, date]{
  {\inplace\titlestyle\leftpar{\title}}
  \vspace{6pt}
  \hrule
  \vspace{6pt}
  {\inplace\authorstyle\leftpar{\author, \date}}
}
\title{Tides}
\author{Ann Lee}
\date{May 2026}
\maketitle
```

## The abstract

```text
\begin{abstract}
…
\end{abstract}
```

Sets its text in 9-point type, set in from both margins, under the centered word "Abstract". Its paragraphs are indented, the first too. `\abstractname` is that word.

```texish
\renewcommand{\abstractname}{Summary}
\begin{abstract}
The tide leaves less on the beach each year.
\end{abstract}
```

## Sections

```text
\section{title}
\section[short title]{title}
\section*{title}
```

`\section`, `\subsection` and `\subsubsection` begin a numbered section of the first, second and third level: 1, 1.1, 1.1.1. They
take the same arguments.

- The **short title** is printed in the contents, in the running head and in the outline of the PDF in place of the title.
- With a **star** the heading has no number and is not in the contents.

The paragraph after a heading begins without an indent. No page ends between a heading and the text below it.

```texish
\section{Water}
\subsection[Tides]{Tides, and what they leave behind}
The sea comes and goes.
\subsubsection{Spring tides}
They come twice a month.
\section*{Thanks}
To the harbor master.
```

```text
\paragraph{title}
\paragraph[short title]{title}
\paragraph*{title}
\subparagraph{title}
```

These are headings in the line: the title is bold, and the text goes on after it. `\subparagraph` begins with an indent. They have no number and are not in the
contents, unless the [counters](#how-deep-the-numbers-go) `secnumdepth` and `tocdepth` say so.

```texish
\paragraph{Shells.} Most were broken.

\subparagraph{Whelks.} We found four.
```

```text
\appendix
```

The sections after it are A, B, C, and a reference to one says "Appendix A".

```texish
\section{The walk}
Nine mornings.
\appendix
\section{The tables}\label{tables}
See \autoref{tables}.
```

### How deep the numbers go

Two counters say which levels have a number and which are in the contents. `secnumdepth` is the lowest level with a number, and `tocdepth` the lowest in the contents.
A section is level 1, a subsection 2, a subsubsection 3, a `\paragraph` 4 and a `\subparagraph` 5. Both counters are 3.

```texish
\setcounter{secnumdepth}{1}
\setcounter{tocdepth}{2}
\tableofcontents
\section{Water}
\subsection{Tides}
The sea comes and goes.
\subsubsection{Spring tides}
They come twice a month.
```

Here only sections have a number, and the contents have the section and the subsection. To print no numbers at all and keep the sections in the contents, write
`\setcounter{secnumdepth}{0}`. Both stand before the first heading and before `\tableofcontents`.

### The form of a number

The number of everything is a macro, and what it is defined as is printed there, in references and in the lists: `\thesection`,
`\thesubsection`, `\thesubsubsection`, `\theparagraph`, `\thesubparagraph`, `\thefigure`, `\thetable`, `\thelisting` and `\theequation`. A level has the one above it in its
own number. Figures, tables, listings and equations are counted through the whole document, or with `\counterwithin{figure}{section}` in each
section, and then they have the section's number before their own.

```texish
\renewcommand{\thesection}{\Roman{section}}
\renewcommand{\thefigure}{\thesection-\alph{figure}}
\section{The walk}\label{walked}
\subsection{The bag}
\begin{figure}[h]
\centering \picture[width=80pt, height=20pt]{\fill{lightblue}\rect{0 0 80 20}}
\caption{The sand}\label{sand}
\end{figure}
\autoref{walked} has \autoref{sand}.
```

## References to numbered things

A `\label{name}` directly after a heading, a caption or an `\item` of a numbered list names it. Then

| Command | Prints |
|---|---|
| `\ref{name}` | the number: 2.1 |
| `\autoref{name}` | the word and the number: Section 2.1, Figure 3, item 2a |
| `\nameref{name}` | the title or the caption |
| `\pageref{name}` | the number of the page |

They may stand before the `\label` as well as after it.

```texish
\section{The walk}\label{walk}
\begin{enumerate}
\item Rise early.
\item Take a bag.\label{bag}
\end{enumerate}
The bag of \autoref{bag} in \autoref{walk}, \nameref{walk}, is on page \pageref{bag}.
```

This prints: The bag of item 2 in Section 1, The walk, is on page 1.

The words are macros, to be redefined for another language: `\sectionname`, `\subsectionname`, `\subsubsectionname`,
`\paragraphname`, `\subparagraphname`, `\appendixname`, `\figurename`, `\tablename`, `\listingname`, `\codelinename`, `\equationname`, `\itemname` and `\footnotename`.

## The table of contents

```text
\tableofcontents
\listoffigures
\listoftables
\listoflistings
```

`\tableofcontents` prints the heading "Contents" and a line for each section, subsection and subsubsection, with its page. The lines of the sections are bold, and the
others have dots before the page. The other three commands do the same for the captions of figures, tables and listings. One run of `texish` is enough, wherever they stand.

```texish
\tableofcontents
\section{The walk}
Text.
\section{What we found}
Text.
```

A line of your own is added with `\addcontentsline{toc}{level}{text}`, as for a heading with a star. The level is `section`, `subsection`,
`subsubsection`, `paragraph` or `subparagraph`. For the lists of figures and tables write `\addcontentsline{lof}{figure}{text}` and `\addcontentsline{lot}{table}{text}`.

```texish
\tableofcontents
\section*{Thanks}
\addcontentsline{toc}{section}{Thanks}
To the harbor master.
```

The headings are `\contentsname`, `\listfigurename`, `\listtablename` and `\listoflistingsname`. For a heading of your own, print
the lines alone with `\listentries{contents}`, `\listentries{figurelist}`, `\listentries{tablelist}` or `\listentries{listinglist}`:

```texish
\section*{In this paper}
\listentries{contents}
\section{The walk}
Text.
```

## Lists

```text
\begin{itemize}
\item text
\end{itemize}
```

`itemize` marks its items with bullets, `enumerate` with numbers. `description` begins each item with a term in bold:
`\item[term]`. In the other two, `\item[x]` prints x in bold in place of the mark, and counts no number. `\item[]` has no mark at all.

```texish
\begin{enumerate}
\item Rise early.
\item Take
  \begin{enumerate}
  \item a bag,
  \item a pencil.
  \end{enumerate}
\end{enumerate}

\begin{description}
\item[Neap tide] The smallest difference between high and low water.
\item[Spring tide] The largest.
\end{description}
```

Lists stand in one another. The marks change with the depth, up to the fourth level. The level is counted among lists of the same kind: the first `enumerate` in an `itemize` begins
with 1.

| Level | `itemize` | macro | `enumerate` | macro | counter |
|---|---|---|---|---|---|
| 1 | • | `\labelitemi` | 1. | `\labelenumi` | `enumi` |
| 2 | – | `\labelitemii` | (a) | `\labelenumii` | `enumii` |
| 3 | ∗ | `\labelitemiii` | i. | `\labelenumiii` | `enumiii` |
| 4 | · | `\labelitemiv` | A. | `\labelenumiv` | `enumiv` |

Redefine a macro to change a level. `\itemlabelstyle` is how all of them look:

```texish
\renewcommand{\labelenumi}{\Roman{enumi}.}
\addto\itemlabelstyle{\color{navy}}
\set itemsep {0pt}
\set parsep {0pt}
\begin{enumerate}
\item First
\item Second
\end{enumerate}
```

The space between two items is `itemsep` and `parsep` together, and `parsep` alone is between the paragraphs of an item. So a list is close where both are 0, as here in
the whole document. A paragraph in an item has no indent; `listparindent` gives it one.

A single list takes options in brackets, with commas between them. They do not hold for the lists in it:

| Option | What it does |
|---|---|
| `noitemsep` | no space between the items, nor between the paragraphs of one |
| `nosep` | nor any around the list |
| `label` | the mark of the items, of `itemize` and `enumerate`. In an `enumerate` the number is `\arabic*`, `\alph*`, `\Alph*`, `\roman*` or `\Roman*`; a label with a comma or a bracket stands in braces |
| `start` | the number of the first item of an `enumerate`, or an expression that gives it, `start={last + 1}` |

```texish
\begin{enumerate}[label=(\alph*), start=3, noitemsep]
\item Third
\item Fourth
\end{enumerate}
```

A list in the middle of a paragraph is written with no blank line around it, and the text after it goes on without an indent. After a
blank line a new paragraph begins, with one.

## Quotations and verse

```text
\begin{quote}
…
\end{quote}
```

All three set a passage in from both margins, in the size of the text. `quote` is for a short one: its paragraphs have no indent, and a little space between them. `quotation` is
for a longer one: its paragraphs are indented, the first too, with no space between them.
`verse` is for poems: `\\` ends a line, a blank line ends a stanza, `\quad` at the beginning of a line sets it in, and the rest of a line
that is too long goes on further in.

```texish
\begin{quote}
The tide waits for nobody.
\end{quote}

\begin{verse}
Tyger Tyger, burning bright, \\
In the forests of the night;

What immortal hand or eye, \\
\quad Could frame thy fearful symmetry?
\end{verse}
```

To have quotations a little smaller and in italics:

```texish
\renewcommand{\quotestyle}{\small\itshape}
\begin{quote}
The tide waits for nobody.
\end{quote}
```

`\blockquote{…}` decides by the length. A quotation of up to three lines goes on in the line, in the quotation marks of the language, as
[`\enquote`](../fonts.md#quotations) sets them. A longer one, or one of several paragraphs, is a `quote` and has none:

```texish
The keeper wrote \blockquote{The tide waits for nobody.} and went out.
He wrote it again, \blockquote{The tide waits for nobody. Nor does the lamp, which wants its oil at six and at ten and at
two, in summer and in winter, whether there is a ship on the water or not, and whether the keeper has slept or has sat up
with a book and a cold supper till the glass was clear and the harbor was seen again.} and went to bed.
```

`quotation` and `verse` follow the [settings](#lists-quotations-verse-and-alignment) of `quote` until theirs are set.

## Alignment

| Command | What it does |
|---|---|
| `\begin{center} … \end{center}` | centers each paragraph, with space above and below |
| `\begin{flushleft} … \end{flushleft}` | sets lines flush at the left and ragged at the right |
| `\begin{flushright} … \end{flushright}` | the same the other way round |
| `\centering`, `\raggedright`, `\raggedleft` | the same for the rest of the group, with no space added: for a figure, a box or a cell |
| `\centerline{text}`, `\leftline{text}`, `\rightline{text}` | one line of its own, as wide as the lines around it, in a quotation or a list too |
| `\centerpar{text}`, `\leftpar{text}` | one line where the text fits, and a paragraph of centered or ragged lines where it does not |
| `\rlap{text}`, `\llap{text}` | the text to the right or to the left of this point, taking no room |
| `\sloppy`, `\fussy` | for the rest of the group: lines may be as loose as they need to be, or nothing is allowed for |

```texish
\begin{center}
One line. \\
Another line.
\end{center}

\rightline{Harbor House, May 2026}

{\raggedright This paragraph is ragged at the right.\par}
```

None of them indents a paragraph, and all keep the margins of the list or the quotation that they stand in.

A declaration such as `\raggedright` holds for a paragraph only if the paragraph ends inside the group. That is why there is a `\par`
before the brace.

## Type sizes and spaces

Each of these changes the size and the distance of lines for the rest of its group.

| Command | Size | Lines | Command | Size | Lines |
|---|---|---|---|---|---|
| `\tiny` | 5 | 6 | `\large` | 12 | 14 |
| `\scriptsize` | 7 | 8 | `\Large` | 14.4 | 18 |
| `\footnotesize` | 8 | 9.5 | `\LARGE` | 17.28 | 22 |
| `\small` | 9 | 11 | `\huge` | 20.74 | 25 |
| `\normalsize` | 10 | 12 | `\Huge` | 24.88 | 30 |

`\smallskip`, `\medskip` and `\bigskip` add 3, 6 and 12 points of space between paragraphs. `\TeX`, `\LaTeX` and `\TeXish` print the logos.

```texish
{\large A larger line.\par}
\medskip
{\small A smaller line, set with \TeXish.\par}
```

A document in another typeface says so once, before `\usepackage` or after it. Another size of the text, with the distance of its lines, is chosen after it:

```texish
\usepackage{document}
\setmainfont{EB Garamond}
\fontsize{11}{14}

\section{The walk}
The text and the heading are in EB Garamond.
```

[`typefaces`](typefaces.md) tells how to give the headings a typeface of their own. The commands of the table keep their points when the text is of
another size: at 11 points `\normalsize` is still 10. So do the headings, which are set with these commands.

## Figures and tables

```text
\begin{figure}[places]
…
\caption[short text]{text}\label{name}
\end{figure}
```

A `figure` is taken out of the text and set at the top of a page, at its foot, or on a page of figures. `\caption` numbers it. `table` is the same with numbers
of its own. The **places** say where it may go, in the order you want them:

| Place | Where |
|---|---|
| `h` | here, in the text, if the page has room for it |
| `t` | the top of a page |
| `b` | the foot of a page |
| `p` | a page without text, once the figures and tables that wait fill half of one |
| `!` | no place of its own: this one goes past the [limits](../pages.md#figures-that-float) on how many a page has and how much of it they take |
| `H` | it does not float: it stands exactly where it is written. It is alone in the brackets |

Without them it is `tbp`, and `[!]` alone is `!tbp`.

`[h]` is a wish and `[H]` is none. Where the page has no room for a figure with `[h]`, or has its number of them, the figure goes to
the top of a later page, and the text after it fills this one. One with `[H]` is set as any box is, with `intextsep` above and below:
it ends the paragraph, and where it has no room it goes to the next page and the text after it goes with it, which may leave this page
short. In columns it stands in its column. The limits do not count it.

The figures keep their order. One that still waits for a page when a figure with `[H]` comes, or that is at the foot of the page, is set in
the text right above that, if the one with `[H]` stays on the page; else it goes to the next page before it. So it is with tables, which
are ordered by themselves.

What is inside begins at the left margin; `\centering` centers it. A caption of one line is centered always. The **short text** is
for the list of figures.

```texish
\begin{table}[h]
\centering
\caption{What the tide left}\label{finds}
\begin{tabular}{l r}
\toprule
Find & Number \\
\midrule
Whelks & 4 \\
Floats & 1 \\
\bottomrule
\end{tabular}
\end{table}

\autoref{finds} has the numbers.
```

The caption may stand above or below. The `\label` stands after the `\caption`, since the caption makes the number.

`\caption*{text}` is a caption without a number. It is in no list, and a `\label` has nothing to name there.

To change the look of all captions, use `\captionstyle` and `\captionnumberstyle`, or `\captionlayout`:

```texish
\renewcommand{\captionlayout}[name, num, title]{
  \leftpar{\inplace\captionstyle{\bfseries\name~\num.} \title}
}
\begin{figure}[h]
\hrule
\caption{A line}
\end{figure}
```

## Parts of a figure

```text
\begin{subfigure}[position][height][inner]{width}
…
\caption[short text]{text}\label{name}
\end{subfigure}
```

Several pictures or tables in one figure or table, each with a letter, a caption and a label of its own. `\caption` in a part is that
of the part; outside the parts it is that of the whole, above them or below.

```texish
\newcommand{\view}[height, color]{\picture[width=\linewidth, height=\height]{\fill{\color}\rect{0 0 \linewidth \height}}}
\begin{figure}[h]
\begin{subfigure}{0.45\linewidth}
\view{60pt}{lightsteelblue}
\caption{The harbor}\label{harbor}
\end{subfigure}\hfill
\begin{subfigure}{0.45\linewidth}
\view{40pt}{wheat}
\caption{The point, from the sea on a calm morning}\label{point}
\end{subfigure}
\caption{Two views: (\subref{harbor}) in spring, (\subref{point}) in fall}\label{views}
\end{figure}

\autoref{views} has the harbor in \ref{harbor}, and \autoref{point} the point.
```

This prints: Figure 1 has the harbor in 1a, and Figure 1b the point.

| Command | Prints |
|---|---|
| `\ref{name}` | the number of the figure with the letter of the part: 1a |
| `\autoref{name}` | the same after the word: Figure 1a |
| `\subref{name}` | the letter alone, for the caption of the whole: a |

`subtable` is the same with the spaces of the captions of tables. A part has a letter of what it stands in, so a `subtable` in a `figure`, a picture
beside its data, is the next part of that figure. The letters begin again in each figure and each table.

The width and the brackets are those of a [`minipage`](#a-minipage), but that without a position the parts of a row **stand by their
captions**. The first lines of the captions are level, and the pictures over them end at one height, however high each is. Where
the captions are above, their last lines are level, and what is under them begins at one height. With `[t]`, `[c]` or `[b]` a part
stands as a `minipage` does.

Parts stand in a row as words do: `\hfill` or `\quad` is between two, and an empty line or `\\` begins another row, `subfigurerowskip` below
the first. So `\vspace` is needed only for more than that.

- **`\caption{}`** in a part prints its letter alone, and **`\caption*{text}`** the text without a letter.
- **`\subcaption{text}`** is the caption of a part that is made with `\parbox` or `minipage`.
- **`\subcaptionbox{caption}{content}`** is a part as wide as its content. `\subcaptionbox{caption}[width][place]{content}` has a width, and
  the content in it at the `l`eft, in the middle, `c`, as without it, at the `r`ight, or `s`pread. A `\label` stands in the caption. A narrow picture makes a narrow caption, so give a
  width where the words need one.
- **`\ContinuedFloat`**, first in a `figure` or a `table`, goes on with the one before, on the next page for one: the caption has the same number and is
  not listed again, and the letters go on.

```texish
\begin{figure}[h]
\centering
\subcaptionbox{Glass\label{glass}}{\fbox{\phantom{\rule{70pt}{30pt}}}}\qquad
\subcaptionbox{Rope}[90pt]{\fbox{\phantom{\rule{50pt}{40pt}}}}
\caption{Finds of May}
\end{figure}
\begin{figure}[h]
\ContinuedFloat
\centering
\subcaptionbox{Cork\label{cork}}{\fbox{\phantom{\rule{70pt}{30pt}}}}
\caption{Finds of May, continued}
\end{figure}
The glass is in \ref{glass} and the cork in \ref{cork}.
```

Where the caption of the whole is `\caption*`, the figure has no number and `\ref` gives a part its letter alone.

The parts are not in the list of figures. With `\set listsubcaptions {on}` each has a line there under that of its figure.

To change the look, use `\thesubfigure` and `\thesubtable` for the letter, which `\ref` has too, and `\subcaptionstyle`, `\subcaptionnumberstyle` and
`\subcaptionlayout` for the caption. What `\captionstyle` and `\captionnumberstyle` say holds for the parts as well, until those of the parts are set.

```texish
\renewcommand{\thesubfigure}{\Alph{subfigure}}
\renewcommand{\subcaptionlayout}[num, title]{\captionpar{\inplace\subcaptionstyle\textbf{\num.} \title}}
\begin{figure}[h]
\centering
\subcaptionbox{Glass\label{glass}}{\fbox{\phantom{\rule{70pt}{30pt}}}}
\caption{A find}
\end{figure}
See \ref{glass}.
```

This prints: See 1A.

## Figures with text around them

```text
\begin{wrapfigure}[shape=rectangle]{side}{width}
…
\end{wrapfigure}
```

`wrapfigure` and `wraptable` stand at a margin where they are written, and the text goes around them. The top of the figure is level
with the capitals of the first line beside it, and at the head of a page it is at the very top.

- The **side** is `l` or `r`, the left margin or the right.
- The **width** is that of the figure and its caption.
- **`shape`** is the outline that the text follows: `rectangle`, `ellipse`, `triangleup`, `triangledown` or `diamond`, as large as the
  figure. Without it that is `rectangle`.

`\clearwrap` moves what follows below the figure. A heading, a listing and a framed box go below it by themselves.

A figure that has no room above the foot of its page goes to the next. A second one at the same margin stands `\intextsep` below the
first, with the text beside both; one at the other margin stands beside the first if there is room for text between the two.

```texish
\begin{wrapfigure}{l}{1.2in}
\picture[width=1.2in, height=0.8in]{\fill{lightsteelblue}\rect{0 0 1.2in 0.8in}}
\caption{The sea}
\end{wrapfigure}
The sea was calm on all nine mornings, and the sand was firm enough to walk on without boots. We went from the harbor to the
point and back, which is two miles, and wrote down everything that we found on the way.

\clearwrap
This paragraph stands below the figure.
```

## Tables of data

```text
\datatable[columns=…, headings=…, places=…, long=false]{rows}
```

Sets rows of data as a table. The rows are an expression: `readdata("stations.csv")`, a variable, or a list of maps.

- **`columns`** says which columns, in the order wanted. Without it, all of them.
- **`headings`** is what stands over the columns, in place of their names. A heading of several words is in braces.
- **`places`** gives the number of decimal places of a column, as in `places=sold 2`.
- **`long`** is for a table that goes on over several pages.

A column in which every entry is a number is aligned at the decimal points; any other is flush left.

```texish
\set stations {\seq{\map{name Harbor sold 12.5} \map{name Point sold 7}}}
\datatable[columns=name sold, headings=Station {Sold a day}, places=sold 1]{stations}
```

With a file `stations.csv` beside the document, the first line is `\set stations = {readdata("stations.csv")}`.

The table stands in a line, as a `tabular` does, so it can be put in a `table` or in `center`. For any other arrangement write a `tabular`
with `\tablerows`.

## Tables over several pages

A `longtable` is written as a `tabular` and stands between paragraphs. It goes on to the next page when a page is full. The rows down to the
first rule after a row are its head, and are printed on every page.

```texish
\begin{longtable}{l r}
\caption{Heights of the tide}\label{heights}
\toprule
Day & Feet \\
\midrule
Monday & 9.1 \\
Tuesday & 9.4 \\
\bottomrule
\end{longtable}
```

On the pages after the first, "Table 1, continued" stands over the head, and "Continued on the next page" at the foot of each but the last. The
words are `\continuedname` and `\tobecontinuedname`. An empty one leaves its line out.

## Listings

```text
\begin{listing}[places]
\caption{text}\label{name}
\begin{code}[language]
…
\end{code}
\end{listing}
```

Gives a listing a number and a caption. It stands where it is written, and a long one goes on to the next page. With **places**, as of a figure, it
floats and is not divided. `[H]` is as no places.

```texish
\begin{listing}
\caption{The mean of a list}\label{mean}
\begin{code}[python]
def mean(xs):
    return sum(xs) / len(xs)
\end{code}
\end{listing}

\autoref{mean} is short.
```

`\codenumberstyle` is the look of the line numbers of listings, and `\verbatimnumberstyle` that of what programs print.

## Numbered equations

The number of an equation counts through the document. `\counterwithin{equation}{section}` has it begin again in each section, with the
section's number before it: 2.1.

In `subequations` the equations share a number and have a letter each. A `\label` right after the `\begin` names them all.

```texish
\counterwithin{equation}{section}
\section{Tides}
\begin{subequations}\label{both}
\begin{equation}
a = b + c \label{first}
\end{equation}
\begin{equation}
d = e - f
\end{equation}
\end{subequations}
Equation \ref{first} is one of \ref{both}.
```

## Initials

```text
\dropcap[lines=2, gap=3, wordsep=0]{letter}{rest of the word}
```

Begins a paragraph with a large letter, and sets the rest of its word in small capitals.

- **`lines`** is how many lines the letter spans. `\dropcap[3]{L}{orem}` gives them without the name.
- **`gap`** is the space in points between the letter and the lines beside it.
- **`wordsep`** moves the rest of the word away from the letter, or nearer where it is less than 0.

```texish
\renewcommand{\dropcapstyle}{\normalfont\fontspec{Cinzel}\fontsize{10}\color{maroon}}
\dropcap[3]{T}{he} tide was out when we came down to the harbor, and the boats lay on their sides in the mud. Nobody was about. We
walked past the last of them to the sand, which was firm, and turned east toward the point, as we did on every one of the nine
mornings that this paper is about.
```

The letter is made as large as its lines, so the size in `\dropcapstyle` does not matter. In place of a letter there may be a framed one, a
drawing, or an image, as in `\dropcap[4]{\includegraphics{p.png}}{age of type}`. It is scaled as a whole to the height of its lines.
`\dropcap` begins the paragraph itself and has to stand between paragraphs. For a word of one letter, leave the last argument empty: `\dropcap{A}{}`.

Where the paragraph has fewer lines than the letter, the next one goes on beside it. All that is no plain paragraph begins under the letter: a
heading, a list, a quotation, a displayed formula, a table, another initial. `\clearinitial` has a paragraph begin there too.

## Notes in the margin

```text
\marginpar{text}
```

Sets a note in the margin beside the line it is written in, or the first line of a paragraph that begins right after it, in the size of the text and ragged at the right. The text is set as if the note were not there. The note is at the right, and in a
document printed on both sides at the outer margin. Notes that would overlap are moved apart. One that is wider
than the room beside the text is [warned of](#messages).

```texish
\geometry{margin=1.5in}
We found a glass float.\marginpar{Now in the harbor museum.} It was green.
```

## Endnotes

Notes that stand together at the end, of the text or of a chapter, and not at the foot of each page:

```texish
The lamp was lit in 1811,\endnote{See the log of the harbor, page 3.} and the keeper wrote it down.\endnote{\label{hand}In
his daughter's hand.} Note~\ref{hand} says whose hand it is.
\printendnotes
```

| Command | What it does |
|---|---|
| `\endnote{…}` | a number here, and the note in the list. `\endnote[*]{…}` with a mark of your own, which is not counted |
| `\endnotemark` `\endnotetext{…}` | the two halves, for a place where no note can be written: the number, and the text of the note with the last number. Both take a mark in brackets, `\endnotemark[*]` |
| `\printendnotes` | sets the notes that no list has yet, under the heading `\notesname`. `\printendnotes[contents]` puts the heading into the contents, and with `[optional]` nothing is said where there is no note |

The number is a link to the note, and the number of the note one back to the text. A `\label` in a note names it: `\ref` prints the number, `\autoref` "note 3", and `\pageref` the page of the list.

**A note may have all that a text has**, paragraphs, lists, formulas, code, footnotes and other endnotes. Notes in notes come last in the list. It may be in a heading, a caption or a table.

**What a note means is settled where it is written, and how it looks where it is printed.** A variable, a macro of yours and the number of a counter, `\thesection`, are those of the place where the note
is written, and so is the language. The font, the size and the width are those of the list, and `\thepage` is the page of the list; `\pageref` names another. What is counted in the
notes themselves, as an equation with a number, is counted where the list stands.

**Footnotes and endnotes** in one document have a count each. Give one of them another form of number:

```texish
\renewcommand{\theendnote}{\roman{endnote}}
The bell is struck twice.\footnote{At noon.} Nobody knows why.\endnote{Three reasons are given.}
\printendnotes
```

**All footnotes become endnotes** with one line at the beginning, after the packages:

```texish
\let\footnote\endnote
The bell is struck twice.\footnote{At noon.}
\printendnotes
```

**In a [`book`](https://github.com/texish/book/blob/v1.1.0/README.md)** the numbers begin again in each chapter. `\printendnotes` at the end of a chapter makes a section of it. In the back matter it makes a chapter, which the contents list, with the notes of
each chapter under its title, and the running head says "Notes to pages 12–19":

```texish
\usepackage{book}
\mainmatter
\chapter{The Lamp}
It was lit in 1811.\endnote{See the log.}
\chapter{The Tide}
It goes out.\endnote{And comes back.}
\backmatter
\printendnotes
```

With `\set endnotesbychapter {false}` the numbers go on through the book, and the list has no titles of chapters.

For notes in two columns set the heading yourself, and the list in `multicols`:

```texish
The bell is struck twice.\endnote{At noon.} Nobody knows why.\endnote{Three reasons are given.}
\section*{Notes}
\renewcommand{\endnotesheading}{}
\begin{multicols}{2}
\printendnotes
\end{multicols}
```

How the list looks is in [its settings](#initials-margin-notes-endnotes-the-index-and-the-list-of-works).

## A minipage

```text
\begin{minipage}[position][height][inner]{width}
…
\end{minipage}
```

A box with paragraphs of the given width, which stands in a line. What stands in brackets may be left out, or given by name:

| Option | What it does | Default |
|---|---|---|
| `pos`, the first | which part of it is at the baseline: `t` the first line, `c` the middle, `b` the last line | `c` |
| `height`, the second | how high it is | as high as its text |
| `inner`, the third | where the text stands in that height: `t`, `c` or `b`, or `s` for text spread over it by its own stretching space | as `pos` |

Where `inner` leaves space at the side that `pos` names, the edge of the box is at the baseline there, and not a line.

```texish
\noindent
\begin{minipage}[t]{0.45\textwidth}
The first column of two.
\end{minipage}\hfil
\begin{minipage}[t]{0.45\textwidth}
The second.
\end{minipage}
```

## The index

```text
\index{entry}
\printindex
```

`\index` marks a place and prints nothing. `\printindex` prints the heading "Index" and all entries in alphabetical order with their pages,
in two columns. `\index` stands on one line of the source.

| Written | Gives |
|---|---|
| `\index{tide}` | an entry with this page |
| `\index{tide!neap}` | an entry under "tide" |
| `\index{Tempest@The Tempest}` | the entry printed as after the `@`, in the place of what is before it |
| `\index{tide\|textbf}` | this page number in bold; any command that takes a text will do |
| `\index{tide\|(}` … `\index{tide\|)}` | all pages between the two, as a range |
| `\index{flood\|see{tide}}` | "see tide" in place of a page |
| `\index{ebb\|seealso{tide!neap; moon}}` | "see also", with two entries, one of them under another |

```texish
\section{Tides}
The tide\index{tide} is highest at the full moon.\index{tide!spring}\index{moon|textbf}\index{flood|see{tide}}

\printindex[note=Pages in bold have the explanation.]
```

`\printindex[note=…]` has a note under the heading. Pages that follow one another are made a range only where `|(` and `|)` mark one;
`\set indexranges {all}` makes them ranges always.

The order and the letters over the groups are those of the language of the text, `\selectlanguage`. `\set sortlanguage {de-u-co-phonebk}` asks for
another order by its language tag. A `see` may name its entry in capitals or small letters, as that language has them: in Turkish `see{ığdır}` leads to
"Iğdır". One that leads to no entry is warned of.

## A list of references

```text
\cite{key, key, …}
\begin{thebibliography}{widest number}
\bibitem{key} text
\end{thebibliography}
```

`thebibliography` is a numbered list, under the heading "References", that you write by hand. Its argument is a number as wide as the widest in the list, `9` or `99`, and the texts begin after the room for it. `\cite` prints the numbers in brackets. Its keys
are parted by commas, spaces or both.

```texish
The tables are old \cite{lubbock}, and the theory is older \cite{newton, lubbock}.

\begin{thebibliography}{99}
\bibitem{newton} Isaac Newton. \textit{Principia}. 1687.
\bibitem{lubbock} John Lubbock. \textit{On the Tides}. 1830.
\end{thebibliography}
```

To have the list made from a file of works, use [`bibliography`](https://github.com/texish/bibliography/blob/v1.1.0/README.md).

## The page number and the running head

`\footline` is what is set at the foot of each page, and `\headline` at the top. Each is one line as wide as the text, in which `\hfil`
pushes to the sides. `\renewcommand{\footline}{}` leaves the page number out.

```texish
\renewcommand{\headline}{\inplace\headlinestyle Tides\hfil\the\firstsubmark}
\renewcommand{\footline}{\inplace\footlinestyle\hfil Page \thepage}
\section{The walk}
Text.
```

`\firstsubmark` is the title of the first section on the page.

`\thepage` is the number of the page as it is printed. `\folionumber` says in which numerals: `\renewcommand{\folionumber}[n]{\roman{\n}}` numbers the pages
i, ii, iii, and references and the contents follow. `\folio` is the number in those numerals and nothing else, and `\thepage` is `\folio` until it is
defined otherwise, as `\renewcommand{\thepage}{A-\folio}`.

## Printing on both sides

`\geometry{twoside}` makes the inner and the outer margins change sides from page to page.

| Command | What it does |
|---|---|
| `\ifrecto{a}{b}` | a on a page with an odd number, b on the others |
| `\iftwoside{a}{b}` | a in a document printed on both sides, b in any other |
| `\ifrightbound{a}{b}` | a in a document that is bound at the right, as one that begins with `\rtl` is |
| `\cleardoublepage` | ends the page, and leaves an empty one where that is needed for the next to be a right-hand page |

```texish
\geometry{twoside}
\renewcommand{\footline}{\inplace\footlinestyle\ifrecto{\hfil\thepage}{\thepage\hfil}}
The number is at the outer edge.
\cleardoublepage
This is page 3.
```

## Settings and styles

A setting is changed with `\set name {value}`. A style, a layout and a word are macros, changed with `\renewcommand{\name}{…}`, or added to with
`\addto\name{…}`. [Styling](../../styling.md) explains how the names are made, what a layout is, and how to write a theme.

```texish
\set sectionabove {20pt plus 4pt}
\addto\sectionstyle{\color{navy}}
\section{The walk}
Text.
```

"Headings" stands here for the typeface that [`\headingfont`](typefaces.md) chooses, and "text" for that of the document.

### The page and the paragraph

| Name | What it is | Default |
|---|---|---|
| `baselineskip` | the distance of lines | 12 |
| `parindent` | the indent of the first line | 15 |
| `parskip` | the space between paragraphs, which only stretches, and only where pages are filled to the foot | 0pt plus 1pt |
| `\raggedbottom`, `\flushbottom` | pages may end above the foot, or are stretched to it | `\raggedbottom` |
| `emergencystretch` | what is lent to the lines of a paragraph that cannot be broken well | 3em |
| `\footline`, `\headline` | the foot and the head of a page | the page number; none |
| `\footlinestyle` | the page number | text, 10 points |
| `\headlinestyle` | a running head | text, 9 points, italic |
| `\folionumber{n}` | the numerals of the pages | those of the document |
| `\folio`, `\thepage` | the number of this page, and what is printed and referred to | `\folionumber{\value{page}}`; `\folio` |

### The title and the abstract

| Name | What it is | Default |
|---|---|---|
| `\titlestyle`, `\subtitlestyle` | the title and the subtitle | headings, `\LARGE` and 13 points |
| `\authorstyle`, `\datestyle` | the author and the date | text, `\large` |
| `\titleblockabove`, `\titleblockbelow` | the space around the whole | 2em; 2.5em plus .3em minus .5em |
| `\titlesep` | between the title and the subtitle | .2em |
| `\subtitlesep` | between these and the author | 1.5em |
| `\authorsep` | between the author and the date | .947em |
| `\titleblocklayout{title}{subtitle}{author}{date}` | the arrangement | centered lines |
| `\settitleblock` | runs that layout with the four, and those that are not given are empty: for a title page of your own | |
| `\abstractname` | the word over the abstract | Abstract |
| `\abstractheadingstyle` | how that is set | headings, `\small`, bold |
| `\abstractstyle` | the text | text, `\small` |
| `abstractindent` | how far it is set in at each side | 2.5em of the text |
| `\abstractparindent` | the indent of its paragraphs | 1.541em |
| `abstractabove`, `abstractbelow` | the space around it | 8pt plus 4pt minus 4pt; 6pt plus 3pt minus 3pt |
| `abstractheadingsep` | between the word and the text | 4.67pt plus 2pt minus 2pt |
| `\abstractopen{name}`, `\abstractclose` | what is set over the text and under it | the word; nothing |

The spaces of the title block are macros, so that an `em` in them is that of the text where `\maketitle` stands. `\renewcommand{\titlesep}{6pt}` changes one, and so does
`\set titlesep {6pt}`.

### Headings

| Name | What it is | `section` | `subsection` | `subsubsection` |
|---|---|---|---|---|
| `\…style` | the heading, bold | `\Large` | `\large` | `\normalsize` |
| `\…numberstyle` | its number, over that | nothing | nothing | nothing |
| `\…above` | the space above | 3.5ex plus 1ex minus .2ex | 3.25ex plus 1ex minus .2ex | 3.25ex plus 1ex minus .2ex |
| `\…below` | the space below | 2.3ex plus .2ex | 1.5ex plus .2ex | 1.5ex plus .2ex |
| `\…numbersep` | between the number and the title | 1.125em | 1.125em | 1.15em |
| `\…layout{num}{title}` | the arrangement | flush left | flush left | flush left |

| Name | What it is | `paragraph` | `subparagraph` |
|---|---|---|---|
| `\…style` | the title | headings, `\normalsize`, bold | the same |
| `\…numberstyle` | its number, over that | nothing | nothing |
| `\…above` | the space above | 3.25ex plus 1ex minus .2ex | the same |
| `\…numbersep` | between the number and the title | 1.15em | the same |
| `\…titlesep` | between the title and the text | 1em | the same |
| `\…layout{num}{title}` | the arrangement; the number is empty where there is none | flush left | with an indent |

- The spaces above and below go by the text around the heading, `ex` and `em` too, and `…numbersep` by the type of the heading.
- They are macros, and `\set sectionabove {20pt plus 4pt}` replaces one as well as `\renewcommand` does.
- A heading straight below another has the space below that one, and none of its own.
- `secnumdepth` and `tocdepth` are [counters](#how-deep-the-numbers-go), both 3.

In a layout, `\headinghang{…}` sets the number and what stands between it and the title, and the further lines of a long title begin
where the title does, not under the number. The style stands in a group around the whole, so that its line distance counts above the first line too:

```texish
\renewcommand{\sectionlayout}[num, title]{
  {\inplace\sectionstyle\leftpar{\if {given(num)}\headinghang{\num\hspace{\sectionnumbersep}}\fi\title}}
}
\section{The walk along the shore from the harbor to the old light and back again before the tide}
Text.
```

### The contents and the lists of figures, tables and listings

| Name | What it is | `contentssection` | `contentssubsection` | `contentssubsubsection` | `figurelist` |
|---|---|---|---|---|---|
| `\…style` | the number and the title | bold | nothing | nothing | nothing |
| `\…pagestyle` | the page | bold | nothing | nothing | nothing |
| `…above` | the space above the line | 1em plus 1pt | 0pt | 0pt | 0pt |
| `\…indent` | how far in it begins | 0pt | 1.5em | 3.8em | 1.5em |
| `\…numberwidth` | the room for the number, after which the title begins | 1.5em | 2.3em | 3.2em | 2.3em |
| `…dots` | `on` or `off`: dots before the page | `off` | `on` | `on` | `on` |
| `\…layout{num}{title}{page}` | the arrangement | | | | |

`contentsparagraph…` and `contentssubparagraph…` have the same names, with an indent of 7em and 10em and room for the number of 4.1em and 5em. `tablelist…` and
`listinglist…` follow `figurelist…` until they are set.

A number that is too wide for its room moves its title to 0.3em after it. For all lines, `\contentspagewidth` is the room for the page, 1.55em, and `\contentspagemargin` the width at the
right that a title of several lines keeps clear, 2.55em.

Each of these layouts is a `\contentsline{style}{indent}{numberwidth}{num}{title}{page}`: the number and the title, dots, and the page. With `[leader=off]` before the arguments there are no dots. A
long title goes on below itself. A layout of your own may use it too:

```texish
\renewcommand{\contentssectionlayout}[num, title, page]{
  \contentsline[leader=off]{\itshape}{0pt}{20pt}{\num}{\title}{\page}
}
\tableofcontents
\section{The walk}
Text.
```

### Lists, quotations, verse and alignment

| Name | What it is | Default |
|---|---|---|
| `labelsep` | between the mark and the text | .5em |
| `listparindent` | the indent of the paragraphs of an item after its first | 0 |
| `\itemlabelstyle` | bullets and numbers | nothing |
| `\descriptionlabelstyle` | the term of `\item[term]` | text, in the size around it, bold |
| `\quoteabove`, `\quotebelow` | the space around a quotation | that of a list of its level |
| `\quoteindent` | how far it is set in at each side | the margin of its level |
| `\quoteparsep` | between its paragraphs | 4pt plus 2pt minus 1pt |
| `quoteparindent` | their indent | 0 |
| `\quotestyle` | the text | nothing: as the text around it |
| `\quoteopen`, `\quoteclose` | what is set over it and under it | nothing |
| `quotationparsep`, `\quotationparindent` | between the paragraphs of a `quotation`, and their indent | 0pt plus 1pt; 1.5em |
| `\verserunoverindent` | how much further in a long line of verse goes on | 1.5em |
| `blockquotelines` | the lines of the longest quotation that `\blockquote` runs in | 3 |
| `\versestanzasep` | between stanzas | that of `\quoteparsep` |
| `\centerabove`, `\centerbelow` | the space around `center` | that of a list of its level |
| `newparagraphskip` | what a list, a quotation or `center` has more, above and below, after a blank line | 2pt plus 1pt minus 1pt |

The other names of `quotation…` and `verse…` are those of `quote…`, and follow it until they are set; `flushleftabove`, `flushrightabove` and their `…below` follow `centerabove`
and `centerbelow`.

A list or a quotation in another is one level further in, and has the margin and the spaces of its level:

| What it is | Level 1 | Level 2 | Level 3 | Level 4 and on |
|---|---|---|---|---|
| how far it is set in | `leftmargini` 2.5em | `leftmarginii` 2.2em | `leftmarginiii` 1.87em | `leftmarginiv` 1.7em |
| the space around a list | `listabove`, `listbelow` 8pt plus 2pt minus 4pt | `sublistabove`, `sublistbelow` 4pt plus 2pt minus 1pt | `subsublistabove`, `subsublistbelow` 2pt plus 1pt minus 1pt | as level 3 |
| between the paragraphs of an item | `parsep` 4pt plus 2pt minus 1pt | `subparsep` 2pt plus 1pt minus 1pt | `subsubparsep` 0pt | as level 3 |
| what is added to that between two items | `itemsep` 4pt plus 2pt minus 1pt | `subitemsep` 2pt plus 1pt minus 1pt | `subitemsep` | `subitemsep` |

### Captions, tables and listings

| Name | What it is | Default |
|---|---|---|
| `\captionstyle` | a caption | nothing |
| `\captionnumberstyle` | "Figure 1:", over that | nothing |
| `captionraggedbelow` | the measure under which a caption of several lines is ragged at the right, and not justified | `auto`: an alphabet and a half in the type of the caption |
| `\captionlayout{name}{num}{title}` | the arrangement | one line centered, more justified |
| `abovecaptionskip`, `belowcaptionskip` | the space between a caption and what is above or below it in the figure | 10 |
| `tablecaptionabove`, `tablecaptionbelow` | the same for tables | those two |
| `\subcaptionstyle` | the caption of a part | `\small`, and over that `\captionstyle` |
| `\subcaptionnumberstyle` | "(a)", over that | `\captionnumberstyle` |
| `\subcaptionlayout{num}{title}` | its arrangement | as `\captionlayout` |
| `\thesubfigure`, `\thesubtable` | the letter of a part, in references too | `\alph{subfigure}`, `\alph{subtable}` |
| `subcaptionskip` | the space between a part and its caption | 6 |
| `subfigurerowskip` | the space below a row of parts | 12 |
| `listsubcaptions` | `on` or `off`: whether the parts are in the list of figures or tables | `off` |
| `\subfigurelistlayout{num}{title}{page}`, `\subtablelistlayout` | their lines there | under the title of the figure |
| `intextsep` | the space around a figure at a margin or here | 12pt plus 2pt minus 2pt |
| `\datatableheadingstyle` | the headings of `\datatable` | nothing |
| `longtableabove`, `longtablebelow` | the space around a `longtable` | 12pt plus 4pt minus 4pt |
| `\continuedstyle`, `\tobecontinuedstyle` | its two lines | nothing; italic |
| `continuedbelow`, `tobecontinuedabove` | the space between them and the table | `tablecaptionbelow`; 3 |
| `\continuedlayout{name}{num}`, `\tobecontinuedlayout` | their arrangement | centered; flush right |
| `listingabove`, `listingbelow` | the space around a listing | 8pt plus 2pt minus 2pt |
| `codeabove`, `codebelow`, `verbatimabove`, `verbatimbelow` | the space around `code` and `verbatim` where they stand alone | 8pt plus 2pt minus 4pt |
| `listingcaptionabove`, `listingcaptionbelow` | the space around its caption | 6 |
| `\codenumberstyle`, `\verbatimnumberstyle` | line numbers | 0.8 of the size, gray |

`\captionpar{…}` sets the whole of a caption as `\captionlayout` does, on one line in the middle, or as a paragraph where it is longer:

```texish
\renewcommand{\captionlayout}[name, num, title]{\captionpar{\inplace\captionstyle\textbf{\name~\num.} \title}}
\begin{figure}[h]
\centering \picture[width=80pt, height=20pt]{\fill{lightblue}\rect{0 0 80 20}}
\caption{The sand}
\end{figure}
```

### Initials, margin notes, endnotes, the index and the list of works

| Name | What it is | Default |
|---|---|---|
| `dropcaplines`, `dropcapsep`, `dropcapwordsep` | the options of `\dropcap` where none are given | 2, 3, 0 |
| `\dropcapstyle` | the letter | nothing |
| `\dropcaptextstyle` | the rest of the word | small capitals |
| `marginparwidth` | the width of a note | 65 |
| `marginparsep` | between the text and the note | 11 |
| `marginparabove` | the least space between two notes | 5 |
| `\marginparstyle` | the note | text, `\normalsize`, ragged right |
| `\endnotesheading` | the heading of the endnotes | `\section*{\notesname}`, and in the back matter of a `book` a chapter |
| `endnotesbychapter` | in a `book`, `true`: the numbers begin again in each chapter | `true` |
| `\endnotestyle` | a note in the list | `\footnotesize`, with closer lists |
| `\endnotenumberstyle` | its number there | nothing |
| `\endnotelayout{number}{text}` | the arrangement of the two | the number hung at the left of the text |
| `endnoteabove`, `\endnotesbelow` | the space above a note, and below the list | 2pt plus 1pt; as `bibitemsbelow` |
| `endnotenumberwidth`, `\endnotenumbersep` | the room for the number, `auto` for that of the widest; the space after it | `auto`, .5em |
| `\endnoteparindent` | the indent of the further paragraphs of a note | 1em |
| `\endnotegroupstyle` | the title of a chapter over its notes | bold |
| `\endnotegrouplayout{name}{num}{title}` | its arrangement; without a number the first two are empty | Chapter 8 · Lists |
| `\endnotegroupabove`, `endnotegroupbelow` | the space above and below it | as `\sectionabove`; 4pt |
| `\endnoteheadlayout{first}{last}` | the running head over notes to these pages, in a `book` | Notes to pages 12–19 |
| `indexcolumns` | the number of columns | 2 |
| `indexcolumngap` | the space between them | 35 |
| `indexsubentryindent`, `indexsubsubentryindent` | how far in a subentry is, and one of that | 20, 30 |
| `indexentryhang` | how far from the edge of the column an entry's other lines are | 40 |
| `\indexentrystyle` | the entries | nothing |
| `\indexentrylayout{level}{term}{pages}` | the arrangement of one | term, comma, pages |
| `\indexgroupstyle` | the letter over a group | bold |
| `\indexgrouplayout{letter}` | its arrangement | flush left |
| `indexgroupabove` | the space above it | 10pt plus 5pt minus 3pt |
| `indexranges` | `marked` or `all` | `marked` |
| `indexcontinued` | `on`: an entry whose subentries go on in the next column is repeated there | `on` |
| `\indexcontinuedlayout{level}{term}` | the arrangement of the repeated entry | term (continued) |
| `\indexlevelsep` | between an entry and its subentry after "see" | a comma and a space |
| `\headnotestyle`, `\headnotelayout{text}`, `headnotebelow` | the note under the heading, and the space below it | nothing; flush left; 8pt plus 3pt |
| `bibitemsep`, `bibitemsbelow` | the space between two entries of `thebibliography`, and that below the last | 8pt plus 4pt minus 2pt; 10pt plus 3pt minus 5pt |

### The words

| Macro | Default | Macro | Default |
|---|---|---|---|
| `\abstractname` | Abstract | `\equationname` | Equation |
| `\contentsname` | Contents | `\itemname` | item |
| `\listfigurename` | List of Figures | `\footnotename` | footnote |
| `\listtablename` | List of Tables | `\continuedname` | continued |
| `\listoflistingsname` | List of Listings | `\tobecontinuedname` | Continued on the next page |
| `\sectionname` | Section | `\refname` | References |
| `\subsectionname` | Subsection | `\indexname` | Index |
| `\subsubsectionname` | Subsubsection | `\indexsymbolsname` | Symbols |
| `\appendixname` | Appendix | `\indexnumbersname` | Numbers |
| `\figurename` | Figure | `\indexothername` | Other scripts |
| `\tablename` | Table | `\indexcontinuedname` | continued |
| `\listingname` | Listing | `\seename`, `\alsoname` | see, see also |
| `\codelinename` | Line | `\glossaryname`, `\acronymname` | Glossary, Abbreviations |
| `\paragraphname` | Paragraph | `\subparagraphname` | Subparagraph |
| `\pagename` | page, before a number by `\autopageref` | `\notesname`, `\endnotename` | Notes, note |

## For writers of packages

`document` is made of smaller packages, each of which can be loaded alone.

**[`base`](base.md)** has the alignment, the quotations and verse, the type sizes, the spaces and the logos, and sets the text in Latin Modern Roman 10 on 12.
It has no headings, lists, figures or page numbers. Use it for a poster or a card.

**[`blocks`](blocks.md)** gives the space around something that stands between paragraphs. `\beginblock` ends the paragraph before it, and `\blockspace{space}` is
written above and below. Where two blocks meet, the larger of their spaces is kept, and there is none at the top of a page.

**[`currentlabel`](currentlabel.md)** is what a `\label` names. An environment with a number sets `currentlabel` to the number, `currentlabeltype` to the word for
`\autoref` and `currentlabelname` to the title, between `\keeplabel` and `\restorelabel`. `\counternumber{name}` is the number of a counter as it is
printed, with that of the section or chapter it is counted within.

```texish
\newcounter{task}
\newcommand{\taskname}{Task}
\newenvironment{task}{
  \beginblock\blockspace{6pt}
  \keeplabel
  \stepcounter{task}
  \keep\set currentlabel {\counternumber{task}}
  \keep\set currentlabeltype {\taskname}
  \keep\set labelawaits {}
  \noindent\textbf{\taskname~\currentlabel.}\ 
}{
  \par\blockspace{6pt}\restorelabel\endparenv
}
\begin{task}\label{sweep}
Sweep the deck.
\end{task}
Begin with \autoref{sweep}.
```

A layout is given every piece of an element, and those the document did not write are empty. `\if {given(piece)}` asks, and
`\ifwritten{piece}{yes}{no}` does where the piece may hold a footnote, as a subtitle may: it looks at what is written and does not
set it, so that the footnote is there once.

```texish
\renewcommand{\titleblocklayout}[title, subtitle, author, date]{
  {\inplace\titlestyle\leftpar{\title}}
  \ifwritten{\subtitle}{\vspace{\titlesep}{\inplace\subtitlestyle\leftpar{\subtitle}}}{}
  \ifwritten{\author}{\vspace{\subtitlesep}{\inplace\authorstyle\leftpar{\author}}}{}
}
\title{The Harbor}
\subtitle{A walk\footnote{Nine mornings.}}
\maketitle
```

A heading of another kind is made with `\headinglabel`, `\headingset` and `\headingend`, which keep it with its text; the head of
`packages/document.texish` describes them.

## Messages

**`\label{f} comes before the caption it is to refer to, so \ref{f} prints nothing; put it after the caption`**. In a figure, a table or a listing the
caption makes the number.

```texish error
\begin{figure}
\label{f}\caption{The sea}
\end{figure}
```

```text
Warning: \label{f} comes before the caption it is to refer to, so \ref{f} prints nothing; put it after the caption (line 2, column 1):
```

**`the parts have captions and the whole has none`**. Write a `\caption` outside the parts, or `\caption*`.

```texish error
\begin{figure}[h]
\begin{subfigure}{100pt}Glass\caption{A find}\end{subfigure}
\end{figure}
```

```text
Warning: \begin{figure}: the parts have captions and the whole has none, so \ref to a part prints its letter without a number; write a \caption outside the parts, or \caption* for one without a number (line 3, column 1):
```

**`the part has no caption, and so no letter`**. Its `\caption` is missing. An empty one prints the letter.

```texish error
\begin{figure}[h]
\begin{subfigure}{100pt}Glass\end{subfigure}
\caption{Finds}
\end{figure}
```

```text
Warning: \begin{subfigure}: the part has no caption, and so no letter; write a \caption in it, which may be empty, \caption{}, or make it a minipage (line 2, column 30):
```

**`\begin{subfigure} is for a part of a figure or a table`**. It stands outside of one. Put a `figure` around the parts.

```texish error
\begin{subfigure}{100pt}Glass\caption{A find}\end{subfigure}
```

```text
\begin{subfigure} is for a part of a figure or a table, and stands in one, between \begin{figure} and \end{figure} (line 1, column 1):
```

**`the label 'a' has no number`**. The `\label` stands after a `\section*` or in plain text. Use `\nameref` or `\pageref`, or number the heading.

```texish error
\section*{Thanks}\label{thanks}
See \ref{thanks}.
```

```text
Warning: \ref: the label 'thanks' has no number (line 2, column 5):
```

**`text comes before the first \item`**. The text is printed, but belongs to no item. Settings may stand there.

```texish error
\begin{itemize}
Shells
\item Glass
\end{itemize}
```

```text
Warning: \begin{itemize}: text comes before the first \item; perhaps an \item is missing (line 2, column 1, to line 4):
```

**`there is no label 'lamport'`**. The name in a `\ref` or a `\cite` is misspelled, or its `\label` or `\bibitem` is missing.

```texish error
See \autoref{wlak}.
```

```text
Warning: \autoref: there is no label 'wlak' (line 1, column 5):
```

**`\dropcap must be used between paragraphs`**. It stands in the middle of a paragraph. Leave a blank line before it.

```texish error
Text \dropcap{T}{he} moon
```

```text
\dropcap must be used between paragraphs (line 1, column 6):
```

**`\marginpar: the note is 65pt wide`**. The margin of the page has less room than that.

```texish error
\geometry{a5paper, margin=0.4in}
A float.\marginpar{Now in the harbor museum.}
```

```text
Warning: \marginpar: the note is 65pt wide, and there is room for 17.8pt beside the text; a wider margin of the page, or a smaller marginparwidth, makes it fit (line 2, column 9):
```

**`the margin is l or r`**. The first argument of a `wrapfigure` is its side, and the second its width.

```texish error
\begin{wrapfigure}{right}{1.8in}
x
\end{wrapfigure}
```

```text
\begin{wrapfigure}: the margin is l or r, for left or right, not 'right', as in \begin{wrapfigure}{r}{1.8in} (line 1, column 1):
```

**`there is no macro '…' to add to`**. The name after `\addto` is misspelled, or the package that has it is not loaded yet.

```texish error
\addto\sectonstyle{\color{navy}}
```

```text
\addto: there is no macro 'sectonstyle' to add to (line 1, column 1):
```

**`\endnote: the notes are not printed`**. There are notes after the last `\printendnotes`, or there is none. The place is that of the first of them.

```texish error
The lamp was lit in 1811.\endnote{See the log.}
```

```text
\endnote: the notes are not printed; \printendnotes sets them where it stands (line 1, column 26):
```

**`\printendnotes: there is no note before it to print`**. `\printendnotes[optional]` says nothing, for a chapter that may have none.

**`'see' leads to '…', which is not in the index`** and **`the range of '…' begins here with |( and ends nowhere`** name an `\index` that has no
partner.

**`overfull \hbox`** names a line that is wider than the text: a `\centerline` that is too long, for which `\centerpar` is better, or a word that cannot
be hyphenated.

## What it does not do

- It has no `\chapter` and no `\part`. They are in [`book`](https://github.com/texish/book/blob/v1.1.0/README.md).
- `\maketitle` makes no page of its own. Write `\clearpage` after it for one.
- It has one column. [`\begin{multicols}{2}`](../pages.md#columns) sets text in several.
- `\subparagraph` is the lowest heading.
- The sizes of titles, headings and notes are those of a text of 10 points, and do not grow with `\fontsize{11}`.
- Theorems and proofs are in [`math`](https://github.com/texish/math/blob/v1.1.1/README.md), and framed boxes in [`box`](https://github.com/texish/box/blob/v1.1.0/README.md).

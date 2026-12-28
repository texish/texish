# slides

`slides` sets the pages of a talk: wide slides in large type, which can be shown step by step, printed as a handout, or printed with notes.

```text
\use{slides}
```

It loads [`document`](document.md), so lists, tables, formulas, listings and figures are written as in any document.

## A small talk

```texish
\use{slides}

\title{When Lines Are Clear}
\author{Ann Lee}
\titleslide

\begin{slide}[Four beats ask]
Ash rings, \pause and Birch answers.
\notes{Ring the bell here.}
\end{slide}

\begin{slide}[The code]
\begin{itemize}
\item One beat: attention
\item Four beats: is the line clear?
\end{itemize}
\end{slide}
```

This gives a title slide and two slides with a title at the top. The first of the two is two pages of the PDF, since the words after `\pause` appear on the second.

## Slides

```text
\begin{slide} picture:{file} place:top steps:off [title]
…
\end{slide}
```

- **title:** stands at the top. It can be left out.
- **picture:** a picture that fills the slide, cut where it is too wide or too high. The title and the words stand at its foot.
- **place:** `top` or `middle`: where the text is in the height that is left. The default is `slideplace`, which is `top`.
- **steps:** `on` has the items of its lists come one after another. The default is `off`.

The options stand before the title.

```texish
\begin{slide} place:middle steps:on [What the bells say]
\begin{enumerate}
\item Is the line clear?
\item It is.
\end{enumerate}
\end{slide}
```

```text
\titleslide picture:{file}
```

Makes a slide of `\title`, `\subtitle`, `\author` and `\date`. `\maketitle` does the same.

`\alert{words}` sets words in the accent color. `\footnote` puts its note at the foot of the slide.

## Parts of a talk

```text
\section{name}
\tableofcontents
```

`\section` stands between two slides. It makes a slide with the name of the part, and the name is at the foot of the slides after it. `\set sectionslides {off}` leaves
the slide out and keeps the name.

`\tableofcontents` lists the parts. Between slides it makes a slide with the heading "Contents"; in a slide it is the list alone.

```texish
\tableofcontents
\section{Bells}
\begin{slide}[One beat]
Attention.
\end{slide}
```

For a heading in a slide write `\section*`.

## Step by step

```text
\pause
\appear{text}
\appear from:2 to:3 {text}
```

- After `\pause`, the rest of the slide appears one step later. Right after `\item` it has the bullet or the number wait too: `\item \pause Birch answers.` The term of a `description` does not wait.
- `\appear{text}` has only this text appear a step later.
- **from:** and **to:** are the first and the last step at which the text is there. Without `to:` it stays.

Each step is a page of the PDF; all have the number of the slide. Everything has its place from the first step on, so nothing moves. The commands may stand in a list, a table, a
formula, a column or a drawing.

```texish
\begin{slide}[The answer]
\begin{tabular}{l l}
Ash & asks \\
Birch & \appear{answers} \\
\end{tabular}

\appear from:1 to:1 {Listen.}
\end{slide}
```

## Columns

```text
\begin{columns} widths:{1 1} gap:8mm place:top
…
\nextcolumn
…
\end{columns}
```

- **widths:** the parts of the width that the columns take, as many as there are columns. The default is `{1 1}`.
- **gap:** the space between them. The default is `slidecolumngap`.
- **place:** `top`, or `middle` for columns whose middles are on one line.

```texish
\begin{slide}[Two sides]
\begin{columns} widths:{3 2}
The signal box sends the train.
\nextcolumn
The next box takes it.
\end{columns}
\end{slide}
```

## Handouts and notes

```text
\notes{text}
\set slideoutput {screen}
```

`\notes` in a slide says what is to be printed under it on a sheet of notes. It is not on the slide.

`slideoutput` chooses what is made:

| Value | Pages |
|---|---|
| `screen` | the slides, step by step. This is the default |
| `handout` | each slide once, as at its last step |
| `notes` | a sheet of paper for each slide, with its notes under it |

It may be set before the package is loaded. So the talk stays as it is, and a file beside it makes the handout:

```text
\set slideoutput {handout}
\include{talk.texish}
```

`\arrange nup rows:3 cols:2` before the first slide of a handout puts six slides on a sheet.

```texish
\set slideoutput {notes}
\begin{slide}[Four beats ask]
Ash rings.
\notes{Ring the bell here.}
\end{slide}
```

## A look of your own

```texish
\set slidefill {#16213a}
\set slidecolor {#f4efe4}
\set slideaccentcolor {#f2b134}
\def headingfont {cinzel}
\begin{slide}[Night]
\begin{itemize}
\item The signals are lit.
\end{itemize}
\end{slide}
```

For slides that are not as wide, `\set slidewidth {120mm}` gives the form 4:3.

## Settings and styles

[Styling](../../styling.md) explains the names. `slidesize` is the size of the text, and all other sizes go by it: `\small`, `\large` and the like too.

| Name | What it is | Default |
|---|---|---|
| `slideoutput` | `screen`, `handout` or `notes` | `screen` |
| `slidewidth`, `slideheight` | the size of a slide | 160mm, 90mm |
| `slidemargin` | the margins at the left and the right | 13mm |
| `slideabove`, `slidebelow` | from the top to the title, and under the text | 11mm, 13mm |
| `slidefootbelow` | under the foot | 6mm |
| `slidefill` | the color of the slide | white |
| `slidecolor` | the text | #22303c |
| `slideaccentcolor` | bullets, bars and `\alert` | #1f6f8b |
| `slidequietcolor` | the foot, captions and dates; `auto` is a fainter color of the text | `auto` |
| `slidepicturecolor` | the words on a picture | white |
| `slidepicturefill` | what the picture fades to under them | black |
| `slidesize` | the size of the text | 14pt |
| `\slidestyle` | the text | `docfont`, lines 1.3 of the size apart |
| `\slidetitlestyle` | the title | `headingfont`, 1.5 of the size, bold |
| `\slidetitlelayout title` | its arrangement | flush left |
| `slidetitlesep` | from the title to the text | 7.5mm |
| `slideplace` | where the text is, `top` or `middle` | `top` |
| `\slidefootstyle` | the foot | `docfont`, 0.68 of the size |
| `\slidefootlayout section num` | its arrangement | the part at the left, the number at the right |
| `slideparagraphsep` | between paragraphs | 0.55em |
| `listindent` | how far a list is set in | 1.25em |
| `listabove`, `listbelow` | above a list and below it, beside `slideparagraphsep` | 0.55em |
| `slidecolumngap` | between columns | 8mm |
| `sectionslides` | `on` or `off`: a slide for each `\section` | `on` |
| `\slidename` | the word `\autoref` has for a slide | Slide |
| `slidenotespaper`, `slidenotesmargin` | the paper of the notes, and its margins | letter, 22mm |
| `slidenotessep` | from the slide to the notes | 9mm |
| `slidenotesrulecolor` | the line around the slide there | #b8b8b8 |
| `\slidenotesstyle` | the notes | `docfont` 13 regular |

A length in em goes by the size of the text where it is used, so these grow with `slidesize`. To give one in em write `\def listindent {2em}`;
`\set listindent {2em}` measures it at once, where it stands.

The typeface is Alegreya Sans where the document has not set `\docfont` before `\use{slides}`. The title slide has the styles and spaces of the
[title of `document`](document.md#the-title-and-the-abstract), and the slide of a section those of its headings. `\sectionsnumbered` is 0; `\def sectionsnumbered {1}` numbers the parts.

## Messages

**`slide 3 has too much on it; it is …pt high, and there is room for …pt`**. Take something away, or make a second slide of it. The slide is made, and what is too much
runs over its foot.

**`\pause: it is a step of a slide, and there is no slide here`**. It stands outside `\begin{slide} … \end{slide}`.

```texish error
Text \pause and more.
```

```text
\pause: it is a step of a slide, and there is no slide here (line 1, column 6):
```

**`it is a slide of its own, and stands between two slides`**. A `\section` is in a slide.

```texish error
\begin{slide}[Bells]
\section{Why}
\end{slide}
```

```text
\section: it is a slide of its own, and stands between two slides; a heading in a slide is \section* (line 2, column 1):
```

**`a slide cannot be in another`**. An `\end{slide}` is missing before it.

**`there are only 2 columns here`**. There is one `\nextcolumn` too many, or `widths:` names too few.

```texish error
\begin{slide}
\begin{columns} a \nextcolumn b \nextcolumn c \end{columns}
\end{slide}
```

```text
\nextcolumn: there are only 2 columns here; widths:{1 1 1} makes three (line 2, column 33):
```

## What it does not do

- A slide does not go on to a second one when it is full.
- There are no fades and no moving pictures: a step is a page.
- Text that stands between slides goes to a page of its own.
- There are no parts, chapters or running heads.

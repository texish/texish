# resume

`resume` sets what somebody has done, on a page or two: the dates in a column at the left, and the work beside them.

```text
\use{resume}
```

## A small resume

```texish
\use{resume}

\name{Ann Lee}
\contact{Portland, Maine}
\contact{ann@lee.example}

A signal engineer with six years on the harbor line.

\section{Work}

\begin{entry} place:{Harbor Office} dates:{2021–2027} [Signal engineer]
Rebuilt the bells of nine stations.
\end{entry}

\begin{entry} place:{Point Railway} dates:{2018–2021} [Apprentice]
\begin{itemize}
\item Kept the lamps.
\item Wrote the night book.
\end{itemize}
\end{entry}

\section{Languages}

\begin{entry} dates:{Fluent}
English, Danish
\end{entry}
```

This gives the name in large type, the two contacts on a line under it with a point between them, a few words about the person, and two headings with a thin line under each.

## The head

```text
\name{name}
\contact{text}
```

`\name` is the head of the page. Each `\contact` is a piece of the line under it. Write a blank line and then, if you like, a few words about the person.

## Sections and entries

```text
\section{heading}
\begin{entry} place:{…} dates:{…} [title]
…
\end{entry}
```

`\section` is that of [`document`](document.md#sections), without a number.

- **title:** in bold at the beginning of the entry.
- **place:** after the title.
- **dates:** in the column at the left. Dates too wide for it are parted after the dash.

Each can be left out. The text may be paragraphs or a list. Write the options before the title.

A heading stays with the entry below it, and an entry of up to 10 lines is not divided between pages. Pages after the first have the name and the number at the head.

A program that takes the text out of the PDF gets it in the order in which it is written: the dates, the title, the place and the text of one entry after another.

To have the dates at the right and the place on a line with them, or any other order, define `\entrylayout`:

```texish
\def entrylayout title place {{\inplace\entryplacestyle\place}: {\inplace\entrytitlestyle\title}}
\addto sectionstyle {\color{navy}}
\set sectionrulecolor {navy}
\name{Ann Lee}
\section{Work}
\begin{entry} place:{Harbor Office} dates:{2021–2027} [Signal engineer]
Rebuilt the bells of nine stations.
\end{entry}
```

## Settings and styles

[Styling](../../styling.md) explains the names. `\geometry` after `\use{resume}` changes the paper and the margins.

| Name | What it is | Default |
|---|---|---|
| `resumedateswidth`, `resumedatessep` | the width of the column of the dates, and the space beside it | 1.2in, 14pt |
| `resumecontactabove` | the space over the contacts | 5pt |
| `resumecontactsep` | the space at each side of the mark between two of them | 0.45em |
| `\resumecontactmark` | that mark | · |
| `resumesummaryabove` | the space over the words about the person | 8pt |
| `sectionabove`, `sectionbelow` | the space around a heading | 15pt plus 3pt minus 5pt; 7pt plus 1pt minus 2pt |
| `sectionrule`, `sectionrulecolor` | the line under a heading; 0pt is none | 0.3pt, gray |
| `sectionrulesep` | how far it is under the letters | 4.5pt |
| `entryabove` | the space over an entry | 8pt plus 2pt minus 3pt |
| `entrylineabove` | between two entries of one line each | 3pt plus 1pt minus 1pt |
| `entrytextabove` | between the title and the text | 0pt |
| `resumekeep` | how many lines an entry may have and still not be divided | 10 |
| `\namestyle` | the name | `headingfont` 22 regular |
| `\contactstyle` | the contacts | `docfont` 9.5 regular |
| `\sectionstyle` | a heading | `headingfont` 11 bold |
| `\entrytitlestyle` | the title of an entry | bold |
| `\entryplacestyle`, `\entrydatesstyle` | the place and the dates | nothing |
| `\entrylayout title place` | the line an entry begins with | title, place |
| `\resumeheadstyle` | the head of the later pages | `docfont` 9 regular |
| `\resumeheadlayout name page` | its arrangement | the name at the left, the page at the right |
| `\resumepagename` | its word | Page |

The text is in `docfont` 10 regular, with lines 13pt apart, ragged right and without hyphens. `\def docfont {ebgaramond}` before `\use{resume}` has all of it in that typeface.

## Messages

The package has no messages of its own. **`overfull \hbox`** names a line that is too wide, as a long web address in a narrow column; put it into a `\contact`.

## What it does not do

- It has no place for a photograph. Put an `\includegraphics` before `\name`.
- It has no page number on the first page.
- It does not sort the entries. They stand in the order in which you write them.

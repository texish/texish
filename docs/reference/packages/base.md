# base

`base` has the small commands that most documents want: type sizes, spaces, centered and ragged text, quotations and verse. It is for a poster, a card or
a page that needs no headings, no lists and no page number.

```text
\usepackage{base}
```

[`document`](document.md) loads it, and so do all packages that build on that, so a document that uses one of them has everything on this page
already.

## Example

```texish
\usepackage{base}

\centerline{\Large The Harbor Bell}
\bigskip
\begin{center}
Four beats when the line is clear. \\
Twelve in fog.
\end{center}

\begin{quote}
Nobody speaks until the last beat has gone.
\end{quote}

\rightline{\small Ann Lee, keeper}
```

This gives a page with a large centered title, two centered lines, a sentence set in from both margins, and a line in smaller type at the right.
There is no number at the foot.

## Commands

| Command | What it does |
|---|---|
| `\tiny` `\scriptsize` `\footnotesize` `\small` `\normalsize` | type of 5, 7, 8, 9 and 10 points, with lines 6, 8, 9.5, 11 and 12 points apart, to the end of the group |
| `\large` `\Large` `\LARGE` `\huge` `\Huge` | type of 12, 14.4, 17.28, 20.74 and 24.88 points, with lines 14, 18, 22, 25 and 30 points apart |
| `\smallskip` `\medskip` `\bigskip` | 3, 6 and 12 points of space down the page |
| `\centerline{…}` `\leftline{…}` `\rightline{…}` | one line of its own, as wide as the lines around it, in a quotation or a list too |
| `\centerpar{…}` `\leftpar{…}` | one line where the text fits, and a paragraph of centered or ragged lines where it does not |
| `\centering` `\raggedright` `\raggedleft` | the rest of the group is centered or ragged, with no space added and no indents |
| `\raggedlines` | for a macro with margins of its own that stretch: lines are filled as those of ragged text are, and a word is parted only where a line needs it |
| `\sloppy` `\fussy` | the lines of the rest of the group may be as loose as they need to be, or are lent nothing |
| `\rlap{…}` `\llap{…}` | content to the right or to the left of this point, taking no room |
| `\TeX` `\LaTeX` `\TeXish` | the logos |

What `\centering` and the others change is a paragraph, so the paragraph has to end inside the group: `{\raggedright Words.\par}`.

| Environment | What it sets |
|---|---|
| `center` `flushleft` `flushright` | paragraphs that are centered, or flush at one side, with space above and below |
| `quote` `quotation` | text set in from both margins. The paragraphs of `quote` have no indent and a little space between them, those of `quotation` an indent and no space |
| `\blockquote{…}` | a quotation that goes on in the line, in the marks of [`\enquote`](../fonts.md#quotations), while it is one paragraph of no more than `blockquotelines` lines. A longer one is a `quote`, without marks |
| `verse` | a poem: `\\` ends a line and a blank line a stanza |
| `subequations` | equations that share a number and have a letter each, 1a and 1b |

```texish
\begin{verse}
Tyger Tyger, burning bright, \\
In the forests of the night;

What immortal hand or eye, \\
\quad Could frame thy fearful symmetry?
\end{verse}
```

The page of `document` has more examples of [quotations and verse](document.md#quotations-and-verse), of [alignment](document.md#alignment) and of
[numbered equations](document.md#numbered-equations).

## Settings and styles

The text is set in Latin Modern Roman at 10 points, 12 points from line to line. `\setmainfont{Noto Serif}` chooses another typeface, before the `\usepackage` or after it, and
`\fontsize{11}{13}` after it another size.

| Name | What it is | Default |
|---|---|---|
| `\centerabove`, `\centerbelow` | the space around `center` | 8pt plus 2pt minus 4pt |
| `flushleftabove`, `flushrightabove` and their `…below` | the space around the other two | those of `center` |
| `\quoteabove`, `\quotebelow` | the space around a quotation | 8pt plus 2pt minus 4pt |
| `\quoteindent` | how far it is set in at each side | 2.5em |
| `\quoteparsep`, `quoteparindent` | the space between its paragraphs, and their indent | 4pt plus 2pt minus 1pt; 0 |
| `quotationparsep`, `\quotationparindent` | the same in `quotation` | 0pt plus 1pt; 1.5em |
| `\quotestyle` | how it is set | nothing: as the text around it |
| `\quoteopen`, `\quoteclose` | what is set over it and under it | nothing |
| `\verserunoverindent` | how much further in a long line goes on | 1.5em |
| `blockquotelines` | the lines of the longest quotation that `\blockquote` runs in | 3 |
| `\versestanzasep` | between two stanzas | that of `\quoteparsep` |
| `codeabove`, `codebelow`, `verbatimabove`, `verbatimbelow` | the space around a [listing](../code.md) | 8pt plus 2pt minus 4pt |
| `emergencystretch` | what is lent to the lines of a paragraph that cannot be broken well | 3em |
| `\codenumberstyle`, `\verbatimnumberstyle` | the numbers of the lines of a [listing](../code.md) | 0.8 of the size, gray |
| `\rubystyle` | [readings over characters](../../ruby.md) | half the size |

`quotation…` and `verse…` have the other names of `quote…`, and follow it until they are set.

A quotation in another one, or in a list, has other margins and spaces, by [its level](document.md#lists-quotations-verse-and-alignment). The settings of the levels are in this package:
`leftmargini` to `leftmarginiv`, `sublistabove`, `sublistbelow`, `subparsep`, `subsublistabove`, `subsublistbelow` and `subsubparsep`.

| For an environment of your own | What it does |
|---|---|
| `\beginlevel` | after `\beginblock`: what follows, to the end of the group, is one level further in |
| `\levelmargin` | the margin of this level |
| `\bylevel{first}{second}{others}` | the one of the three that is for this level |
| `listdepth`, `quotemargin` | how many levels there are around the text, and how far they have moved its left margin |

## Messages

**`Unknown command: \small`**. The document has neither `\usepackage{base}` nor a package that loads it.

## What it does not do

- It has no headings, lists, figures, captions, contents, footers or page numbers. They are in [`document`](document.md).
- The sizes are fixed: in a text of 11 points `\normalsize` is still 10. `\fontsize{0.9em}` is a size that follows the text.
- The words of a line, `\textbf`, `\textit` and the like, need no package. They are on [the page of fonts](../fonts.md#shapes).

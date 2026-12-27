# box

`box` sets text in a frame, on a tint, or beside a bar. A box may have a title and go on over several pages, and there may be kinds of box with a number each.

```text
\use{box}
```

## A small example

```texish
\use{document}
\use{box}

\begin{framed}[For the night shift]
A framed box. Paragraphs, lists, formulas and listings may stand in it.
\end{framed}

\begin{framed} settings:{\set boxframe {left}\set boxrule {3pt}\set boxrulecolor {navy}\set boxfill {aliceblue}} [Note]
This one has a blue bar at the left and a pale tint.
\end{framed}
```

This gives two boxes as wide as the text, each with its title in bold on a line of its own.

## A box

```text
\begin{framed} settings:{…} [title]
…
\end{framed}
```

- **title:** stands at the top of the box. It can be left out.
- **settings:** code that holds for this box alone, such as `\set boxfill {beige}`.

Write `settings:` before the title.

For all boxes of the document, set the same things after `\use{box}`:

```texish
\set boxradius {4pt}
\set boxfill {beige}
\set boxtitlefill {maroon}
\addto boxtitlestyle {\color{white}}
\begin{framed}[Rounded]
With a title on a bar of its own.
\end{framed}
```

## Kinds of box

```text
\newboxkind list:… within:… {name}{Heading}{settings}
\newboxkind* list:… {name}{Heading}{settings}
```

Makes an environment `name` whose boxes are numbered and have the title "Heading 1: title". With a star they have no number.

- **within:** the counter within which the boxes are numbered, as `chapter` or `section`: 3.1, 3.2. Without it they are numbered through the document.
- **list:** the name of a list in which the boxes are kept.
- The **settings** hold for all boxes of the kind.

A `\label` in the box names it, and `\autoref` prints its heading and number.

```texish
\use{document}
\newboxkind within:section list:rules {rule}{Rule}{\set boxfill {beige}\set boxradius {4pt}}
\newboxkind* {tip}{Tip}{\set boxframe {left}\set boxrule {2pt}}

\section{Rope}
\begin{rule}[Two on a rope]\label{rope}
Nobody goes out alone.
\end{rule}

\begin{tip}
Dry the rope before you put it away.
\end{tip}

Keep to \autoref{rope}.

\section*{The rules}
\contentslist{rules}{figurelistformat}
```

`\contentslist{list}{figurelistformat}` prints the list, set as the list of figures is.

A kind may have a style of its own, named after it: `\def rulestyle {\itshape}`.

## Long boxes

A box that does not fit on the page is divided. The frame is open where it is cut, and the title is on the first piece only. `\set boxkeep {on}` moves a box that would fit on a page
to the next page and does not divide it. `\set boxminlines {2}` leaves no single line at either side of a cut.

## Settings and styles

[Styling](../../styling.md) explains the names.

| Name | What it is | Default |
|---|---|---|
| `boxfill` | the tint: a color, or `none` | `none` |
| `boxframe` | `all`, a rule on every side; `left`, a bar at the side; or `none` | `all` |
| `boxrule` | the thickness of the rule or the bar | 0.6pt |
| `boxrulecolor` | its color; `auto` is that of the text | `auto` |
| `boxpad` | the room between the frame and the text | 6pt |
| `boxradius` | the radius of the corners | 0pt |
| `boxtitlefill` | a color for the title's bar, or `none` | `none` |
| `boxabove`, `boxbelow` | the space around the box | 8pt |
| `boxminpiece` | the least height of a piece, where a box is divided | 36pt |
| `boxminlines` | the fewest lines at either side of a cut | 1 |
| `boxkeep` | `on`: do not divide what fits on a page | `off` |
| `\boxstyle` | the text | no indents, 4pt between paragraphs |
| `\boxtitlestyle` | the title, over that | bold |
| `\boxtitlelayout name num title` | its arrangement; name and number are empty in `framed` | Rule 1: title |
| `\boxopen`, `\boxclose` | what is set over the text and under it | nothing |

`\addto boxstyle {\fontsize{0.9em}}` makes the text in boxes smaller. A box in a box is not styled again.

## Messages

**`boxframe is all, left or none, not 'top'`**. There are no others.

```texish error
\begin{framed} settings:{\set boxframe {top}}
Text.
\end{framed}
```

```text
boxframe is all, left or none, not 'top' (line 1, column 1):
```

**`\newboxkind: within: there is no counter 'chapter'`**. The document has no chapters; load `book`, or number within `section`.

```texish error
\newboxkind within:chapter {rule}{Rule}{}
```

```text
\newboxkind: within: there is no counter 'chapter' (line 1, column 1):
```

**`a box has no room for its text`**. The margins around it, as those of deep lists, leave less than the frame needs.

## What it does not do

- A box makes no room for footnotes. One in a box is printed at the foot of the page, and may run over it where the box is long.
- A box is as wide as the text it stands in. For a narrower one put it into a [`minipage`](document.md#a-minipage).
- A box does not float. Put it into a `figure` for that.

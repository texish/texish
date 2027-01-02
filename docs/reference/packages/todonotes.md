# todonotes

`todonotes` is for a draft: notes in the margin that say what is still to be done, with a line to the place in the text, boxes in the place
of pictures that are to come, and a list of all of them. One switch makes everything vanish for the final copy.

```text
\usepackage{document}
\usepackage{todonotes}
```

It goes with `document`, `book` and all that build on them. The names are those of LaTeX's package.

## Example

```texish
\usepackage{document}
\usepackage{todonotes}

The bell rings four beats\todo{Or eight? Ask the keeper.} at every turn of the tide.

\todo[inline]{Say who rings it at night.}

\begin{figure}[h]
\centering
\missingfigure[figwidth=200pt, figheight=80pt]{The bell in its tower}
\caption{The bell, from the sea}
\end{figure}

\listoftodos
```

## Notes

```text
\todo[options]{text}
```

Sets a note in the margin, level with the line it is written in. The text takes no notice of it: its lines and its pages are as they would be without the note.

- **It may be written wherever text is**: in a heading, a caption, a footnote, a cell of a table, a list, a formula. In the contents and
  in the running heads the heading is without it.
- **Notes are never one over another.** One that is in the way of the next moves it down, and at the foot of the page they move up. Where that is no room, they
  go above and below the text. What the paper has no room for even so is left out, with a warning, and is in the list all the same.
- **The line goes between the lines of the text**, from a small mark under the place to the margin.
- The note is in the right margin, and in a document printed on both sides in the outer one. In [columns](../pages.md#columns) it is in the nearer one.
- It may have several paragraphs.

| Option | What it does | Default |
|---|---|---|
| `inline` | the note stands across the text, in a frame as wide as the lines. In a box of one line, and in a formula, it is in the line, in brackets | off |
| `color` | its [color](../color.md): the frame and the line have it, and the ground a tint of it | `orange` |
| `author` | whose note it is, which stands before its words | |
| `caption` | what the list has in place of its words | |
| `noline` | no line to the place | off |
| `nolist` | it is not in the list | off |

Someone who writes many notes has a command of their own, with their name and their color:

```texish
\newcommand{\ann}[words]{\todo[author=Ann, color=teal]{\words}}
\newcommand{\bob}[words]{\todo[author=Bob, color=firebrick]{\words}}
In fog it rings twelve.\ann{Is that so at night?} Nobody speaks.\bob{Why not?}
```

**Where the margin is too narrow**, with less room than `todominwidth` for a note, the notes are in the text, in brackets and in their color, and a
[warning](#messages) says so.

## Missing pictures

```text
\missingfigure[figwidth=length, figheight=length]{text}
```

A box in the place of a picture, with the text in it. It is as wide as the lines and 110pt high if the options do not say otherwise, and stands wherever
`\includegraphics` may. It is in the list; `nolist` leaves it out.

## The list

`\listoftodos` is a heading, "Todo list", and under it all the notes and missing pictures in the order of the text, each with a square in its color and its page, which is a
link. `\listoftodos[Open questions]` has another heading. Without notes there is only the heading.

## The final copy

```texish
\usepackage{todonotes}
\setuptodonotes{disable}
\listoftodos
The bell rings four beats\todo{Or eight?} at every turn of the tide.
```

With `disable` there are no notes, no missing pictures and no list, and no space where they were: every line and every page is as if they had not been written.
So the sources keep their notes, and the switch is one word.

It can be said from outside the text too:

- **In the manifest of a [project](../projects.md)**, as a field of the section `document`:

  ```hocon
  document {
    main = "main.texish"
    todonotes = false
  }
  ```

- **In a file of its own**, `final.texish`, which is set when the final copy is wanted, while `main.texish` stays the draft:

  ```text
  \usepackage{todonotes}
  \setuptodonotes{disable}
  \input{main}
  ```

What the document says after that holds over both: `\setuptodonotes{disable=false}` has the notes back.

`\setuptodonotes{color=teal}` is the color of the notes that say none.

## Settings

| Name | What it is | Default |
|---|---|---|
| `todocolor` | the color of a note that says none | `orange` |
| `todowidth` | how wide a note in the margin is at most | 100pt |
| `todominwidth` | the least room for one; with less it is in the text | 50pt |
| `todoedge` | between a note and the edge of the paper | 6pt |
| `todosep` | between the text and a note | `\marginparsep`, 11pt |
| `todoabove` | the least space between two notes | 4pt |
| `todopad`, `todorule` | the room in the frame, and how thick the frame and the line are | 3pt, 0.5pt |
| `todoinlineskip` | above and below a note across the text | 6pt plus 2pt minus 2pt |
| `todolistabove`, `todolistindent` | above a line of the list, and how far its words are set in | 2pt, 1.5em |

| Macro | What it is |
|---|---|
| `\todostyle` | the words of a note: `\footnotesize` |
| `\todoauthorstyle`, `\todoauthorlayout{name}` | the name of whose note it is: bold, with a colon |
| `\todoliststyle`, `\todolistpagestyle`, `\todolistlayout{color}{words}{page}` | a line of the list, its page, and how both are arranged |
| `\listoftodosname`, `\missingfigurename` | "Todo list" and "Missing figure" |

```texish
\set todowidth {80pt}
\renewcommand{\todostyle}{\scriptsize\sffamily}
\renewcommand{\listoftodosname}{Still to do}
\listoftodos
The bell rings four beats.\todo{Or eight?}
```

## Messages

**`\todo: the margin has room for a note of 19pt`**. The notes are in the text, since there is no room beside it. It is said once.

```texish error
\geometry{a5paper, margin=0.5in}
The bell rings.\todo{When?}
```

```text
\todo: the margin has room for a note of 19pt, and todominwidth is 50pt, so the notes are in the text; a wider margin of the page sets them beside it
```

**`\usepackage: a package takes no options in brackets`**. The switch of LaTeX, `\usepackage[disable]{todonotes}`, is written in two commands.

```texish error
\usepackage[disable]{todonotes}
```

```text
write \usepackage{todonotes} and then \setuptodonotes{disable}
```

**`3 of the notes in the margin of page 4 have no room on it and are left out`**. Make some of them `inline`, or shorter.

## What it does not do

A note goes over no page: one across the text that is higher than the rest of the page begins on the next. There are no `prepend`, `fancyline`, `tickmarkheight` and
`size`, and no single colors for the frame, the ground and the words: `\todostyle` and the settings are for the look of all notes. The lines of the list
are not in the table of contents; `\addcontentsline{toc}{section}{Todo list}` adds its heading.
A note in a drawing of `\picture` has its line from the corner of the drawing.

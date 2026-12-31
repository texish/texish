# blocks

`blocks` gives the space around something that stands between paragraphs, as a list or a remark does. It is for writers of packages and of environments.

```text
\usepackage{blocks}
```

[`base`](base.md) loads it, and with it [`document`](document.md) and all that build on that. A package that is used without them loads it by itself.

## Example

```texish
\usepackage{blocks}
\newcommand{\remark}[text]{\beginblock\blockspace{6pt}\noindent\text\par\blockspace{6pt}\endparenv}

The bell rings four beats.
\remark{In fog it rings twelve.}
\remark{At night it is muffled.}
Then the gate opens.
```

Each remark is a paragraph of its own, with 6 points above it and below it. Between the two there are 6 points and not 12, and the last line goes on
without an indent, since it belongs to the paragraph that the remarks stand in.

## Commands

```text
\beginblock
\blockspace{space}
```

- **`\beginblock`** ends the paragraph that the block stands in. It comes first.
- **`\blockspace`** sets the space, once above the content and once below it. The space may stretch: `\blockspace{8pt plus 2pt minus 4pt}`.

Before the space below there has to be a `\par`, which ends the last paragraph of the block. After it `\endparenv`, a command of the engine, has the
text that follows straight on begin without an indent; after a blank line it begins with one.

How the spaces work:

- Where two blocks meet, or a block and a displayed formula, the larger of their spaces is kept and the other falls away.
- There is no space above a block that comes first on a page, in a figure or in a cell, and none below one that comes last in a box.
- A block after a blank line has a little more space, above and below, than one that stands in a paragraph.

An environment is made in the same way, with one half in each part:

```texish
\usepackage{base}
\set remarkabove {8pt plus 2pt}
\set remarkbelow {8pt plus 2pt}
\newenvironment{remark}{
  \beginblock\blockspace\remarkabove
  \set leftskip = {leftskip + 20pt}
  \noindent\ignorespaces
}{\par\blockspace\remarkbelow\endparenv}

\begin{remark}
In fog it rings twelve.
\end{remark}
Then the gate opens.
```

A block that has paragraphs of its own, as a list or a quotation, opens with `\blockopen{space above}{space between}` in place of the first `\blockspace`. Its paragraphs stand so far
apart, to the end of the group, and the first has only the space above the block:

```texish
\usepackage{base}
\newenvironment{advice}{
  \beginblock\blockopen{8pt plus 2pt}{4pt}
  \set parindent {0pt}
  \set leftskip = {leftskip + 20pt}
  \ignorespaces
}{\par\blockspace{8pt plus 2pt}\endparenv}

\begin{advice}
Ring four beats.

Wait for the answer.
\end{advice}
Then open the gate.
```

## The setting

| Name | What it is | Default |
|---|---|---|
| `newparagraphskip` | what a block after a blank line has more, above and below. `0pt` makes all of them alike | 2pt plus 1pt minus 1pt |

## What it does not do

It sets no margins, no font and no frame. A frame is in [`box`](https://github.com/texish/box/blob/v1.1.0/README.md). An environment with a number also needs [`currentlabel`](currentlabel.md).

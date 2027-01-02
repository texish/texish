# currentlabel

`currentlabel` is what a `\label` names. It is for writers of packages and environments whose things have a number that a document refers to, as a theorem
or a task.

```text
\usepackage{currentlabel}
```

[`document`](document.md), [`box`](https://github.com/texish/box/blob/v1.1.0/README.md) and [`math`](https://github.com/texish/math/blob/v1.1.1/README.md) load it, so a document that uses one of them has it. What a document needs for
theorems is ready in `math`, and for boxes with a number in `box`.

## Example

```texish
\usepackage{base}
\usepackage{currentlabel}

\newcounter{task}
\newenvironment{task}{
  \beginblock\blockspace{6pt}
  \keeplabel
  \stepcounter{task}
  \keep\set currentlabel {\counternumber{task}}
  \keep\set currentlabeltype {Task}
  \keep\set labelawaits {}
  \noindent\textbf{Task \currentlabel.}\ 
}{\par\blockspace{6pt}\restorelabel\endparenv}

\begin{task}\label{sweep}
Sweep the deck.
\end{task}
Begin with \autoref{sweep}.
```

This prints "Task 1. Sweep the deck." and "Begin with Task 1."

## The variables

| Name | What it is |
|---|---|
| `currentlabel` | the number that a `\label` written here takes, for `\ref` |
| `currentlabeltype` | the word that `\autoref` puts before it |
| `currentlabelname` | the title that `\nameref` prints |
| `currentlabelpart` | the letter that `\subref` prints, of a part of a figure; else empty |
| `labelawaits` | empty where there is a number. Else the word for what the number comes from, `caption` in a figure: a `\label` before that is warned of |

An environment sets them at its beginning, with `\keep`, so that they hold beyond the macro that sets them.

## The commands

| Command | What it does |
|---|---|
| `\keeplabel` | remembers what a `\label` would name here. It stands at the beginning of an environment, before the variables are set |
| `\restorelabel` | puts that back, at the end: a `\label` after the environment names what it would have named before it, as the section |
| `\counternumber{name}` | the number of a counter as it is printed. Where [`\counterwithin`](../references.md#counters) has it within another, the number of that comes first: 2.1 |
| `\headingnumber{name}` | the number of a counter that others are within. A package that has headings defines it so that it is empty where they are not numbered |

```texish
\usepackage{document}
\newcounter{task}
\counterwithin{task}{section}
\section{The deck}
\stepcounter{task}
The first task is \counternumber{task}.
```

This prints "The first task is 1.1."

## What it does not do

It makes no counter and prints nothing by itself. The space around an environment is that of [`blocks`](blocks.md).

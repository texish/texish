# exercises

`exercises` sets exercises, and prints their solutions together in another place, as at the back of a book.

```text
\use{exercises}
```

## A small example

```texish
\use{document}
\use{exercises}

\begin{exercise}\label{reverse}
Write a function that reverses a list.
\end{exercise}
\begin{solution}
Fold from the left, and put each element before the rest.
\end{solution}

\section*{Solutions}
\printsolutions
```

This gives "Exercise 1." in bold with its text, and under the heading "Solutions" the solution, which begins with the name and number of its exercise and the page the exercise is on.

## The commands

```text
\begin{exercise}[note]
…
\end{exercise}
```

An exercise with a number: 1, 2, 3, and in a [`book`](book.md) 1.1, 1.2 within each chapter. The **note** is printed in parentheses. `\label` names it, and `\autoref` prints "Exercise 1".

`\counterwithin{exercise}{section}` numbers exercises within each section. For other kinds use `\newtheorem` of [`math`](math.md), which this package loads: `\newtheorem style:definition {problem}{Problem}`.

```text
\begin{solution}
…
\end{solution}
```

Written after its exercise, or in it at the end. Nothing is printed there. The text is kept as it is written, so it may hold anything a chapter may, listings too.

```text
\printsolutions
```

Prints all solutions that stand before it, in order. In a book they are under a heading for each chapter. An exercise without a solution is left out.

```texish
\use{book}
\set solutionmarkers {on}
\mainmatter
\chapter{Lists}
\begin{exercise}
Reverse a list.
\begin{solution}
Fold from the left:
\begin{code}[python]
def rev(xs): return xs[::-1]
\end{code}
\end{solution}
\end{exercise}
\backmatter
\chapter{Solutions}
\printsolutions
```

With `\set solutionmarkers {on}` each exercise says on which page its solution is. For that to go on in the last line of the exercise, write the solution inside it.

## Settings and styles

[Styling](../../styling.md) explains the names. An exercise itself is styled as a theorem, by `\exercisestyle` and the [settings of `math`](math.md#settings-and-styles).

| Name | What it is | Default |
|---|---|---|
| `solutionmarkers` | `on` or `off`: a note at the exercise with the page of its solution | `off` |
| `\solutionmarkerstyle` | that note | italic |
| `\solutionmarkerlayout label` | its arrangement | (Solution on page 9.) |
| `solutiongroupabove`, `solutiongroupbelow` | the space around the heading of a chapter's solutions | 14pt plus 4pt; 4pt |
| `\solutiongroupstyle` | that heading | `headingfont`, bold |
| `\solutiongrouplayout name num title` | its arrangement | Chapter 1 · Lists |
| `solutionabove` | the space above each solution | 6pt plus 2pt |
| `\solutionstyle` | a solution | nothing |
| `\solutionnumberstyle` | the name and number it begins with | bold |
| `\solutionlabelsep` | the space after these and the page | 1em |
| `\solutionlayout name num label` | their arrangement; `\pageref{\label}` is the page | Exercise 1.1 (page 5) |
| `\exercisename`, `\solutionpagename`, `\solutionmarkername` | the words | Exercise, page, Solution on page |

## Messages

**`there is no exercise before it that it could be the solution of`**. A `solution` stands before the first exercise.

```texish error
\begin{solution}
Forty-two.
\end{solution}
```

```text
\begin{solution}: there is no exercise before it that it could be the solution of (line 1, column 1):
```

**`\printsolutions: there is no solution before it to print`**. It stands ahead of the exercises, or no exercise has a solution.

```texish error
\printsolutions
```

```text
Warning: \printsolutions: there is no solution before it to print (line 1, column 1):
```

## What it does not do

- It does not print a solution under its exercise. Write it as text there.
- `\printsolutions` makes no heading for the whole. Write a `\chapter` or a `\section*` before it.
- It cannot leave out the solutions of some exercises: leave out the `solution`.

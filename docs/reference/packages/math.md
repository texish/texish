# math

`math` sets theorems, proofs and truth tables. Formulas need no package. It goes with any document; `center` in the examples is of [`document`](document.md#alignment).

```text
\use{math}
```

## A small example

```texish
\use{document}
\use{math}

\begin{theorem}[Euclid]\label{euclid}
There are infinitely many primes.
\end{theorem}

\begin{proof}
Multiply those you have, and add 1. None of them divides the sum.
\end{proof}

By \autoref{euclid} there is a prime above a million.

\begin{center}
\truthtable{p -> q, not q -> not p}
\end{center}
```

This gives "Theorem 1 (Euclid)." in bold with its text in italics, a proof that ends with a hollow square at the right margin, the words "Theorem 1" in the last line, and a table with
the four cases of p and q.

## Theorems

```text
\begin{theorem}[note]
…
\end{theorem}
```

`theorem`, `lemma`, `corollary`, `definition` and `remark` are ready. They are numbered together, 1, 2, 3, and in a [`book`](book.md) within each chapter. The **note** is a name, or whose
theorem it is, and is printed in parentheses.

`\label` in a theorem names it: `\ref` prints the number, `\autoref` the word and the number, `\nameref` the note.

`\counterwithin{theorem}{section}` numbers them within each section.

## Kinds of your own

```text
\newtheorem shares:… within:… style:plain {name}{Heading}
\newtheorem* style:plain {name}{Heading}
```

Makes an environment `name` whose head begins with the heading. With a star it has no number.

- **shares:** a kind of theorem whose numbers it has too.
- **within:** the counter it begins again with, and whose number stands before its own.
- **style:** `plain`, a bold head and an italic text; `definition`, a bold head and an upright text; or `remark`, an italic head and an upright text. The default is `plain`.

```texish
\newtheorem shares:theorem {proposition}{Proposition}
\newtheorem style:definition {example}{Example}
\newtheorem* {claim}{Claim}

\begin{proposition}
The sum of two even numbers is even.
\end{proposition}
\begin{example}
$2 + 4 = 6$.
\end{example}
\begin{claim}
So is their product.
\end{claim}
```

## Proofs

```text
\begin{proof}[heading]
…
\end{proof}
```

Begins with "Proof", or with the **heading** in its place, and ends with a hollow square at the right, on the last line, also where that is a line of a list or a formula. Under the number of a formula that has one, it is on the line below.

The square finds these places by itself. `\qedhere` puts it where it is written, as on a line in the middle of a proof; on a row of an `align` it takes the place of the number. `\qed` ends with one a text that is no `proof`.

```texish
\begin{proof}[Proof of the lemma]
Both are twice something, so
$$2a + 2b = 2(a + b).$$
\end{proof}
```

## Truth tables

```text
\truthtable digits:off {formula, formula, …}
```

A table of all cases, with a column for each name and one for each formula. `name = ` before a formula gives its column a heading.

- **digits:** `on` has 1 and 0 in place of T and F, and begins with the rows of 0. The default is `off`.

| Operator | In words | In signs | Printed |
|---|---|---|---|
| not | `not` | `~`, `!`, `¬`, `\lnot`, `\neg` | ¬ |
| and | `and` | `&`, `&&`, `∧`, `\land`, `\wedge` | ∧ |
| or | `or` | `\|`, `\|\|`, `∨`, `\lor`, `\vee` | ∨ |
| exclusive or | `xor` | `⊕`, `\oplus` | ⊕ |
| implies | | `->`, `→`, `\to`, `\rightarrow` | → |
| | `implies` | `=>`, `⇒`, `\Rightarrow` | ⇒ |
| | | `⟹`, `\implies` | ⟹ |
| | | `⊃`, `\supset` | ⊃ |
| if and only if | | `<->`, `↔`, `\leftrightarrow` | ↔ |
| | `iff` | `<=>`, `⇔`, `\Leftrightarrow` | ⇔ |
| | | `⟺`, `\iff` | ⟺ |
| | | `≡`, `\equiv` | ≡ |

Each operator binds closer than those below it, and `p -> q -> r` is `p -> (q -> r)`. `true`, `⊤` and `\top`, and `false`, `⊥` and `\bot`, are constants.

`implies` and `iff` are printed as they were typed, and one table may have several of their signs. How closely a sign binds depends on its meaning alone. A `=` that is part of no sign is the one after the name of a column: `Same = p <=> q`.

```texish
\use{document}
\begin{center}
\truthtable digits:on {Horn = (Cold and not Silenced) or Test}
\end{center}
```

The table stands in a line, as a `tabular` does, so `center`, `\centering` and `table` work with it.

## Settings and styles

[Styling](../../styling.md) explains the names.

| Name | What it is | Default |
|---|---|---|
| `theoremabove`, `theorembelow` | the space around a theorem | 8pt plus 2pt minus 4pt |
| `\theoremstyle` | its text | italic |
| `\theoremheadstyle` | its head, over that | upright and bold |
| `\theoremopen name num note` | the arrangement of the head, and what parts it from the text | Theorem 1 (note). |
| `\theoremclose` | what ends the last line | nothing |
| `proofabove`, `proofbelow` | the space around a proof | those of a theorem |
| `\proofstyle`, `\proofheadstyle` | its text and its head | upright; italic |
| `\proofopen note` | the arrangement of the head | |
| `\proofclose` | what ends it | `\qedsymbol` |
| `\qedsymbol` | the square | hollow |
| `\theoremname`, `\lemmaname`, `\corollaryname`, `\definitionname`, `\remarkname`, `\proofname` | the words | Theorem, Lemma, Corollary, Definition, Remark, Proof |
| `\truthtabletrue`, `\truthtablefalse` | the entries of a truth table | T, F |
| `\truthtablestyle` | the look of the table | nothing |
| `truthtablesep` | the space between the names and the formulas, over that of other columns | 1em |

A kind has a style of its own, named after it, which may change all of these:

```texish
\def lemmastyle {\set theoremabove {12pt}\def theoremheadstyle {\upshape\scshape}}
\begin{lemma}
Twice a number is even.
\end{lemma}
```

A mark at the end of each theorem: `\def theoremclose {\hfill$\diamond$}`.

## Messages

**`there is no style '…' of theorems`**. `style:` is `plain`, `definition` or `remark`.

```texish error
\newtheorem style:italic {example}{Example}
```

```text
\newtheorem: there is no style 'italic' of theorems; there are plain, definition, remark (line 1, column 1):
```

**`[section] is written as an option, before the braces`**. The counter was put in brackets.

```texish error
\newtheorem{example}{Example}[section]
```

```text
\newtheorem: [section] is written as an option, before the braces: \newtheorem within:section {…}{…} (line 1, column 1):
```

**`\truthtable: 7 names have 128 rows, and a table has 6 names at most`**. Divide the formula.

## What it does not do

- It changes nothing in formulas, whose commands are always there.
- It has no `\newtheoremstyle`. A new look is a style named after the kind.
- A truth table has no more than 6 names.
- It does not list the theorems of a document.

# Algorithms

The design of the package `algorithm`, which sets algorithms in pseudocode. It is built, in the repository `texish/algorithm`, whose README.md is its page. Where building it showed a better way than was first
planned, this page has that, and "What building changed" lists those places. The trial that it speaks of was a rough one with texish 0.0.9, before the package.

It is for what LaTeX users do with `algpseudocode` and the float `algorithm`, or with `algorithm2e`. Only what those packages document is taken from them, and none of their code or text.

## The syntax in short

```text
\usepackage{document}
\usepackage{algorithm}

\begin{algorithm}
\caption{Euclid's algorithm}\label{euclid}
\begin{algorithmic}[1]
\Require integers $a \ge b \ge 0$
\Ensure the greatest common divisor of $a$ and $b$
\While{$b \ne 0$}\label{loop}
  \State $r \gets a \bmod b$ \Comment{$r < b$, so it ends}
  \State $a \gets b$
  \State $b \gets r$
\EndWhile
\State \Return $a$
\end{algorithmic}
\end{algorithm}

\autoref{loop} of \autoref{euclid} is the whole idea.
```

This gives a thick rule, "**Algorithm 1** Euclid's algorithm", a thin rule, the lines, and a thick rule at the foot:

```text
   Require: integers a ≥ b ≥ 0
   Ensure: the greatest common divisor of a and b
1: while b ≠ 0 do
2:     r ← a mod b                       ▷ r < b, so it ends
3:     a ← b
4:     b ← r
5: end while
6: return a
```

and then "Line 1 of Algorithm 1 is the whole idea."

## The name

**`algorithm`**, one package for the lines and for the float. LaTeX has them in two, and who comes from there changes two `\usepackage` lines into one. The name is that of the
environment and of LaTeX's package. Several packages of texish are named in the singular too, `box`, `diagram`, `calendar`. The repository is `texish/algorithm`.

## Which way of writing

**That of `algpseudocode`: `\If{…}` … `\EndIf`**, and no other.

| | `\If{…}` … `\EndIf` | `\If{…}{…}` |
|---|---|---|
| An algorithm that is pasted | those written for `algpseudocode` work as they are | those written for `algorithm2e` do |
| An end that is missing | the block that was left open is named, see below | the outermost brace is named |
| An end too many | `\EndIf: there is no \If that it could end` | a `}` without a partner |
| A long block | its end says what it ends | `}}}` |
| Beside texish | as `\if` … `\fi` and `\begin` … `\end`, which hold what goes on over many lines | as `\textbf{…}`, which holds a piece of text |
| How it is read | line by line, so `\verb` and footnotes work | as an argument, read before it is set |

The second row decides. In this input the inner brace is missing:

```text
\IF{a}{
  \IF{b}{
    x
  \IF{c}{
    y
  }
}
```

texish can only say `the brace opened here is never closed: the input ends before its '}' (line 1, column 7)`. That is the outer one, since each `}` closes the nearest `{`. With names the `\EndWhile`
that meets an open `\If` is the place of the mistake, and is said there at once.

The braces have one advantage: a block cannot be closed by a wrong name. And they are shorter by a line. For shorter pages there is the setting `algorithmends`.

**A line begins with a command**, and braces hold a part of one line: `{\small \State a}` is an error, for the box of the line would end in the wrong group. The end of a line in the source is a space, as everywhere in texish, so a statement may be written over several. Blank lines between statements change nothing.

## The commands

All of them stand in `\begin{algorithmic}` … `\end{algorithmic}`.

| Written | Gives |
|---|---|
| `\State text` | a statement |
| `\Statex text` | a line without a number, which is not counted |
| `\If{c}` `\ElsIf{c}` `\Else` `\EndIf` | **if** c **then**, **else if** c **then**, **else**, **end if** |
| `\For{c}` `\EndFor` | **for** c **do**, **end for** |
| `\ForAll{c}` `\EndFor` | **for all** c **do**, **end for** |
| `\While{c}` `\EndWhile` | **while** c **do**, **end while** |
| `\Repeat` `\Until{c}` | **repeat**, **until** c |
| `\Loop` `\EndLoop` | **loop**, **end loop** |
| `\Function{Name}{args}` `\EndFunction` | **function** NAME(args), the name in small capitals |
| `\Procedure{Name}{args}` `\EndProcedure` | the same with **procedure** |
| `\Call{Name}{args}` | NAME(args), in a statement or in a formula. The parentheses are there with no `args` too, since a call without them reads as a name |
| `\Return` | the word **return**, in a statement: `\State \Return $a$` |
| `\Require` `\Ensure` | a line without a number that begins with **Require:** or **Ensure:** |
| `\Input` `\Output` | the same with **Input:** and **Output:** |
| `\Comment{text}` | a comment at the right edge |
| `\algorithmkeyword{to}` | a word in the look of the keywords: `\For{$i \gets 1$ \algorithmkeyword{to} $n$}` |

All but the last three rows are those of `algpseudocode`, with their meaning. Two are added:

- **`\Input` and `\Output`**, since many redefine `\Require` to say just this.
- **`\algorithmkeyword`**, so that "to", "and" or "nil" follow the style of the keywords. `\textbf` works too, and does not follow it.

What follows `\If{…}`, `\Else` or `\EndIf` on its line belongs to the line: `\Else \Comment{not found}`.

`\Return` begins no line, as in LaTeX. Written after `\EndIf` without a `\State` it would stand in the line "end if", so that is warned of.

### Numbers and labels

`\begin{algorithmic}[1]` numbers every line and `[5]` every fifth; without brackets there are none. The option has the name `step`, as in `code`. `first=12` begins with another number, for an algorithm in two parts.

```text
\begin{algorithmic}[step=1, first=12]
```

A `\label` on a line names it: `\ref` gives "4", `\autoref` "Line 4", with the word `\codelinename` of `document`, which listings have too. Lines are counted also where no number is printed, and a label on a line
whose number is not seen gives the number all the same. A `\label` in a line of `\Statex`, `\Require` and the like is warned of.

### Blocks of your own

```text
\newalgorithmblock{ParFor}{EndParFor}[c, cores=4]
  {\algorithmkeyword{for} \c{} \algorithmkeyword{on} \cores{} \algorithmkeyword{cores}}
  {\algorithmkeyword{end for}}

\ParFor[cores=8]{$v \in V$}
  \State …
\EndParFor
```

gives "**for** v ∈ V **on** 8 **cores**", the lines set in, "**end for**". The form is that of `\newenvironment`: the parameters in brackets, then the code for the first line and for the last. Both names
are given, so nobody has to guess how the end is called. The messages name them as they name `\If`.

`\newalgorithmbranch{Catch}{Try}[e]{…}` makes a command that ends the part of a `\Try` before it and begins another, as `\ElsIf` does in an `\If`. With `\newalgorithmbranch[last]` no part may come after it, as after `\Else`.
A block whose last code is empty has no last line. Two blocks may have one end, as `\For` and `\ForAll` have.

LaTeX's `\algblock` and `\algblockdefx` are not taken: they have five forms for it, and their code is written in the package's own notation.

## The float

```text
\begin{algorithm}[places]
\caption{text}\label{name}
\begin{algorithmic}[1]
…
\end{algorithmic}
\end{algorithm}
```

It does as `listing` of `document` does:

- **Without places it stands where it is written, and a long one goes on over the next pages.** With `[t]`, `[htbp]` and so on it floats as a figure does and is not divided.
- Its counter is `algorithm`, `\thealgorithm` prints it, and in a `book` `\counterwithin{algorithm}{chapter}` is there from the start, as for figures.
- `\listofalgorithms` sets the heading "List of Algorithms" and the entries, as `\listoflistings` does.
- `\caption*` and `\caption[Short]{…}` are those of `document`, and so are `\nameref` and `\autoref`.

In LaTeX it floats by itself, and people write `[H]` to stop that. Here it is the other way round, as with listings: an algorithm belongs to the text that explains it, and a float cannot be divided.
`[H]`, LaTeX's way to say so, is taken for every float of `document`, and here it says what is so without it.

`algorithmic` also stands alone, without a number and a caption, between two paragraphs, in an item of a list, in a box.

**Over several pages.** Each statement is a box, and the page may end between two. It does not end after the first line of a block, nor before its last.
The caption, the `\Require`, `\Ensure`, `\Input` and `\Output` at the beginning and the first two numbered lines stay together; where fewer than two lines are numbered, any two count. The last two lines stay together too, with the rule
below them. With `algorithmends` false the last statement of a block stays with the line before it, as its end would. An algorithm that is too short for all this stays whole. Only lines that stand together and are higher than a page are divided all the same. A
single statement is never divided. The rules are at the beginning and at the end only, and the cut is open, as that of a `framed` box. `algorithmkeeplines`, like `codekeeplines`, keeps short ones on one page.

## The look

- **Rules.** Three, over the width of the text: 0.8pt above the caption and at the foot, 0.4pt below the caption. So LaTeX's float has it. `algorithmic` by itself has none.
- **Caption.** At the left, the word and number in bold and no colon, above the algorithm wherever `\caption` is written: the three rules want it there, and many write it at the end.
- **Indentation.** 1.5em for each block.
- **Guide lines** down the blocks, thin and gray, where `algorithmguides` is `true`. They go through long statements without a gap. They are off by default: "end if" says the same.
- **Ends.** `algorithmends` is `false` for algorithms without the lines "end if", "end while". Then the guides are worth having. Most textbooks set them in one of the two ways.
- **Numbers** in `\footnotesize` with a colon, flush right, in a column with room for two digits, so that all algorithms of a document begin at the same place. One that goes past line 99 has a column as wide as its last number.
- **Keywords** in bold; names of functions in small capitals.
- **A comment** ends at the right edge, with ▷ before it. If it has no room beside the statement it goes to the next line, also at the right edge. One that is wider than a line is a paragraph, which begins on a line of its own. `\set algorithmcommentplace {text}` has it follow the text.
- **A long statement** goes on in the next line, 1em further in than it began, and ragged at the right: between a few words and formulas the spaces of a justified line are too wide. It was plain to see in the trial.
- **Formulas** in a statement are those of text. A `$$…$$` in a statement is set in the lines of that statement. The guides go past it.

In a column, a `minipage` or a list the lines are as long as those of the text there. In right-to-left text all is mirrored: the numbers and the indentation at the right, the comments at the left. That does not come by itself. In
the trial the numbers stayed at the left and the lines were not set in, so the package has to ask for the direction, as `box` does for its bar.

### Settings and styles

| Name | What it is | Default |
|---|---|---|
| `algorithmabove`, `algorithmbelow` | the space around an algorithm that does not float | 8pt plus 2pt minus 2pt |
| `algorithmrule`, `algorithmmidrule` | the thickness of the outer rules and of that below the caption | 0.8pt, 0.4pt |
| `algorithmrulecolor` | their color | `auto` |
| `algorithmrulesep` | between a rule and the text | 3pt |
| `\algorithmindent` | how far a block is set in | 1.5em |
| `\algorithmhang` | how far the further lines of a statement are | 1em |
| `algorithmguides` | `true`: lines down the blocks | `false` |
| `algorithmguiderule`, `algorithmguidecolor` | their thickness and color | 0.4pt, `silver` |
| `algorithmends` | `false`: no lines "end if". `\Until` stays, and an end with a comment after it | `true` |
| `algorithmstep` | every how many lines have a number; 0 is none | 0 |
| `\algorithmnumbersep` | between the number and the line | 0.5em |
| `algorithmcommentplace` | `right` or `text` | `right` |
| `algorithmkeeplines` | an algorithm of so many lines or fewer is on one page | 0 |
| `\algorithmstyle` | the whole | nothing |
| `\algorithmkeywordstyle` | keywords | bold |
| `\algorithmnamestyle` | names in `\Function`, `\Procedure`, `\Call` | small capitals |
| `\algorithmnumberstyle` | line numbers | `\footnotesize` |
| `\algorithmnumberlayout{num}` | their arrangement | 4: |
| `\algorithmcommentstyle` | comments | nothing |
| `\algorithmcommentlayout{text}` | their arrangement | ▷ text |
| `\algorithmcaptionstyle`, `\algorithmcaptionnumberstyle` | the caption; its word and number | `\captionstyle`; bold |
| `\algorithmcaptionlayout{name}{num}{title}` | its arrangement | Algorithm 1 Title |

```text
\set algorithmguides {true}
\set algorithmends {false}
\addto\algorithmkeywordstyle{\color{navy}}
```

gives the same algorithm with blue keywords, gray lines down the blocks and no "end while": five numbered lines instead of six.

A mistake in a word, as `\set algorithmcommentplace {left}`, is an error that names the words there are.

## The words, and other languages

Each word is a macro. Their names are LaTeX's, since documents redefine them, and such a line is pasted with the algorithm:

`\algorithmicif`, `\algorithmicthen`, `\algorithmicelse`, `\algorithmicelsif`, `\algorithmicfor`, `\algorithmicforall`, `\algorithmicdo`, `\algorithmicwhile`, `\algorithmicrepeat`, `\algorithmicuntil`,
`\algorithmicloop`, `\algorithmicfunction`, `\algorithmicprocedure`, `\algorithmicreturn`, `\algorithmicend`, `\algorithmicrequire`, `\algorithmicensure`, `\algorithmicinput`, `\algorithmicoutput`.

The two words of the float are `\algorithmname` and `\listalgorithmname`, as `\figurename` and `\listfigurename` are. Two words are added: `\algorithmicelsif`, and the pattern of the last lines,
`\algorithmicendlayout{word}`, "end if", since other languages have another order: "fin si", "Ende Wenn".

```text
\renewcommand{\algorithmicrequire}{Input:}
\renewcommand{\algorithmicwhile}{solange}
```

The words are plain and `\algorithmkeywordstyle` is around them. `\textbf{Input:}`, as LaTeX users write it, gives the same.

**`document` does not choose its words by the language.** After `\selectlanguage{de}` a figure is still a "Figure", and the document redefines `\figurename`. So this package does not do it alone. If texish gets
words by language, it has to be in one place, for all packages, and these words are then entries there. That is a piece of work of its own.

## Messages

Every message has the place in the source. In the trial the first, second and fourth came at the right moment and with the place, in rougher words.

| Written | Message |
|---|---|
| `\EndWhile` in an open `\If` | `\EndWhile: the \If of line 4 is still open; \EndIf ends it` |
| `\EndIf` and nothing open | `\EndIf: there is no \If that it could end` |
| `\Else` outside an `\If`, or after an `\Else` | `\Else: there is no \If that it could belong to`; `\Else: this \If has one already` |
| `\end{algorithmic}` in an open `\While` | `\begin{algorithmic}: the \While of line 1 has no \EndWhile` |
| `\State` outside | `\State stands in \begin{algorithmic} … \end{algorithmic}` |
| text before the first command | `\begin{algorithmic}: a line begins with a command, as \State` |
| `\EndIf \Return $x$` | a warning: `\Return stands in the line of \EndIf; a line of its own is \State \Return` |
| a second `\begin{algorithmic}` in one | `\begin{algorithmic} stands in another one; \State and the blocks go on in the same` |
| `\State a {\State b}` | `the brace opened here is not closed before \State, which ends the \State of line 4`, from texish itself |
| `{\State a}` | `the group ends here in which the \State of line 4 stands, …`, as well |
| `\ElsIf` after an `\Else` | `\ElsIf: this \If has its \Else already, and after that only \EndIf comes` |
| `\Return` where no line is open | `\Return stands in a line: \State \Return` |
| a `\label` in a line of `\Require` | a warning: `\label{a} comes before the \State it is to refer to, so \ref{a} prints nothing; put it after the \State` |
| `\algrenewcommand`, `\algblock`, `\algnotext` and their like | each says what to write here: `\algrenewcommand: write \renewcommand{\algorithmicrequire}{…}` |
| `\renewcommand{\algorithmicindent}{…}`, `\alglinenumber`, `\algorithmiccomment` | the same, at the next `\begin{algorithmic}`, since it would do nothing |
| `\newalgorithmblock{If}…` | that of `\newcommand`: there is a command already |

"Line 4" is the line of the algorithm, which the package counts anyhow. Better is the line of the file, and a second place shown under the first; see what texish lacks.
An `\Endif` is `Unknown command: \Endif`, from texish itself; it would do well to say `did you mean \EndIf?`, as it does for variables and options.

## Copying, and accessibility

- **The text of the PDF is in the order of the source**: `if d[u] + w(u, v) < d[v] then`. Words, signs and spaces came out right in the trial.
- **The line numbers are to be drawn and not be text**, as those of `code` are, so that who copies an algorithm has the algorithm alone. They are set with `\nocopy`.
- **The guide lines** are drawn rules and no text.
- **Indentation** is lost in copying, as that of any text. With the lines "end if" the meaning is not; it is one more reason why they are there by default.
- **Blocks are not told by color alone**, and the gray of the guides bears no meaning that the indentation has not.
- **Tags.** Texish has no tagged PDF yet (`design.md`, stage 6). When it has, an algorithm is a list whose items are lines, blocks are lists in them, and the caption is a caption. The package knows all of this where it sets a line, so nothing in the syntax has to change.

## How it is built

- **`\begin{algorithmic}`** sets the state: the step, the line, the blocks that are open (a list of names with their lines), and whether a line is open. It is a `\newenvironment[endinpar]`. The lines
  are collected in a box and set out with `\unvbox` at the end, for by then their number is known, by which `algorithmkeeplines` goes.
- **Each command that begins a line** closes the one before it and opens a box with `\beginvbox`. The text after it is read straight into the box, so it is no argument: `\verb`, footnotes, labels and formulas work.
- **Closing a line** puts the box beside its number and its guides, top line to top line. The guides are rules as high and as deep as the box, and the boxes touch, so the guides have no gaps. The line then waits until the next one is closed or the algorithm ends, for only then it is known whether it is the last and the page may end above it.
- **Blocks** are a stack. An opening command puts its name on it *before* the box is opened, since what is set in a box ends with it. All the built-in blocks are made with the code of `\newalgorithmblock`.
- **The caption** is `document`'s, with a `\captionlayout` of its own that keeps it in a box. The body of the float is collected too, and the rules, the caption and the body are set out at the end.
- **The float** is made as `listing` is, with the code that both share: `\begincaptioned[places]{counter}{word}{list}{above}` and `\endcaptioned{below}` of `document`.
- **In a formula** `\Call` asks `\ifmath`, and sets its name with `\text`.
- It needs `document`, and loads `currentlabel` and `blocks`.

About 620 lines, a third of them comments and messages.

## What building changed

- **The column of the numbers** has room for two digits and not for the longest number of each algorithm. The lines are set as they are read, before the last number is known, and a page with an algorithm
  of 8 lines and one of 12 looks better when both begin at one place.
- **The caption** goes above also where it is written last.
- **A long comment**, wider than a line, is a paragraph of its own.
- **Braces around `\State`** are an error. Without it the lines after them were set in the wrong group, and nothing was said.
- **`\ElsIf` after `\Else`** is an error, and a document's own branches have `[last]` for the same.
- **With `algorithmends` `false`** an end with a comment keeps its line, so that the comment is not lost.
- **The list** is set with `\contentslist`, for `\listentries` knows only the lists of `document`.

## What texish lacks

1. **Text that is seen and not copied.** The engine has it for the numbers of `code` (`Canvas.unread`), and no command gives it. Wanted: a command for a piece of a line, in the manner of `\phantom`. It is small, and
   a package that prints verse numbers or marks at a margin wants it too.
2. **`$p \gets \textbf{nil}$` sets "nil" in the italics of variables, without a warning**, and so do `\textsc`, `\textit` and `\emph`; spaces in them are lost. `\textrm`, `\textsf`, `\texttt` and `\text{\textbf{nil}}` are right. Algorithms are full
   of it, and pasted ones above all. In LaTeX it is bold text. This is a fault of texish, whatever becomes of the package.
3. **A place that is kept.** `\errorat` finds the place of an argument of the macro that is running. Once the argument is put in a variable, the place is that of the macro. So "the `\While` opened here" cannot point
   to the `\While`. Wanted: a place as a value, and an error that shows two.
4. **Words by the language**, as said above.
5. **`[H]`** for figures and tables: `'H' is no place for a float (h is here, …)`. Pasted documents have it often. `document` takes it for all floats: the figure stands where it is written, and does not float.

6. **`\unhbox` in a paragraph** gave words between which no line ended. Now a comment is set once in a box, measured there, and given to the paragraph from it where it is wider than a line.
7. **`\endvbox` inside braces that were opened after `\beginvbox`** ended the group of the braces, and nothing was said. Now it is an error that names what the author wrote, and the package does not look for it.
8. **The brackets of a `\newcommand`** took no macro. Now they do, `\newcommand{\name}[\parameters]{…}`, and `\newalgorithmblock` is written with it.
9. **A line that is begun inside braces that end before it**, `{\State a}`: "the group ends here in which the `\State` of line 4 stands, and there was no \endvbox". The author has no `\endvbox`. Wanted: an
   error for a pair that a macro begins without the name of the command that ends it.

All but 3, 4 and 9 are made; those are work of their own, and the package does not wait for them.

## What is left out

- **The syntax of `algorithm2e`.** A page in the README shows the two side by side for who rewrites one.
- **LaTeX's `\algstore` and `\algrestore`**, for cutting an algorithm by hand at a page's end. It is divided by itself, and `first=` does for one in two parts.
- **`algcompatible`**, the older set with names in capitals, `\STATE` and `\IF`. `Unknown command: \STATE` is plain enough.
- **Keywords found in plain text** and blocks made from indentation. That is a listing: `\begin{code}` with a grammar for pseudocode.
- **Algorithms beside one another**: two `minipage`s do it.
- **Two-sided notes and boxes around lines.** `framed` of `box` goes around the whole.

## Settled

All of these are decided as the right column says.

| | Choice | Decision |
|---|---|---|
| 1 | Name: `algorithm`, `algorithms` or `algpseudocode` | `algorithm`: LaTeX's own for the float, and one line to load all |
| 2 | Without places: floats as in LaTeX, or stands where it is written as `listing` does | as `listing` does. It is the better behaviour, and the same in the whole of texish |
| 3 | `[H]`: an error with the cure, or taken | taken, for every float: documents from LaTeX are full of it, and it harms nothing |
| 4 | Names of the words: LaTeX's `\algorithmicif`, or `\algorithmifname` after texish's rule | LaTeX's: they are pasted with algorithms. The settings have texish's pattern |
| 5 | Guide lines by default | off, as in LaTeX, as long as the lines "end if" are on |
| 6 | Words by the language | not here; a design of its own, for `document` and all packages |
| 7 | `\Return` beginning a line by itself where none is open | no: one meaning, and a warning where the `\State` is missing |

## Order of building

| | Piece | Size |
|---|---|---|
| 1 | In texish: `\textbf`, `\textit`, `\textsc`, `\emph` in a formula | small, with tests in `tests/math` |
| 2 | In texish: a command for text that is not copied; `[H]` for every float | small |
| 3 | The lines: `algorithmic`, statements, all blocks, the stack and its messages, numbers, labels | 200 lines, half of the work |
| 4 | The look: comments, hanging lines, guides, ends, all settings and styles | 70 lines |
| 5 | The float, its list, pages and where they may end; the part shared with `listing` | 50 lines, and a small change in `document` |
| 6 | `\newalgorithmblock`, `\newalgorithmbranch` | 30 lines |
| 7 | README, with the table for `algorithm2e`; the package in the list of packages and in `for-ai-models.md` | a page |

3 to 6 are one agent's work, and the tests go with each: every command, setting and message, a division between pages at every kind of line, blank lines, right-to-left text, and the three algorithms as a page to look at.

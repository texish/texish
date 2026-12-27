# Computing in texish

How a document computes: numbers, lengths, conditions, lists. For people and for AI models who write texish. The
reasons are in [expressions.md](expressions.md).

## Two rules

1. **Braces hold text, unless something says "expression".** These say it:
   an `=` before the braces (`\set x = {…}`, the parameter `x=` of a macro), `\the{…}`, and every place that can only
   take a condition or a number (`\if {…}`, `\while {…}`, `to:{…}`, `\vskip {…}`, the coordinates of a point).
2. **In an expression a word is a name, and a text stands in quotes.** `title` is the variable, `"title"` the word.
   `n` and `\n` are the same variable; write `n`.

```texish
\set n = {3}                       // computed: the number 3
\set m = {n * 2 + 1}               // 7
\set gap = {2em + 3pt}             // a length
\set title {Songs of the sea}      // a text, kept as it is written
\set wrong {n + 1}                 // also a text: "n + 1"

There are \the{n + 1} songs.       // There are 4 songs.
```

## Conditions

```texish
\if {n > 2 and n < 5}a few\else many\fi
\if {2 < n < 5}…\fi                               // the same
\if {title = "Psalms" or not given(title)}…\fi
\if {n in xs}…\fi                                 // an item of a sequence, a key of a map, a piece of a text
\if {n not in xs}…\fi
```

Equality is one `=`. A condition is `true` or `false`, or a number, of which 0 is false. A text is neither, and an
error: `given(title)` asks whether there is one. `given` is also the only way to name a variable that may not be set.

The branches of an `\if` are text, also in an expression, so a value in one is written with `\the`:

```texish
\set a = {\if {given(gap)}\the{gap}\else 28\fi}   // with a bare gap, a would be the word "gap"
```

## Numbers and lengths

`+ - * / % ^` and parentheses, as anywhere; `%` is the remainder. `*` is always written: `2 * n`, not `2n`. Units are
`pt pc in cm mm em ex`. A length and a number make a length: `\the{2in + 1pt}` is `145pt`, and `(2in + 1pt) / 1pt` the
bare 145.

```texish
\hbox to:{hsize / 2 - gap} {…}
\vskip {n * 6pt}
\picture width:{w + 2 * edge} height:40pt {
  \line{(x - 8, y) (x + 8, y)}                    // points in parentheses
  \line{x y {x + 8} y}                            // or bare numbers: a sum with spaces in it stands in braces
}
```

A length that stretches is no expression: `\set skip {12pt plus 2pt}` keeps one, and `\vskip {n * 6pt} plus 2pt` takes
one.

Functions: `min max abs floor ceil round(x, places) trunc mod sqrt exp ln sin cos tan` (with `sind cosd tand` for
degrees), `size(xs)`, `cat("a", b)`, `bitand bitor bitxor bitnot shl shr`; constants `pi` and `tau`. Every command that
gives a value is a function too: `nth(xs, 2)`, `head(xs)`, `wd("box")`.

## Lists and maps

```texish
\set xs {\seq{3 1 2}}
\set days {\map{1 31 2 28 3 31}}
\the{xs[1]}                        // 3: items are counted from 1
\the{days[2]}                      // 28: the entry with the key 2
\the{row.name}                     // the entry "name" of a map
\if {days[13] = none}…\fi          // what is not there is none

\filter\x{xs}{x > 1}               // 3, 2
\transform\x{xs}{x * x}            // 9, 1, 4
\sortby\x{xs}{-x}                  // 3, 2, 1
\for\i{\range{1}{n - 1}}{\the{i * i} }

\set big = {\filter\x{xs}{x > 1}}  // a command that gives a list may stand in an expression
\the{size(\filter\x{xs}{x > 1})}   // 2
```

Where a command asks for items, one word that names a list or a map, `{xs}` or `{row.parts}`, is that list, as `{\xs}` is.
Any other word is a text.

A key written after a point has to be there: `row.nme` is an error, `'row.nme' is not set; did you mean row.name?`.
`given(row.name)` asks for it, and so does `row.name = none`. A key in brackets may be missing, `row["name"]`, and is `none`
then. The value of a counter that has not been declared is an error too.

Whole numbers are exact up to 9007199254740991. A result beyond that is an error, and never a wrong number.

## Rows of a table from a loop

A loop, an `\if` and a macro may make the rows of a table, with `&`, `\\` and `\hline` in them, and also the cells of one
row. So they may in an `align`, a `cases` and a matrix:

```texish
\set sum = {0}
\tabular{l r}{
  \for\c{costs}{\set sum = {sum + c.value}\c.key & \the{fixed(c.value, 2)} \\}
  \hline
  All & \the{fixed(sum, 2)} \\
}

$$\matrix{\for\i{1 2 3}{\i \for\j{2 3}{& \the{i ^ j}} \\}}$$
```

The variables of the loop hold in every cell of its rows, and what its body sets goes on to the next cell and the next turn,
as in any loop: a sum may be kept in one. What a macro sets holds in all the cells that it makes. What is typed in a cell
itself holds in that cell alone. A loop without items makes no row.

## Macros that compute

```texish
\def sq x= {\the{x * x}}           // x= takes a value: its argument is an expression
\sq{n + 1}                         // 16
\the{sq(n + 1) / 2}                // 8: the same macro, called as a function

\def box [pad=3pt] w= {…}          // an option, with what it is when it is not given
\box pad:{2 * gap} {hsize}
\the{box(hsize, pad: 2 * gap)}

\def heading t {\bfseries \t}      // a plain parameter takes text
```

An option goes before the arguments, by its name. One that the macro does not have is an error at that place:
`\box: unknown option 'pda:' (it takes pad:)`.

Options may stand in brackets as well, with a colon or an equals sign, and a comma or a space between two of them:

```texish
\def recipe [serves:4] [time:30] name {…}
\recipe[serves:8]{Bread}
\recipe[serves=8, time=20]{Bread}
\recipe[8]{Bread}                  // without a name, it is the first
\recipe[serve:8]{Bread}            // an error: unknown option 'serve:'
```

What does not begin with the name of an option, `[see: below]`, is a text and the value of the first.

A text may have a colon in it too, so a word is taken for an option only where it can be nothing else: it is a name, a colon
and straight after that a value, and behind it there is an argument in braces for each that the macro takes. What does
not fit this is an argument or text, as it always was:

```texish
\def shout words {…}
\shout loud:on {Stop!}     // an error: {Stop!} is the argument, so loud:on is one too many
\shout note: words         // the argument is `note`, as a space comes after the colon
\shout 12:30 {x}           // the argument is `12:30`, which begins with no name
\shout a:b                 // the argument is `a:b`, as no other comes after it

\def pair a b {…}
\pair a:b {c}              // two arguments
```

Where the word may be an argument and is nearly the name of an option, `\box pda:4`, there is a warning. An argument in
braces, `\shout{a:b} {x}`, is never taken for an option.

**An option with the name of a command.** In a body `\name` is the parameter `name`, whatever else has that name, so new
commands of the engine break no macro. Where the body needs the command, the option is declared with two names, that for the
call and that for the body:

```texish
\def label [at place:{0 0}] [color ink:black] words {\at{\place}{\color{\ink}\words}}
\label at:{30 40} color:red {here}
```

In an expression it is the second as well, `{size(place)}`. With one name, `[color:black]`, the body `{\color{\color}…}` would
give the option to itself, and the macro's definition warns of that.

A parameter that is computed with is written with `=`. A text for it stands in quotes, `\f{"red"}`. A macro called as a
function gives the value it ends with, or else the text it writes. What it sets is gone when it returns, also what it sets with `\keep`.

An argument may be left out only where it has a default. In `\oven{425}, and`, where `\oven` takes two arguments, the second
is the comma. There is a warning of that; an empty argument is written `{}`.

## How long a setting holds

A macro is a scope of its own: what it sets and defines is gone when it ends. So is a group, `{…}`, a box, a formula and
an environment. A loop is none, and neither is a branch of an `\if`:

```texish
\set i = {1}
\while {i <= 3} {\the{i} \set i = {i + 1}}         // 1 2 3
\set total = {0}
\for\x{\xs}{\set total = {total + x}}              // total is the sum afterwards; \x is what it was before
```

A macro reads the variables of the macro that calls it, and changes none of them. To hand something back, give a value:

```texish
\def tax price= {\set rate = {0.2}\the{price * rate}}    // rate is the macro's own
\set due = {tax(50)}
```

| Written | Holds until |
|---|---|
| `\set x …` | the end of the macro or group it stands in |
| `\keep\set x …` | the end of the innermost group, past all macros |
| `\global\set x …` | the end of the document |

`\keep` is for a macro that is there to set something, and stands before `\def`, `\let`, `\addto` and `\mapset` too:

```texish
\def exam {\keep\set boxfill {lightyellow}\keep\def boxstyle {\small}}
```

Fonts, colors, the language and the parameters of the page (`parindent`, `leftskip`, `baselineskip`, …) need no `\keep`:
they last to the end of the group, also when a macro sets them. So do the boxes of `\setbox` and the names of points.
Counters are in no scope. What a package defines holds everywhere, wherever `\use` stands.

The code of `\newenvironment` and of a hook sets for the text after it. So does a style, such as `\boxstyle`, which the
package runs with `\inplace`: `\inplace\name` runs a macro as if its body were written there.

## What the messages mean

| Written | Message |
|---|---|
| `\if {n == 2}` | `equality is written with one =` |
| `\if {a && b}`, `\if {!a}` | `write 'and', not '&&'`; `write 'not', not '!'` |
| `\if {n \= 2}` | `write '=', not '\='` |
| `\if {style = bold}` | `'bold' is not set; a text in an expression stands in quotes, "bold"` |
| `\if {titel = "x"}` | `'titel' is not set; did you mean title?` |
| `\if {title}` | `title is the text "Psalms", not true or false; given(title) asks whether there is one` |
| `\if n > 2` | `a condition stands in braces: \if {n > 2} … \fi` |
| `\set x = 5` | `what is computed stands in braces: \set x = {5}; …` |
| `\the{2n}` | `expected an operator before 'n'; 2 times n is written 2 * n` |
| `\set w {n + 1}\the{w * 2}` | `w is the text "n + 1", not a number; \set w = {n + 1} computes it` |
| `\the{\calc{n + 1}}` | ``Unknown command: \calc; \the{…} sets what an expression gives, and \set x = {…} keeps it`` |
| `\def f x {\the{x * 2}}\f{1 + 2}` | `x is the text "1 + 2", not a number; a parameter written x= takes a value` |
| `\def f x= {\the{x * 2}}\f{"red"}` | `\f: x is the text "red", not a number`, at the argument |
| `\the{costs.Boat}` | `'costs.Boat' is not set; did you mean costs.Boats?` |
| `\value{figre}` | `there is no counter 'figre'; did you mean figure?` |
| `\the{10 ^ 21}` | `this number is too large: whole numbers are exact up to 9007199254740991` |
| `\def a {\hbox{\a}}\a` | `\a: values are computed more than 500 deep inside one another — the macro calls itself and never comes to an end` |

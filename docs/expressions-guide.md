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

\filter\x{\xs}{x > 1}              // 3, 2
\transform\x{\xs}{x * x}           // 9, 1, 4
\sortby\x{\xs}{-x}                 // 3, 2, 1
\for\i{\range{1}{n - 1}}{\the{i * i} }
```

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

An option goes before the arguments, by its name. A word that is nearly an option, `\box pda:4 {10}`, is read as an
argument, with a warning.

A parameter that is computed with is written with `=`. A text for it stands in quotes, `\f{"red"}`. A macro called as a
function gives the value it ends with, or else the text it writes. What it sets is gone when it returns.

**A counter in `\while`** is set with `\global`, since each turn of the loop is a group:

```texish
\set i = {1}
\while {i <= 3} {\the{i} \global\set i = {i + 1}}
```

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
| `\def f x {\the{x * 2}}\f{1 + 2}` | `x is the text "1 + 2", not a number; a parameter written x= takes a value` |

## Now and becomes

The forms on the left still work, and are going away. Write those on the right.

| Now | Becomes |
|---|---|
| `\set x {\calc{n + 1}}` | `\set x = {n + 1}` |
| `\calc{n + 1}` in a line of text | `\the{n + 1}` |
| `\vskip \calc{2 * gap}`, `width:{\calc{a + b}}` | `\vskip {2 * gap}`, `width:{a + b}` |
| `\line{\calc{x - h} \y \calc{x + h} \y}` | `\line{(x - h, y) (x + h, y)}` |
| `\+ {\a} {\b}`, `\-`, `\*`, `\/` | `a + b`, `a - b`, `a * b`, `a / b` |
| `\round{\x}{2}` in a line of text | `\the{round(x, 2)}` |
| `\if {\> {\n} {2}}`, `\<`, `\>=`, `\<=` | `\if {n > 2}`, `<`, `>=`, `<=` |
| `\if {\= {\c} {auto}}`, `\!=` | `\if {c = "auto"}`, `!=` |
| `\if {\> {\n} {0}}\if {\< {\n} {9}}…\fi\fi` | `\if {0 < n < 9}…\fi` |
| `\if {\label}`, `\if {\> {\size{\label}} {0}}` | `\if {given(label)}` |
| `\mapget days {\m}` | `days[m]`; in a line of text `\the{days[m]}` |
| `\mapget row {name}` | `row.name` |
| `\maphas days {\m}` | `m in days` |
| `\contains{\xs}{\x}` | `x in xs` |
| `\nth{\xs}{2}` | `xs[2]` |
| `\filter\x{\xs}{\> {\x} {1}}` | `\filter\x{\xs}{x > 1}` |
| `\transform\x{\xs}{\calc{x * 2}}` | `\transform\x{\xs}{x * 2}` |
| `\def f x {\calc{(\x) * 2}}` | `\def f x= {\the{x * 2}}` |
| `\calc{\f{\x} + 1}` | `f(x) + 1` |

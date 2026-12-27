# Expressions and scopes

The design of texish's macro language: what may be computed and where, and how long a variable lasts. It replaces
`\calc`, the prefix comparisons and the scope rules of today. Steps 1 to 3 of section 7 are built: expressions work
everywhere they are expected, the older commands work beside them, and the scopes are those of before. How to write them
is in [expressions-guide.md](expressions-guide.md).

## The language by example

```texish
\set n = {3}                         // = {…} computes
\set title {Songs of the sea}        // {…} alone is text, as before
\set gap = {2em + 3pt}               // a length

\if {n > 2 and n < 5} a few \else many \fi
\if {2 < n < 5 or title = "Psalms"} … \fi

There are \the{n + 1} songs.         // a computed value in running text
\hbox to:{hsize / 2 - gap} {…}       // whatever takes a number takes an expression
\line{(x - 8, y) (x + 8, y)}         // so do the parts of a point

\def sq x= {\the{x * x}}             // x= takes a value: its argument is an expression
\sq{n + 1}                           // 16
\set area = {sq(n + 1) * 2}          // the same macro, called as a function: 32

\set days {\map{1 31 2 28 3 31}}
\set feb = {days[2]}                 // an entry of a map, or the nth item of a sequence
\if {13 in days} … \fi

\set i = {1}
\while {i <= 3} {\the{i} \set i = {i + 1}}      // 1 2 3: a loop makes no scope
\for\i{\range{1}{n}}{row \the{i}, }

\def box w= {\set half = {w / 2} …}  // half is gone when \box ends
\def xrange a= b= {                  // says that it sets things for its caller
  \keep\set plotXmin = {a}
  \keep\set plotXmax = {b}
}
```

```
songs.texish: 'bold' is not set; a text in an expression stands in quotes, "bold" (line 4, column 14):
\if {style = bold}
             ^
```

Four rules carry all of it:

1. **Braces hold text, unless something says "expression".** An `=` says it (`\set x = {…}`, a parameter `x=`), and so
   does a place that can only take a number or a condition (`\if`, `\while`, `to:`, `\vskip`, `\the{…}`).
2. **In an expression a word is a name and a text stands in quotes.** `n` and `\n` are the same variable.
3. **A macro call and a written group each make a scope. Nothing else does**: no `\if` branch and no turn of a loop.
4. **An expression is parsed once.** Its tree is kept with the macro's body and only evaluated afterwards.

## What was measured

Release build with counters and a clock added. "Expressions" is the time in `\calc` and in the conditions of `\if`, with
the macros they call, over all passes and without the start of the program.

| Demo | Expressions | Share of the run | `\calc` and `\if` run per pass | Written at |
|---|---|---|---|---|
| qr | 575 of 1216 ms | 47% | 332,590 | 163 places |
| music | 196 of 436 ms | 45% | 44,038 | 422 |
| railroad | 52 of 199 ms | 26% | 17,388 | 335 |
| chess | 28 of 155 ms | 18% | 11,443 | 104 |
| plot | 21 of 126 ms | 17% | 5,278 | 222 |
| calendar | 8 of 71 ms | 11% | 2,554 | 47 |
| circuit | 5 of 71 ms | 7% | 1,899 | 271 |

One evaluation takes 1 to 2 µs today, the macros it calls included. A prototype that walks a tree for
`ox + (v - xmin) * sx`, with variables held as pointers, takes 0.11 µs. The shares are upper bounds on the gain, since
the macros called go on costing time: at the very best a QR code would take half as long, and a calendar a tenth less.
**The reason to do this is that it is right; speed matters for packages that compute.**

About scopes, over the 54 demo documents that run in both builds:

- **Loops without a scope change nothing**: all 54 PDFs came out the same with the scope of `\for` and `\while` removed.
- **43 macros set a variable that is read after they end.** They are the ones that need `\keep` (listed under question
  4).
- **236 macros and environments set variables that macros they call read**, 362 variables in all. So bodies must go on
  reading their caller's variables.
- **`\global\set` never met a variable that an open group had set itself**, in 519,669 runs over 626 variables.

## 1. The grammar

```
expression = conjunction { "or" conjunction }
conjunction = negation { "and" negation }
negation   = "not" negation | comparison
comparison = sum { ("=" | "!=" | "<" | "<=" | ">" | ">=" | "in" | "not in") sum }
sum        = product { ("+" | "-") product }
product    = sign { ("*" | "/" | "%") sign }
sign       = ("-" | "+") sign | power
power      = postfix [ "^" sign ]                       groups to the right; -3^2 is -9
postfix    = atom { "." name | "[" expression "]" }
atom       = number [unit] | number command | text | name | name "(" [arguments] ")"
           | command { group } | \if … \fi | "(" expression ")" | "{" expression "}"
arguments  = [option ":"] expression { "," [option ":"] expression }
text       = "…" | '…'
```

**Values.** Those of `value.avin`, with no new kind.

| Kind | Written | Notes |
|---|---|---|
| number | `3`, `.5` | |
| length | `2em`, `3pt`, `0.5\hsize` | `em` and `ex` are measured when the tree is evaluated. A number right before a command is TeX's factor |
| text | `"e4"`, `'"'` | the other quote may stand inside. Commands work: `"\file.\rank"`. A formula too, `"$x$"`, and gives a material |
| truth value | `true`, `false`, a comparison | |
| absence | `none` | also what `days[13]`, `xs[99]` and a field that is not there give |
| sequence, map, point | a variable, a function, `\seq{…}`, `\map{…}` | no literals of their own: `\seq` and `\map` are enough |

**Names.** A name is letters, digits and underscores. It is looked up in this order: a parameter of the macro it is
written in, a variable or macro, a function or value command, the constants `pi` and `tau`. The constant `e` goes; it is
`exp(1)`, and `e` is what people call an edge or an entry (`plot` does). `and or not in true false none` are reserved.

**`n` and `\n`** are the same in an expression. `n` is the form to write. `\n` stays because `0.5\hsize` and
`\nth{\p}{1}` are natural, and because a command with braces after it is an operand: `\ptx{\p} + 1`, the same as
`ptx(p) + 1`.

**Rules of the operators.**

- `+ -`: a length and a number give a length, the number counting as points, as everywhere in texish. `hsize` and the
  other parameters of the page that are lengths are lengths.
- `/` and `%` by 0 are an error.
- `* / %`: a length and a number give a length; a length by a length gives a number for `/`; for `*` it is a plain
  number too, so that `sqrt(w*w + h*h)` works. `min max abs floor ceil round trunc mod` keep a length a length.
- A glue counts as its natural size. Glue is written as today, `\vskip {2 * gap} plus 1fil`; `plus` and `minus` are
  words of the glue arguments and not of expressions.
- `=` compares as `\=` does now: as numbers where both are, an absence equal only to an absence, a material by its text.
- `<` and its like compare two texts by their characters and anything else as numbers. They chain: `2 < n < 5`.
- `x in m` asks for a key of a map, an item of a sequence, or a piece of a text (`\maphas` and `\contains`).
- `and` and `or` stop as soon as the answer is known, and give a truth value.
- **There is no operator that joins texts.** `+` on `"1"` and `"2"` would have to guess; Lua gave joining its own `..`
  for that reason. `\set sq {\f\r}` and `cat(f, r)` do it.

**A condition is a truth value, a number (0 is false) or an absence (false). A text or a sequence is an error**, unless
the text writes a number, `true` or `false`. The question "is there anything?" is `given(label)`, which is also the one
form that may name a variable nobody set. This is stricter than today, and on purpose: were a text true,
`\when{n > 2}{…}` with an ordinary parameter would be true for every `n` again, one level away from where the user saw
it.

**Errors.** Each points at the name or operator itself.

| Written | Message |
|---|---|
| `style = bold` | `'bold' is not set; a text in an expression stands in quotes, "bold"` |
| `n == 2` | `equality is written with one =` |
| `n && m`, `n \= 2`, `!n`, `n mod 2` | `write 'and', not '&&'`, and so on |
| `2n` | `expected an operator before 'n'; 2 times n is written 2 * n` |
| `n > ` | `something is missing after '>'` |
| `n 2` | `expected an operator before '2'` |
| `w * 2`, `w` being the text `n + 1` | `w is the text "n + 1", not a number; \set w = {n + 1} computes it` |
| `x * 2`, `x` a plain parameter given `1 + 2` | `x is the text "1 + 2", not a number; a parameter written x= takes a value` |
| `\if {title}` | `title is a text, not true or false; given(title) asks whether there is one` |
| `sq(1, 2)` | `\sq takes 1 argument, and 2 are given` |
| `sqr(2)` | `there is no function or macro 'sqr'; did you mean sqrt?` |
| `1 / n` with `n` 0 | `division by zero`; `attempt(1 / n)` gives nothing in its place |

**Rejected.** Bare words as text where no variable has the name (`style = bold`): a misspelt variable would silently be
a text, which is the fault we set out to remove. Lua's answer, that an unknown name is nil, hides the same mistakes;
Python and Typst stop with an error. Braces for text, `style = {bold}`: braces around a condition's operand look like
grouping.

## 2. Where an expression is expected, and what becomes of `\calc`

**`\calc` goes.** Three things take its place, and none is a new command.

| Need | Form |
|---|---|
| a condition, a number, a length, an index, a coordinate | the expression itself: `\if {…}`, `to:{…}`, `\vskip {…}`, `(x, y)` |
| a variable | `\set x = {…}` |
| running text, or an argument that is text | `\the{…}` |

`\the` already means "the value of", for one variable. With braces it takes any expression, and `\the\n` stays as the
short form. A TeX user knows it from `\the\numexpr n+1\relax`. Of the 1,656 uses of `\calc` in packages, 791 are the
whole value of a `\set`, about 550 are coordinates, and almost all the rest are numbers in arguments. A handful are
running text.

**Expressions stand in braces, also after `\set x =`.** The form `\set x = n + 1` without braces was the first idea, and
it has a trap: in a line of text nothing says where it ends. `\set n = 5 - and so on` would read a minus sign, and
`\set n = n (see below)` a call. TeX has exactly this trouble with `\hskip 3pt plus…`, and needs `\relax` against it.
Braces are also what the tree is kept on. `\set x = 5` is an error that shows the right form, never a guess.

**The `=` means the same thing three times**: `\set x = {…}`, a parameter `x=` and `[x=default]`. A parameter with an
`=` was decided on 2026-12-24 to take a value once, evaluated as `\set x {…}` would; now it is evaluated as
`\set x = {…}` would, so `\sq{n + 1}` works and a text is passed as `\f{"red"}` or by a variable. No package uses one
yet.

**A plain parameter in an expression is the value of its argument as text**: what `\set x {argument}` would hold. A
number, a length, a lone variable and a command are what they are; `1 + 2` is the text `1 + 2`, and doing sums with it
is an error. So the bug of `\x * 2` meaning 1 + 2 * 2 cannot be written any more, and authors need no defensive
`((\v) - xmin)`. In packages 197 of 1,370 parameters are used in sums; they become `x=`.

**Arguments without braces** are one token, as ever, and read as an expression where a number is wanted: `to:hsize`,
`\vskip 12pt`. **Lists of numbers and points** are parted by spaces: each item is an expression without a space in it,
or a point `(x - 8, y)`, which may have spaces and already works today, or an expression in braces.

### Old and new, from packages/

| # | Where | Today | New |
|---|---|---|---|
| 1 | calendar, a sum | `\set calRows {\calc{floor((calOffset + calDays - 1) / 7) + 1}}` | `\set calRows = {floor((calOffset + calDays - 1) / 7) + 1}` |
| 2 | calendar, leap year | `\set calDivFour {\calc{1 - min(1, calY % 4)}}` and three more lines | `\set calLeap = {calY % 4 = 0 and calY % 100 != 0 or calY % 400 = 0}` |
| 3 | calendar, two conditions | `\if {\> {\caltoday} {0}} \if {\<= {\caltoday} {\calDays}} … \fi \fi` | `\if {0 < caltoday <= calDays} … \fi` |
| 4 | calendar, a point | `\at anchor:center {\calc{calWidth / 2} \calc{calGridTop + calheadh}}{…}` | `\at anchor:center {(calWidth / 2, calGridTop + calheadh)}{…}` |
| 5 | calendar, a map | `\set calDays {\mapget calmonthdays {\calM}}` | `\set calDays = {calmonthdays[calM]}` |
| 6 | circuit, a line | `\line{\calc{cx - h} \cy \calc{cx + h} \cy}` | `\line{(cx - h, cy) (cx + h, cy)}` |
| 7 | plot, a function | `\def px v {\calc{plotOx + ((\v) - plotXmin) * plotSx}}` | `\def px v= {\the{plotOx + (v - plotXmin) * plotSx}}` |
| 8 | plot, a fold | `\total{\transform\q{\tlPts}{\calc{\ptx{\q} * \pty{\q}}}}` | `\total{\transform\q{\tlPts}{ptx(q) * pty(q)}}` |
| 9 | plot, options | `\picture width:{\calc{plotml + plotW + plotmr}} height:…` | `\picture width:{plotml + plotW + plotmr} height:…` |
| 10 | plot, an empty colour or `auto` | `\if {\= {\c} {auto}} \set prcAuto {1} \fi \if {\< {\size{\c}} {1}} \set prcAuto {1} \fi` | `\set prcAuto = {c = "auto" or not given(c)}` |
| 11 | plot, text | `\plotxpre\round{\tickv}{\plottickdec}\plotxsuf` | `\plotxpre\the{round(tickv, plottickdec)}\plotxsuf` |
| 12 | chess, a macro in a condition | `\if {\!= {\pieceat{\rySq}} {.}}` | `\if {pieceat(rySq) != "."}` |
| 13 | chess, on the board | `\if {\maphas ckFileChr {\ryNf}}` | `\if {ryNf in ckFileChr}` |
| 14 | railroad, a quotation mark | `\if {\= {\c}{"}}…\else\if {\= {\c}{'}}…` | `\if {c = '"'}…\else\if {c = "'"}…` |
| 15 | railroad, a computed key | `\set a {\mapget rrChild {\calc{\sid * 1000 + 1}}}` | `\set a = {rrChild[sid * 1000 + 1]}` |
| 16 | datamatrix, a loop | `\while {\< {\size{\dmxCw}} {\dmxDCap}} {\dmxpadone}` | `\while {size(dmxCw) < dmxDCap} {\dmxpadone}` |
| 17 | barcode, bits | `\calc{xor(shl(bcZ, 1), and(shr(\y, \i), 1))}` | `bitxor(shl(bcZ, 1), bitand(shr(y, i), 1))` |
| 18 | book, a dimension | `\vskip \calc{vsize * dedicationdrop}` | `\vskip {vsize * dedicationdrop}` |
| 19 | document, a label | `\if {\label}\hskip\calc{0 - listindent}…` | `\if {given(label)}\hskip{-listindent}…` |
| 20 | base, a box too wide | `\if {\> {\wd centerparbox} {\calc{hsize}}}` | `\if {wd("centerparbox") > hsize}` |
| 21 | calendar, inside a style macro | `\font {\headingfont} {\caltitlesize} {bold}` | unchanged; the size could be `{caltitlesize * 1.2}` |

**Rejected.** `\calc` kept under its name only for running text: two names for "the value of". `\={n + 1}`: short and it
fits the `=` rule, but in LaTeX it is the macron accent. `\set x {= n + 1}`: a text that begins with a sign means
something else. Typst's `#` switch: it parts markup from code, which texish does not.

## 3. What becomes of the commands

- **Gone**: `\= \!= \< \> \<= \>= \+ \- \* \/ \calc \round`, and the tokenizer's special case for `\!=`. The last is
  `round(x, places)`, the places being 0 if left out. There never were `\and`, `\or` and `\not`.
- **Bit functions** are `bitand bitor bitxor bitnot`, since `and`, `or` and `not` are words now. `shl` and `shr` stay.
  55 uses in packages.
- **`\if {…} … \else … \fi`** takes an expression, and stays an operand itself:
  `\set x {\if {n > 10}large\else small\fi}`.
- **`\while {…}{…}`** likewise. Its limit of a million turns stays.
- **`\for\x{items}{…}`** keeps its list argument, by the rule in VALUES-BRIEF.md: a written list gives its items, a
  sequence or a map is used as it is. The list is text, so `\for\c{red green}` needs no quotes. The numbers inside
  `\range{0}{calRows}` are expressions.
- **`\filter\x{…}{…}`** takes a condition, **`\sortby`** and **`\transform`** an expression. Only one of their bodies in
  packages has more than one statement; it becomes a macro.
- **`\ifx`** stays: it asks what names mean, not what they are worth.
- **`\ifgiven{x}{yes}{no}`** (branch `styling`) is `\if {given(x)}`, and goes. `\ifrecto` and `\iftwoside` are macros of
  `document` with two branches; they may stay, and get values beside them, `\if {recto}`. A command `\ifwhole` was not
  found on any branch; were one written it would be `x % 1 = 0`.
- **Value commands stay as commands** (`\nth`, `\size`, `\head`, `\cat`, …) and are all functions too. `xs[i]` and
  `m[k]` are the usual way to write `\nth` and `\mapget`.

## 4. Scopes

**What makes one.**

| | Scope? | Why |
|---|---|---|
| a written group `{…}` in the document, a box, a formula, `\begin … \end` | group | as today, as in TeX |
| a macro call | macro | the decision this design carries out |
| the turn of a loop, an `\if` branch | no | as in Python and TeX's `\loop`; a counter must survive its turn. The loop's own variable and `\forloop` get their earlier values back at the end |
| the code that begins or ends an environment, and that of a hook | no | it runs in the group of the environment, which is what it is there to set up |
| an argument's braces | no | they say where it ends, as today. A `\set` in an argument runs where the macro puts the argument, and ends with that macro |
| `\include` | no | as if written there |
| a package | the document | what a package sets and defines at its top holds everywhere, wherever `\use` stands |

The last is needed. Today `{\use{calendar}}\calendar{2026}{6}` says `Unknown command: \calendar`, and `\use` will not
load it again. With macro scopes the same would happen to every `\use` inside a macro.

**What an assignment does.** The same for `\set`, `\def`, `\let` and `\mapset`:

| Written | Holds until | For |
|---|---|---|
| `\set x …` | the end of the innermost scope, macro or group | everything of one's own; a loop's counter |
| `\keep\set x …` | the end of the innermost **group** | a macro that sets something for its caller |
| `\global\set x …` | the end of the document, in every scope | document-wide state, as today |

So: *a loop's counter* is a plain `\set`. *A package's setting* is a plain `\set` in the document, `\set boxfill {…}`,
which holds for the boxes after it because bodies read their caller's variables, and ends with the group it is in. *A
setting macro*, such as `\xrange`, says `\keep`. *A document-wide variable* takes `\global`. *A caller's variable* is
best changed by giving a value back: `\set total = {add(total, x)}`.

`\keep` passes through macros up to the group, and does not stop at the direct caller, for the reason that
`\xcategories` calls `\xrange`: the range has to reach the document through both. It is how a font change in a macro
already behaves, which is why the rule is easy to remember. The name reads as it works: set this, and keep it when I
end.

**Rejected.** A fourth form that changes a variable wherever it was last set (Python's `nonlocal`, Lua's plain
assignment): not one of 519,669 global assignments needed it, and it can be added later. A mark on the macro, "this one
has no scope": it would let its scratch variables out too (`xcatHi` in `\xcategories`). Naming variables as settings
once, after which any `\set` of them reaches the group: `\def note {\set boxfill {yellow}…}` would then leak, the very
fault to be cured. Making `\set` change the outer variable where there is one: that is today's trouble under another
name.

**Engine parameters belong to the group.** `\set parindent {0}` in a macro lasts to the end of the group, like `\font`
and `\color`, without `\keep`. They are the state of the page being set, not variables, and
`\def centering {\set leftskip …}` or `\small` would be useless otherwise. The list is fixed: the 51 names in
`texish/engine/parameters.avin`. Names of things in a picture (`name:`, `\coordinate`) and `\setbox` boxes belong to the
group for the same reason. **Counters** are in no scope, as today.

**A body reads its caller's variables.** `\calendar` works out `calGridTop` and calls `\calGridLines`, which reads it;
236 macros work so. Reading where the macro was *defined*, as Python and Lua do, would break all of them, and
`\set boxfill` before a box would do nothing. The price is known: a macro can see a caller's variable of the same name
by accident, which is why packages use prefixes. Private names cure that better (question 8).

**The macros that say `\keep`**, 78 of them: those that the demos showed, with every read checked against the macro that set
the value, and those that a reading of every macro that sets a variable added.

| Package | Macros |
|---|---|
| plot | `xrange yrange xstep ystep xlabel ylabel plottitle xtickformat ytickformat`, and `plotReadPoints plotResolveColor plotReflColor plotHistBins plotTrendSums`, which hand back working values. `xcategories autorange histrange` reach the document through `xrange` and `yrange` |
| document | `title subtitle author date appendix item listbegin itemmarki` to `itemmarkiv`, `enummarki` to `enummarkiv`, `enumeratenumbers beginnumberless beginfigure begintable longtableopen headingset headnote bibitem dropcapcloser` |
| book | `frontmatter mainmatter backmatter appendix` |
| base, currentlabel, theorem | `beginblock beginquoted beginsubequations`; `keeplabel`; the code of a theorem environment |
| box, solutions | `boxstyled beginbox boxmeasure`, the code of a kind of box; `solutionrecordgroup` |
| bibliography | `bibauthorsof bibnameone bibputface` |
| chess | `ckboardsize ckcastlemen ckcastleblack ckflipxy ckhintfile ckhintrank ckapplypromo` |
| music | `musicReadTime musicReadFraction musicReadKey musicDynLaneNext musicFlag` |
| circuit, diagram, map, qrcode | `ckresistorbody ckdiodebody`; `diagramSet diagramFind diagramTake` and the words of each drawing; `mapPickColor`; `qzrawadj` |
| usfm | `usfmc usfmcl usfmclown usfmchapmaybe usfmchapfirst` |

A missing `\keep` can be silent: an `\xrange` without it leaves the plot with the range the package starts with. In the
other direction, 151 macros have a second pair of braces round their whole body, mostly to keep their variables in, and
many can drop it.

**How it is kept.** `Scopes` holds one binding a name and an undo list for each open group. A macro call pushes a second
kind of mark on the same list, made at its first `\set`, so a macro that sets nothing costs nothing. The mark closes
when the macro's tokens are used up. Three cases need care:

- *A macro whose last act is a call.* Its source is dropped before the call so that endless recursion takes constant
  space, yet the macro called must still read its variables. The macro called then takes over the scope and does not
  open one. Nobody can tell: the caller has nothing left to read, and everything ends together. 20,000 calls one after
  another each read and set the first one's variable.
- *`\def bq {\begin{quote}}`* leaves a group open. The macro's mark then closes with that group.
- *`\def eq {\end{quote}}`* closes a group from inside a macro. The marks above the group close with it.

`\keep`, and any engine parameter, is entered under the innermost group mark, in place of the innermost mark.

## 5. How long a tree is kept

**What it is kept on.** A new class `Code` holds the tokens of a stored text (a macro's body, an environment's code, a
loop's body read from the document) and a table by the index of each opening brace: where its group ends, its tree as an
expression, and its value as text. The group is parsed the first time it is wanted. A **span** is a `Code`, a from and
an until, and the arguments in force. A command reads a span and not a copied list; so a loop inside a macro with
parameters keeps its trees too, where today its body is copied for every call.

`Code` also keeps where the `\else` and `\fi` of each `\if` are, so a branch not taken is jumped over and not read.

**Why it may be kept for ever.** A tree holds no value. It holds:

| In the tree | What it is at evaluation | So this may change freely |
|---|---|---|
| a name | a pointer to the variable's binding, of which there is one a name for the whole pass | the variable, its scope, `\def` over it |
| a parameter | its number among the arguments of the span | the argument, from call to call |
| a function's name | the binding first, and else the table of functions, looked up by a version number that `\let` raises | redefinition |
| `2em` | the number and the unit | the font |
| an operator | itself | |

| Event | What happens to trees |
|---|---|
| `\def f …` again | the old body's go with it |
| a language or category switch (`"` active in German) | nothing: tokens were settled when they were read, and an active character in an expression is the character |
| `\def` inside a macro whose parameters its body names | a new `Code` with the arguments put in, and a table of its own. It must never share the table of the body it was written in |
| `\scantokens`, a file, text from a string | fresh tokens, a fresh `Code` |
| the next pass | everything is read anew |

**Computed names.** texish has no `\csname`: a computed name is a key of a map, `m[k]`, so a name in a tree is always
one that was written.

**An argument.** A plain one is the caller's span: its value as text is found once a call site and kept there, and it is
evaluated each time the body names it. A macro may set a variable of the same name first, so that
`\def f v {\set t 3 \v}` with `\f{\t}` gives 3, as in TeX. One with `=` is evaluated at the call and does not have this
trouble. Passed on through several macros, a lone `{\x}` hands on the same argument, so no chain grows.

**Values in token lists.** The value of an `=` parameter is kept today in a variable that lives to the end of the pass,
one a call. With `=` in common use that would grow without end. A token that carries the variable itself,
`Held(variable, place)`, replaces it: the variable has no name, and goes when the token does. It is a variable and not a
bare value because a body may set it, as `\set\n{…}` does where `n=` is a parameter. A command that wants a name, such
as `\setbox`, is given one for it then. A variable in a stored formula is such a token too.

**Setting a parameter by its name.** `\set n …`, where the macro has a parameter `n`, sets the parameter, however it is
declared, and also the variable `n`, which the macros called afterwards read. A word taken out of a body knows its call
(`Position.call`), which is how `\set` finds the parameter. A plain argument has no variable until then
(`Span.variableFor`), and after the group in which it was set it is the argument again. What is stored for later, the body of a `\def`, a hook or
a drawing, has the parameters as they are when it is stored (`kept`).

**Rejected.** Trees kept on the brace token itself: a body made by `\def` inside a macro shares those tokens while its
contents differ. A cache by the text of the expression: it must build the text and hash it each time, which is work a
kept tree does not do.

## 6. Functions

**Any macro, and any command that gives a value, can be called as a function.** The arguments are evaluated first, from
the left, each once, whatever way the parameters are declared; the macro gets values. Options go by name,
`box(w, pad: 3pt)`. The number of arguments must fit.

A macro called in an expression runs with its output collected, as today in `\set`. Its value is the last value it gave,
if it wrote nothing else, and else the text or material it wrote. So `\def sq x= {\the{x * x}}` is a number, and a
sequence comes back whole. There is no `\return`: the last thing given is the value, and `\if` chooses it.

What it sets is its own and is gone afterwards, by the scope rule, so functions are clean without a rule for them. It
may still say `\global`, step a counter or draw a random number; `and`, `or` and `\if` evaluate only what they need, and
every other operand is evaluated once, from the left. What sets something on the page is not an error and gives its
text, as today.

A macro whose whole body is `\the{…}` is evaluated as a tree inside the tree that calls it, with no output to collect:
`px(v)` in `plot` costs a few nodes. A built-in function is written once, as avin code on values; its command form reads
its arguments and calls the same code.

Nesting is limited to 500, as today, for calls and for parentheses. The message names the macro.

## 7. Building it

**Shared with values.** `Token` and its `Position` stay as they are, and are what both use. `Content.Formula` (branch
`seq-math`) holds a token list; it, and the arguments of the command nodes in the later stages of VALUES-BRIEF.md,
become spans of a `Code`. A stored `\frac{…}` then has the same group, with the same places, as one in a macro's body.
An expression reads a material by its `text`. Changes to `evaluation.avin`, `expansion.avin` and `processor.avin`
collide, so **step 1 begins when the first stage of `seq-math` has landed**.

| Step | Content | Files | Suite |
|---|---|---|---|
| 1 | `Code` and spans in place of copied token lists; `Held` tokens in place of `give` | new `code.avin`; `token_source`, `arguments`, `expansion`, `primitives_control`, `primitives_environment` | no page changes; tests change only where they call what was replaced (`give`, a macro made by hand) |
| 2 | The tree: parser with places, evaluator, functions on values. `\calc` and coordinates use it; the string parser goes | new `expression.avin`, `expression_parser.avin`, `functions.avin`; `math_expr` and `Expression` go; `coordinates`, `connectors`, `named_places` | `math_expr` tests move to the tree |
| 3 | `\if`, `\while`, `\filter`, `\sortby`, `\transform` and all numbers take expressions; `\set x = {…}`, `\the{…}`, `x=`; calls, `[…]`, `in`, `given` | `primitives_*`, `quantities`, `typeset/arguments` | new tests; old forms still work |
| 4 | Convert packages/, tests, scripts/ and docs | no engine file | the same pages |
| 5 | Scopes: package loading at the outermost level; `\keep`, at first with nothing to do; loops without a scope; `\keep` into the macros that need it; then macro scopes | `scopes`, `processor`, `handler`, `typeset/handler`, `engine/parameters` | tests of leaking `\set` change, each named in the report |
| 6 | Remove `\calc`, the prefix commands and the old reading of conditions; make the condition strict | `primitives_arithmetic`, `tokenizer` | `given` where the strict rule asks for it |

**In step 3 old and new live side by side.** The engine sets unconverted packages at every step, and packages convert
one at a time. This holds during the work only and goes in step 6. Until then these are read as before:

- a condition or a body with an old command in front, `\> {\n} {2}`; with `and` or `or` after it, it is an error;
- a condition that is one command with its arguments, `\if {\isbold}`, `\if {\c}` with a plain parameter `c`: any value
  but an empty one, 0 and `false` holds. `\if {c}` without the backslash is an expression, and strict;
- an empty condition, which does not hold;
- the body of `\filter`, `\sortby` or `\transform` with a command in it that is no expression;
- an amount written TeX's way: `12pt plus 2pt`, `0.5\hsize`, `{\n pt}`, `-\gap`.

`x=`, `\set x = {…}` and `\the{…}` are new, and nothing but expressions.

**Until step 6, `\calc` and coordinates read a plain parameter as a part of the expression**, as they always have: its
argument is an expression of its own, so `\x * 2` with `1 + 2` is 6, where it was 5. An argument that is none by itself,
`+` in `\calc{7 \op 2}`, is put in as words, and the whole parsed for that call. Everywhere else the rule of section 2
holds from the first. `\calc` gives the bare number of a length.

**As built**, where the sections above leave it open:

- `given` is a word of the grammar. It is false for an empty text, sequence or map, an absence, a name that is not set
  and an entry of one; 0 and `false` are given.
- `x in xs` compares as `=` does. `not in` binds as `in` does.
- An item that is not there is an absence, also by a number of 0 or less; of an index such as 1.5 the whole part counts, as in `\nth`.
- A word that names nothing, and nearly names nothing, is left as a text where a number is wanted, so that the command
  says what it expects: `\vskip gap` gives `\vskip expects a dimension or glue`.
- A macro called as a function has a scope of its own already. Its mandatory parameters take the arguments in order,
  its options go only by name. In a clash of names a macro comes before a function of numbers, but not in `\calc`.
- An option in brackets is a value without a name; `\f[pad=3pt]` is an error that shows `pad:`.
- `linewidth` and `textwidth` are no names; the message points to `hsize`.
- A word that names a parameter keeps its value where a command takes the text of the body along, `\hbox{\the{gap + 1}}`,
  `\message{…}` and a `\def` inside of the macro: the word's place in the source carries the call. A `\x` there is
  replaced by its argument, as ever, so a plain parameter given `1 + 2` in `\hbox{\the{\x * 2}}` is put in as words,
  and that is 5; `x * 2` is the error it is elsewhere.
- A branch of an `\if` is text also in an expression: `\set a = {\if {given(gap)}\the{gap}\else 28\fi}`.
- `\setlength{\parindent}{0pt}` and its kin take the length itself for its name, as in LaTeX. A variable or a macro that is
  worth a name stands for that name. A counter goes by its word alone, and `\setcounter{\gap}{1}` is an error that says so.
- An argument that is an expression to be worked out again and again, as that of `\fnplot`, becomes a macro first:
  `\def plotfn {\the{\expr}}`, and `plotfn` is then its value for the `x` of the moment.
- A macro called in an expression, `f(x)`, runs in a group, and not only in a scope of its own: what it keeps, and a font
  it changes, end with the call. An expression gives a value and changes nothing.
- `\inplace\name` runs a macro without a scope, as the code of an environment is run; `\inplace{name}` has the name worked
  out, and does nothing where it has no meaning. The packages run every style and every `\…open` so. A style is there to
  set something for the element around it, `\def lemmastyle {\set theoremabove {12pt}}`, and without this every document
  that sets a variable in a style would need `\keep`, which would also reach further than the element. It is said where
  the macro is run and not where it is defined, so the objection of section 4 to a mark on the macro does not hold.
- What a primitive sets for the page is kept to the end of the group without `\keep`: the box of `\setbox`, points and the
  names of the parts of a picture, a picture read from a file, and the number that a `\label` is to take.
- A macro ends when the command that is its last has been run, which may still ask for what the macro has set.
- A package's code is run with every open scope set aside. Its font, color and language stand at the outermost level too.
- `\filter`, `\transform`, `\sortby`, `\sortwords` and `\sortedgroups` have turns without a scope, as `\for` has.
- `p.x` is for maps; the parts of a point are `xof(p)` and `yof(p)`.

**A name in a coordinate is a text**, since it may be put together, `(n\i.right)`; the angle and distance after it, as in
`(a.below 20)`, are read from that text each time.

**In parallel.** 1 → 2 → 3 follow one another. 5 needs only 1, and can go beside 2 and 3. Step 4 splits into packages by
size: music; railroad with circuit; plot, diagram and timing; the codes (qrcode, datamatrix, barcode, isbn) with chess;
bibliography, document, book and the rest; and one part for tests and scripts.

**A tool converts.** A trial of 100 lines of Python, on the 1,628 `\calc`, 1,087 `\if` and 8 `\while` of packages/
outside comments, put all but 8 into the new form by itself, in 14% fewer characters. What it wrote has been read in
samples and not run, there being no engine for it yet. The 8 use a parameter called `\last`, `\title` or `\start` like
the command of that name, which knowing the macro's parameters settles. The tool, `tools/convert-expressions.py`:

- turns `\calc` in `\set` into `\set x = {…}`, in a number's place into the bare expression, elsewhere into `\the{…}`;
  pairs of coordinates with a sum in them into `(x, y)`;
- marks a parameter `=` where it is only used in sums, and lists those used both ways for a person;
- writes `given(x)` for a lone name in a condition where the package only ever puts text in it, and lists the doubtful
  ones. About 150 conditions are a lone name, field or call.

It does not merge nested `\if`s or shorten sums (line 2 of the table above). Those are done by hand afterwards, package
by package.

**How a wrong conversion shows.**

1. The new form does not parse, or names something that is not set: an error with its place.
2. A scratch build evaluates both forms of every converted condition and sum, and stops where they differ. The tool
   writes the pairs. This is stronger than comparing pages, since a wrong condition need not show on one.
3. `same.zsh <worktree>` over the demos; every PDF must be the same. (`document-demo` fails until JPEG images are in.)
   It compares packages under one program, so for engine steps it is run with the new program against the old one's
   output.
4. The demos reach 834 of the 1,087 conditions and 1,455 of the 1,628 sums. The rest are listed by the scratch build,
   and each is either reached by a package test or read by a person.

**One change may show in documents**: a sum with a length in it is a length, so `\the{2in + 1pt}` prints `145pt` where
`\calc` printed `145`. Where the bare number is wanted it is `x / 1pt`.

**Tests to write first**: precedence in pairs, every message above with its column, a tree used from two calls with
different arguments, a redefined function, `em` in two sizes, a tail call that reads its caller's variable
twenty thousand times over, `\begin` and `\end` in separate macros. With step 5, `\use` in a group: today what the
package defines is gone after the group, and a second `\use` does not load it again.

## 8. Room for private names, records and sorting

Not in this item. They fit without changing a tree or a scope:

- **Private names** would be settled when a name is parsed. A tree holds a binding, not a spelling, so a package's
  `grid` can point to a binding of its own while the document's `grid` points to another; `Code` knows the package it
  was read in. Bodies would still read their caller's variables, among the names they share. `package.name` is free: the
  dot is already the field of a map.
- **Records** are maps with fixed fields. `p.x` and `p["x"]` read them already. Changing a field is `\mapset`, which
  obeys the scope rules like any assignment.
- **Rows of a data file** are such maps, and `rows[2].name` and `row.name` read them.
- **One `\sort`** with `by:name`, `order:descending`, a key or a comparison: as a command its options are read by it, so
  `by:` may take a bare field name, and `->` is free for an expression with bound items, `a, b -> a.age < b.age`. Called
  as a function, `sort(xs, by: name)`, the word would be a variable by the rule of section 1, so there the field is a
  text, `by: "name"`.

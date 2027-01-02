# The language

How a document has variables and macros of its own, how it computes, decides and repeats, and how it reads data. All the
commands for this, one by one, are on [the page of values](values.md).

A command is a backslash and letters, and small and large letters are different. What it takes stands after it in braces, and its [options](#options) in
brackets before that: `\hbox[to=100pt]{…}`.

## Two rules

1. **Braces hold text, unless something says "expression".** These say it:
   an `=` before the braces (`\set x = {…}`), the parameter `x: value` of a macro, `\the{…}`, and every place that can only
   take a condition or a number (`\if {…}`, `\while {…}`, `[to=…]`, `\vspace{…}`, the coordinates of a point).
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

A variable is printed by its name, `\title`, and its name ends where the letters do: `\title{}s` puts an s after it. A
variable's name may have `_` between its letters, where it stays without a backslash: `\set unit_price {5}` is printed by
`\the{unit_price}`, and `\row.unit_price` is a field of a map. In a formula a `_` after a command begins a subscript. It has no
digits, for `\a2` is `\a` and a 2: `\set a2 {5}` is an error. A field of a map, a counter and a box may have them after the
first letter: `\row.q2`, `\value{c2}`, `\box a2`.

A number that is written in braces is printed as it is written, `\set n {007}`, `{1.50}`, `{4e4}`, and counts as the number it
is: `\the{n + 1}` is 8. `\set n = {007}` computes it, and prints 7. A number above 9007199254740991 is a text, `{5e16}`. A length
is printed in points, `\set w {2cm}` as 56.69291pt.

A variable may have any name, but a name that is something else does nothing as a variable. `\set margin {1in}` is an option of
`\geometry`, `\set color {red}` the name of a command, and `\set parindnet {0pt}` a slip: where nothing uses the variable there is a
warning at its place. The name of a sign, as `sum`, is the variable from then on, in formulas too, and a formula that has it is warned of. A
setting of a package stands after its `\usepackage`; one that is written before it is lost where the package sets it too, with a warning.

A setting of texish itself takes one kind of value, and anything else is an error where it is set: a word for a length, or
a color that there is not. Some hold what is run at their place, as `headline`, and are defined, `\renewcommand{\headline}{…}`;
[the list of settings](commands.md#settings) has them apart. A variable of your own takes everything.

## Options

An option is written in brackets before the arguments, `name=value`, and a comma parts it from the next:

```texish
\hbox[to=100pt]{Ash\hfil Birch}
\vrule[width=40pt, height=1pt]
\picture[width=60pt, height=20pt]{\rect[radius=4]{2 2 50 16}}
```

- A comma parts two options where the name of one comes after it, and is a part of the text else: `[title=Bells, and how they ring]`. A comma in braces, in parentheses, in brackets
  or in a formula parts nothing. Braces around a whole value are no part of it, and hold what would be misread.
- An option that is a number or a length takes a calculation, `[to=hsize / 2 - 6pt]`.
- **A switch** is `true` or `false`, and its name alone is `true`: `\geometry{landscape}` and `\geometry{landscape=true}` are the same.
- `\geometry` and `\hypersetup`, which take nothing else, have their options in braces. A typeface has them after its name, `\setmainfont{EB Garamond}[Numbers=OldStyle]`.
- One that the command does not have is an error, and so is one that is given twice:

```texish error
\hbox[too=100pt]{Ash}
```

```text
\hbox: unknown option 'too' (it takes to, spread, within, order, reported, inmargins); did you mean to? (line 1, column 7):
\hbox[too=100pt]{Ash}
```

## Conditions

```texish
\set n = {3} \set title {Psalms} \set xs {\seq{1 3 5}}
\if {n > 2 and n < 5}a few\else many\fi
\if {2 < n < 5}the same\fi
\if {title = "Psalms" or not given(title)}yes\fi
\if {n in xs}an item of a list, a key of a map, or a piece of a text\fi
\if {n not in xs}none\fi
```

Equality is one `=`. A condition is `true` or `false`, or a number, of which 0 is false. A text is neither, and an
error: `given(title)` asks whether there is one. `given` is also the only way to name a variable that may not be set.

A space or the end of the line after `\else` sets nothing. The branches of an `\if` are text, also in an expression, so a value in one is written with `\the`:

```text
\set a = {\if {given(gap)}\the{gap}\else 28\fi}   // with a bare gap, a would be the word "gap"
```

## Numbers and lengths

`+ - * / % ^` and parentheses, as anywhere; `%` is the remainder. `*` is always written: `2 * n`, not `2n`. Units are
`pt pc in cm mm em ex`. A length and a number make a length: `\the{2in + 1pt}` is `145pt`, and `(2in + 1pt) / 1pt` the
bare 145. A number is printed with all its digits, `\the{1 / 10000}` as 0.0001.

```texish
\set gap = {12pt} \set edge = {4pt} \set n = {2} \set x = {20} \set y = {15}
\hbox[to=hsize / 2 - gap]{half a line\hfil less a gap}
\vspace{n * 6pt}
\picture[width=100pt + 2 * edge, height=40pt]{
  \line{(x - 8, y) (x + 8, y)}                    // points in parentheses
  \line{x y {x + 8} y}                            // or bare numbers: a sum with spaces in it stands in braces
}
```

A length that stretches is no expression: `\set skip {12pt plus 2pt}` keeps one, and `\vspace{{n * 6pt} plus 2pt}` takes
one. Wherever one is read, each of its three parts may be a calculation in braces of its own,
`\hspace{{2 * gap} plus {gap / 2} minus {gap / 4}}`. `plus` comes before `minus`, and each stands there once. In a calculation, and where
only a length fits, as in `\kern{parskip}`, it is its natural size.

Without braces only the first length is read: `\kern 3 * 6pt` is a kern of 3pt and the text `* 6pt`, `\kern{3 * 6pt}` one of
18pt. A number straight before a macro or a variable that holds a length is a factor of it, as in LaTeX: `\hspace{0.5\gap}`,
`\kern 2\gap`.

Numbers are binary fractions, so a quotient that looks like a half may be just below it: `\the{round(7.5in / 1mm)}` is 190,
though 7.5in are 190.5mm.

The parameters of the page and the paragraph (`hsize`, `parindent`, `leftskip`, …) and the settings `fboxsep`, `fboxrule`,
`cancelrule`, `tabskip` and `outlinedepth` have their usual values before a document sets them, so `\kern{2 * fboxsep}` always
works.

| Functions | |
|---|---|
| `min` `max` `abs` `sign` | of any number of arguments the first two; `sign` is -1, 0 or 1 |
| `floor` `ceil` `trunc` `round(x)` `round(x, 2)` | down, up, toward 0, to the nearest, to so many places |
| `mod(a, b)` | the remainder, as `%` |
| `sqrt` `cbrt` `pow(x, y)` `hypot(x, y)` | roots and powers |
| `exp` `ln` `log` `log2` `logb(b, x)` | `log` is to the base 10 |
| `sin` `cos` `tan` `asin` `acos` `atan` `atan2(y, x)` | in radians; `sind`, `cosd`, `tand`, `asind`, `acosd`, `atand` and `atan2d` in degrees, and `deg` and `rad` turn one into the other |
| `sinh` `cosh` `tanh` | |
| `bitand` `bitor` `bitxor` `bitnot` `shl` `shr` | of the bits of whole numbers |
| `cat("a", b)` `size(xs)` `given(x)` `attempt(…)` | texts joined, a count, whether there is something, and [a calculation that may fail](#calculations-without-a-result) |

The constants are `pi` and `tau`, `true`, `false` and `none`. Every command that gives a value is a function too: `nth(xs, 2)`, `head(xs)`,
`wd("box")`, `pfoot(p, "0 0 10 10")`, `ref("bells")`. Its options go by their names, with a colon, `numeral(15, in: "hebrew")`, for `=` compares.

Such a command may also stand in an expression as it does in the text, with its options: `\set n = {\numeral[in=hebrew]{15}}`. So may
a macro. It is the only form for those with an argument that is no value: `\filter` and its kin, and `\pathlength` and the
other commands that take a path.

## Lists and maps

```texish
\set xs {\seq{3 1 2}}
\set days {\map{1 31 2 28 3 31}}
\the{xs[1]}                        // 3: items are counted from 1
\the{days[2]}                      // 28: the entry with the key 2
\if {days[13] = none}no such month\fi
\set row {\map{name Ash beats 4}}
\the{row.name}                     // Ash: the entry "name" of a map

\filter\x{xs}{x > 1}               // 3, 2
\transform\x{xs}{x * x}            // 9, 1, 4
\sort[by=-_]{\xs}                // 3, 2, 1: by what each item gives, which is the _ in it
\sort[by=x -> x * x]{\xs}        // 1, 2, 3: the same with a name, which an item needs that is written twice
\filter{xs}{_ > 1}                 // 3, 2: \filter and \transform have it too, where they give no name
\for\i{\range{1}{4}}{\the{i * i} } // 1 4 9 16

\set many = {\filter\x{xs}{x > 1}}  // a command that gives a list may stand in an expression
\the{size(\filter\x{xs}{x > 1})}   // 2
```

A command that gives a value prints it where it stands in the text, `\contains{\xs}{3}` and `\padd{1 2}{3 4}` as well. One that gives a
list or a map keeps it and prints nothing; `\join{…}{, }` prints one, or a loop.

`\for`, `\filter`, `\transform`, `\sort`, `\groupby`, `\tablerows` and the other commands that go through items take one word that
names a list or a map, `{xs}` or `{row.parts}`, for that list, as `{\xs}` is. So do the functions of lists and maps, `\nth{xs}{2}`
and `\join{rows.name}{, }`, which takes a column. Any other word is a text, and `\nth{word}{2}` is its second letter. One that is
nearly the name of a list is warned of, `cots is a text here, since no list has that name; did you mean costs?`, and in braces
of its own, `{{cots}}`, it is not.

With its backslash a name has to be there, wherever a value is read. `\MakeUppercase{\cots}`, `\set x {\cots}`, `\for\c{\cots}{…}` and
`\total{\cots}` are errors, `'cots' is not set; did you mean costs?`,
and so are `\join{\row.prts}{, }` and an item of a list that is not set. A list that is set and empty, and an argument that is, have no
items.

Spaces part the items of a list, and nothing else does. `\for\x{1,2,3}{…}` has one turn, with a warning, for a comma is a part of the
item it stands in; so does `\for\x{1..3}{…}`. Write `{1 2 3}` or `{\range{1}{3}}`. An item that is to have a comma stands in braces.

A key written after a point has to be there: `row.nme` is an error, `'row.nme' is not set; did you mean row.name?`.
`given(row.name)` asks for it, and so does `row.name = none`. A key in brackets may be missing, `row["name"]`, and is `none`
then. The same holds on the page, `\row.nme`, at any depth, `\row.price.net`. The value of a counter that has not been declared is an error too.

Whole numbers are exact up to 9007199254740991. A result beyond that is an error, and never a wrong number.

## Rows of a table from a loop

A loop, an `\if` and a macro may make the rows of a table, with `&`, `\\` and `\hline` in them, and also the cells of one
row. So they may in an `align`, a `cases` and a matrix:

```texish
\set costs {\seq{{\map{key Boat value 12.5}} {\map{key Rope value 3.25}}}}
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
itself holds in that cell alone, and so does what its column sets in `>{…}` or `<{…}`. A loop without items makes no row.

So it is in every kind of column, also in one that is a formula or has a font of its own:

```texish
\tabular{>{$}l<{$} *{4}{>{$}r<{$}}}{
  n \for\n{1 2 3 4}{& \n} \\
  n^2 \for\n{1 2 3 4}{& \the{n ^ 2}} \\
}
```

A list may stand in a variable as it is written. Its items in braces stay items, wherever the variable is used as a list:

```texish
\set pairs {{1 2} {3 4}}
\for\p{\pairs}{(\p) }                                // twice: (1 2) and (3 4)
```

An item is printed as it is written, a number too, and a length whose unit is no size of the font. In an expression it
is that number or length:

```texish
\for\x{007 1.50 4e4 2cm}{[\x] }                       // [007] [1.50] [4e4] [2cm]
\for\x{007 1.50 4e4}{\the{x + 1} }                    // 8 2.5 40001
```

## Data from a file

```text
\readdata[as=…, header=true, types={…}]{file}
readdata("file", as: "…", header: true, types: "…")
```

Gives what a file of data holds, as a value to keep in a variable. The ending of the file says how it is written:

| Ending | Gives | Its values |
|---|---|---|
| `.csv` `.tsv` | a sequence of maps, one for each row, by the names in the first row | texts |
| `.json` | what the file holds | numbers, texts, truth values, sequences and maps; `null` is `none` |
| `.jsonl` | a sequence of what the lines hold, each a value of JSON | as in JSON |
| `.sift` | a sequence of maps, one for each record | as each is written: numbers, texts, truth values, [dates](#dates), sequences and maps; `null` is `none` |

- **`as`** says how a file with another ending is written: `csv`, `tsv`, `json`, `jsonl` or `sift`.
- **`header`** is `false` for a CSV or TSV file whose first row is one like the others. Each row is then a sequence, `r[1]`.
- **`types`** says what the fields of some names have to be: `number`, `text`, `truth`, which is `true` or `false`, or `date`, a day such as
  `2027-05-04`. See below.

`files:stations` is a file that [the manifest of a project names](projects.md#files-in-the-document), such as one from the web.

`stations.csv` is the file of the examples after it. `\datarows{names}{fields}` makes such rows of what is written in the document.

```text
name,line,opened,sold,Unit price
Harbor,Coast,1994,310.5,4.50
Lighthouse,Coast,2001,122,4.50
Summit,Hill,1988,87.25,6.00
Quarry,Hill,2010,45,6.00
```

```texish
\usepackage{document}
\set stations = {readdata("stations.csv")}
\set readings {\datarows{temperature kiloohms}{-20 96.36  -10 55.05  0 32.55}}

\datatable{stations}                          // a table of all of it, a command of `document`

\datatable[columns=name sold, headings=Station {Sold a day}, places=sold 2]{stations}

\datatable[long]{readdata("stations.csv")}    // over as many pages as it needs

\the{stations[1].name}                        // a field of a row
\the{total(stations.sold)}                    // a column is a sequence: total, maximum, size, a loop
\the{total(stations["Unit price"])}           // a name with a space
\set coast {\filter\s{\stations}{s.line = "Coast"}}
\for\s{\sort[by=sold, order=descending]{\coast}}{\s.name, \s.sold }
\for\g{\groupby[by=line]{\stations}}{\g.key: \total[by=sold]{\g.items}. }
```

In a `\plot` the options of a series name the columns, and a loop draws one series for each value of a column:

```texish
\usepackage{plot}
\set stations = {readdata("stations.csv")}
\plot{\bars[x=name, y=sold]{\stations}}

\vspace{12pt}
\plot{
  \for\l{Coast Hill}{\points[\l, x=opened, y=sold]{\filter\s{\stations}{s.line = l}}}
}
```

A table with a layout of its own is a `tabular` or a `longtable` in which [`\tablerows`](tables.md#rows-from-a-list) sets a row for each item:

```texish
\set stations = {readdata("stations.csv")}
\begin{tabular}{l S}
\toprule Station & Sold \\ \midrule
\tablerows\s{\stations}{\s.name & \fixed{\s.sold}{1}}
\bottomrule
\end{tabular}
```

Nothing is guessed in a CSV file. A field is the characters that stand there, so `4.50` and `04101` are printed as they are written. A
text of digits counts as a number in a sum, a comparison, a sort and a plot. `isnumber(x)` tells a number, or a text that writes one,
from the rest. An empty field is an empty text: `given(s.note)` asks for one, and `total` refuses it, so that a number that is
missing is not taken for 0.

What a file holds is never read as source, so `&`, `%`, `$` and `\` in it are printed.

`tides.json` has a list of maps, which are rows as those of a table are:

```text
[
  {"port": "Harbor", "high": 4.1, "low": 0.6, "note": null, "gauge": 104300270013960125},
  {"port": "Point", "high": 3.7, "low": 0.9, "note": "from the pier", "gauge": 104300270013960126}
]
```

```texish
\set tides {\readdata{tides.json}}
\for\t{\tides}{\t.port: \the{t.high - t.low}\if {given(t.note)} (\t.note)\fi. }

The gauge at \the{tides[1].port} is \the{tides[1].gauge}.
```

A whole number beyond 9007199254740992, as that of a gauge here, is a text of its digits, for a number of texish would round it.
Two fields of one name in a map are an error, as two columns of one name are.

`types` asks that a column hold what you expect, and turns its fields into that. It is a list in braces of names of fields, each with
its type, parted by commas:

```texish
\set stations {\readdata[types={sold=number, Unit price=number}]{stations.csv}}
\the{stations[1]["Unit price"]}                // 4.5, a number, and no more the text 4.50
```

With `date` the fields are [dates](#dates), and otherwise no text is taken for one.

A field that does not fit is an error at its line in the file. An empty field, and a `null`, is as without a type. With `header=false`
the columns go by their numbers, `types={2=number}`.

```texish error
\set stations = {readdata("stations.csv", types: "line=number")}
```

The message:

```text
stations.csv: \readdata: 'line' is "Coast", not a number such as 412.5 (line 2, column 1):
```

A file of [SIFT](https://github.com/avin-lang/sift) says itself what its values are, so `types` is an error for it. A record names
its fields, and one after it has the same ones without their names:

```text
name: "Ann Lee" joined: 2019-04-01 paid: 12.50d member: true
"Ben Ode" 2008-09-15 9.00d false
```

```texish
\for\m{\readdata{fees.sift}}{\m.name: \format{\m.joined}{D MMM YYYY}, \m.paid. }
```

This gives "Ann Lee: 1 Apr 2019, 12.50. Ben Ode: 15 Sep 2008, 9.00." An exact decimal such as `12.50d` is a text of its digits, which
keeps the last zero and counts as a number. What a document has no values for, a time, a length of time or bytes, is the text that
it is written as, and a tag before a value is passed over.

## Dates

A date is a value of its own. `date("2027-05-04")` makes one in an expression, `types={opened=date}` makes them of the fields of
[a file of data](#data-from-a-file), and `today` is the day the document is set. A day is written `YYYY-MM-DD` there and in no
other way, for `04/05/2027` is two different days, and it has to be one of the calendar.

```texish
\set members {\readdata[types={joined=date}]{members.csv}}
\set first {\minimum[by=joined]{\members}}
\first.name\ joined on \format{\first.joined}{D MMMM YYYY}, \the{today.year - first.joined.year} years ago.
\set d = {date("2027-05-04")}
\the{d + 30}, \the{d - 1}, \the{date("2027-12-25") - d} days                // 2027-06-03, 2027-05-03, 235 days
\if {d < date("2027-06-01") and d.weekday <= 5}a working day of spring\fi
```

| Written | What it is |
|---|---|
| `d.year` `d.month` `d.day` `d.weekday` | numbers; the days of a week are counted from Monday, 1, to Sunday, 7 |
| `d + 30` `d - 30` | the date so many days on or back, a whole number of them |
| `f - d` | the number of days from `d` to `f`, below 0 where `f` is the earlier |
| `d < f` `d <= f` `d = f` | which of two dates is earlier, and whether they are the same day; `=` is so of a text such as `2027-05-04` too |
| `\format{\d}{D MMMM YYYY}` `format(d, "D MMMM YYYY")` | the date by a pattern: 4 May 2027 |
| `date(today)` | a date without the words that it shows as |
| `isdate(d)` `\isdate{\d}` | whether it is a date, and not a text that is written as one |

By itself a date is written `2027-05-04`. In a pattern a run of one letter is a part of the date, and every sign that is no letter
from A to Z stands for itself. Words stand between bars, `D |of| MMMM`, and two bars are one.

| Pattern | Writes 4 May 2027 as |
|---|---|
| `D` `DD` | 4, 04 |
| `M` `MM` `MMM` `MMMM` | 5, 05, May, May; in August 8, 08, Aug, August |
| `Y` `YY` `YYYY` | 2027, 27, 2027; the year 987 is 987, 87, 0987 |
| `WWW` `WWWW` | Tue, Tuesday |

The names are English. In a text of another language a pattern with a name in it gives `2027-05-04`, with a warning; one of numbers,
`D.M.YYYY`, is written in every language.

`\sort`, `\minimum`, `\maximum` and `\groupby` take dates, by the day. An empty field is no date, `given(r.opened)`. Any
other calculation is an error, and so is a day that the calendar does not have:

```texish error
\the{date("2027-02-30")}
```

```text
date: there is no day 2027-02-30 (line 1, column 11):
\the{date("2027-02-30")}
```

`date(…)` with its parentheses is always this function; a macro or a variable of yours called `date` is beside it.

### Today

`\today` in the text is the day the document is set. In English it is "December 26, 2026", and "26 December 2026" where the language
is `en-gb` or that of another country with the day first. Chinese and Japanese have 2026年12月26日, and Korean 2026년 12월 26일. The engine
does not know the months of other languages: `\foreignlanguage{fr}{\today}` is 2026-12-26, with a warning. In an expression `today` is that
date, and `\set d = {today}` keeps it. A macro can write it in another way:

```texish
\today                                     // December 26, 2026
\format{\today}{D.M.YYYY}                  // 26.12.2026
\the{date("2099-12-31") - today}           // the days until then
\if {today.weekday > 5}the weekend\fi

\set mois {janvier février mars avril mai juin juillet août septembre octobre novembre décembre}
\newcommand{\ledate}[d: value]{\the{d.day} \the{nth(words(mois), d.month)} \the{d.year}}
\ledate{today}                             // 26 décembre 2026
```

A part that a day does not have is an error. A macro, a variable or an option of yours that is called `today` goes before the
command. `texish --date 2027-05-04` or the `date` of a [project](projects.md) fixes the day, and with it all that is calculated from
it, so that a finished document is the same every time.

## Macros

`\newcommand{\name}[…]{…}` makes a command. The brackets have what it takes, and in the last braces `\name` is what the call gives for `name`:

```texish
\newcommand{\TheBell}{The bell}                                  // takes nothing
\newcommand{\bell}[color=navy, name]{\textcolor{\color}{\name}}  // an option, and an argument
\TheBell{} \bell{Ash} and \bell[color=firebrick]{Birch}
```

LaTeX's own form, with a number in the brackets and `#1` in the body, works too: see [parameters by numbers](#parameters-by-numbers). With names there may be any number of
options, and a call says which it means.

What stands in the brackets, parted by commas:

| Written | What the command takes |
|---|---|
| `name` | an argument: a text, in braces |
| `color=navy` | an option, and what it is where a call does not give it; with `short=` it is then empty |
| `loud=false` | a switch: `\shout[loud]{…}` turns it on. The body asks for it with `\if {loud}` |
| `loud: switch = rings` | a switch that is what the setting `rings` says where a call does not give it |
| `beats: value` | an argument that is an expression, worked out at the call |
| `pad: value = 3pt` | an option that is one |
| `at place=middle` | an option that a call names `at` and the body `\place` |
| `code: verbatim` | an argument that is read [as it is written](#text-as-it-is-written) |
| `site: address` | the same, but the commands in it are carried out |
| `*`, before the others | a star may stand after the command: `\star` is 1 with it, and 0 without |

A comma may stand after the last. A default with a comma in it stands in braces, `sep={, }`. A name has letters, and `_` between them.

**In a call** the arguments stand in braces, in their order. The options stand in brackets before the first of them, or at the place where the definition has them. The first option may be given without its
name:

```texish
\newcommand{\recipe}[serves=4, time=30, name, quick=false]{\textbf{\name}\if {quick} (quick)\fi, for \serves, \time{} minutes. }
\recipe{Bread}
\recipe[serves=8, time=20]{Bread}
\recipe[8]{Bread}
\recipe[8]{Bread}[quick]
```

- A name before an `=` that is no option is an error at its place, wherever it stands: `\recipe: unknown option 'serve' (it takes serves, time, quick); did you mean serves?`
- A text for the first option that begins so stands in braces, `\recipe[{x = 3}]{Bread}`, or has the name of the option before it, `\recipe[serves={x = 3}]{Bread}`. A formula needs none, `[$x = 3$]`, nor does what is no name before the
  sign, `[4 = 2 + 2]`, `[https://example.org/?q=1]`.
- An option that the macro gives to another command in its brackets passes on options, `\newcommand{\photo}[options=, file]{\includegraphics[\options]{\file}}`: `\photo[width=3cm]{ash.jpg}`. So do one that goes there through another macro, `\show{\options}{\file}`, one
  without a name, `[2][]`, and one that is all the macro takes, `[options=]`: what is in the brackets of `\item` is its label, `\item[x = 3]`.
- After the last argument a bracket belongs to the command only straight after the brace, so in `\bell{Ash} [sic]` it is text.
- Where an argument is wanted and the command has no option, a `[` is an error; a bracket itself is written `{[}`.
- An argument has no name in a call and cannot be left out. In `\oven{425}, and`, where `\oven` takes two, the second is the comma, and there is a warning of that, as there is for `\textcolor{red}, hot`. An empty argument is written `{}`.
- An argument without braces is one word, one command or one formula: `\underline $x + y$` is `\underline{$x + y$}`.

**A parameter with `value`** takes an expression, and is the number, the length or the list that it gives. Without `value` a parameter is a text, and nothing can be computed with `n + 1`:

```texish
\set n = {3} \set gap = {6pt}
\newcommand{\sq}[x: value]{\the{x * x}}
\sq{n + 1}                         // 16
\the{sq(n + 1) / 2}                // 8: the same macro, called as a function

\newcommand{\room}[pad: value = 3pt, w: value]{\the{w - 2 * pad}}
\room[pad=2 * gap]{hsize}
\the{room(hsize, pad: 2 * gap)}    // in an expression an option has a colon, for = compares
```

A text for it stands in quotes, `\f{"red"}`. Where the default is a word in quotes, `width: value = "auto"`, that word may be written in a call as it is, `width=auto`. A macro called as a
function gives the value it ends with, or else the text it writes. What it sets is gone when it returns, also what it sets with `\keep`.

### New, renewed and provided

**`\newcommand` refuses a name that has a meaning**, so that nothing is replaced unawares: a command of texish, a sign of a formula, an accent such as `\b`, a macro, a
variable. `\renewcommand` replaces one, and refuses a name that has none. `\providecommand` defines a command only where there is none:

```texish
\renewcommand{\headline}{\hbox[to=hsize]{The Harbor Bell\hfil\thepage}}
\providecommand{\shout}[words]{\words!}
\shout{Four beats}
```

- `\headline` and the other [macros that texish runs](commands.md#settings-that-are-macros) have their name before you define them, so they are replaced.
- The same definition once more is no error, as in a loop.
- What a macro defines for itself ends with it, so there only the names count that the same call has defined, and those of texish. With `\keep` or `\global` before it, those outside count too.
- There is no `\newcommand*`. An argument may always have a blank line in it.

### Parameters by numbers

A number in the brackets makes a definition as LaTeX has it: so many parameters, `#1` to `#9`, all of them texts. If a second pair of brackets follows, the first is an option:

```texish
\newcommand{\greet}[2][Ann]{#1 greets #2}
\greet{Eve}, \greet[Bob]{Eve}
```

In such a body `##` is a `#`, and `#` with six hexadecimal digits is a color, `\textcolor{#14213d}{#1}`. In every other body `#` is a character, but a single digit after it is an
error, since `[1]` was forgotten; `\#1` is the text.

### Parameters in the body

In a body `\name` is the parameter `name`, whatever else has that name, so a new command of texish breaks no macro. Where the body needs the command, the option gets two names, that for the
call and that for the body:

```texish
\newcommand{\spot}[at place=0 0, color ink=black, words]{\at{\place}{\color{\ink}\words}}
\picture[width=80pt, height=60pt]{\spot[at=30 40, color=red]{here}}
```

In an expression it is the second as well, `{size(place)}`. With one name, `[color=black]`, the body `{\color{\color}…}` would
give the option to itself, and there is a warning of that.

A parameter is a variable of the call, which begins with the argument. The macro may set it by its name, and from then on
`n` and `\n` are the new value; the caller's own variables stay as they are:

```texish
\newcommand{\countdown}[n: value]{\while {n > 0} {\n\set n = {n - 1}}}
\countdown{3}                                         // 321
```

It is the same for a parameter that is a text and for an option. The setting ends as any other does, with the macro or with a
group in it. For a text, `\set\name {…}` sets the variable whose name was given: `\store{total}` with
`\newcommand{\store}[name]{\keep\set\name {5}}` sets `total`. `\newcommand{\name}{…}` defines a command by it in the same way.

### A macro that defines commands

A macro can define a command whose name, parameters and body it is given. The name is given with its backslash or without.
`\keep` lets the command stay when the macro has ended:

```texish
\newcommand{\newsign}[name, params=, body]{\keep\newcommand{\name}[\params]{\fbox{\body}}}
\newsign{\berth}[number, side=left]{Berth \number, \side}
\berth{12} \berth[side=right]{7}
```

What is wrong in the parameters or in the body is shown where the document has them. The parameters of several commands may also be
kept in a variable or in a macro that takes nothing, alone or among others: after `\set looks {ink=navy, size=12pt}`, or
`\newcommand{\looks}{ink=navy, size=12pt}`, there is `\newcommand{\sign}[\looks, words]{…}`.

### Text as it is written

`code: verbatim` is an argument that is read as it is written: no command in it is run, and `//`, `%` and `#` are themselves. `address: address` is the same, but the commands in it are carried out, and the text may
come from another macro too. It is for addresses and data:

```texish
\newcommand{\folder}{tides}
\newcommand{\show}[address: address]{\texttt{\address}}
\show{https://example.com/\folder/%20#noon}

\newcommand{\source}[text: verbatim]{\texttt{\text}}
\source{\section{Beats} // 5%}
```

A macro that reads such a text can say what is wrong with it, [as below](#what-the-messages-mean).

## Calculations without a result

A division by zero is an error, as is `%` or `mod` by 0, and so is a calculation that comes to no finite number. Where the numbers are not known beforehand, `attempt(…)` gives
what is in its parentheses, and nothing, which is `none`, where a calculation in it has no result: a division by zero, or
a value that is no finite number, as `ln(0)` and `sqrt(-1)`. This may be deep in a macro that it calls.

```texish
\for\x{0 1 2}{\set y = {attempt(1 / x)}\if {given(y)}\y\else nothing\fi{} }
```

Any other mistake, a name that is not set or a text where a number is needed, is reported in an attempt as anywhere.

## How long a setting holds

A macro is a scope of its own: what it sets and defines is gone when it ends. So is a group, `{…}`, a box, a formula and
an environment. A loop is none, and neither is a branch of an `\if`:

```texish
\set xs {\seq{3 1 2}}
\set i = {1}
\while {i <= 3} {\the{i} \set i = {i + 1}}         // 1 2 3
\set total = {0}
\for\x{\xs}{\set total = {total + x}}              // total is the sum afterwards; \x is what it was before
```

A macro reads the variables that the macro which calls it has set, and changes none of them. The parameters of that one it does not see: give it them as
arguments. To hand something back, give a value:

```texish
\newcommand{\tax}[price: value]{\set rate = {0.2}\the{price * rate}}    // rate is the macro's own
\set due = {tax(50)}\due
```

| Written | Holds until |
|---|---|
| `\set x …` | the end of the macro or group it stands in |
| `\keep\set x …` | the end of the innermost group, past all macros |
| `\global\set x …` | the end of the document |

Before anything that is no assignment, as `\global\bfseries` or `\keep a`, the two are an error.

`\keep` is for a macro that is there to set something, and stands before `\newcommand` and the two like it, `\let`, `\addto` and `\mapset` too:

```texish
\newcommand{\exam}{\keep\set boxfill {lightyellow}\keep\newcommand{\boxstyle}{\small}}
```

Fonts, colors, the language and the parameters of the page (`parindent`, `leftskip`, `baselineskip`, …) need no `\keep`:
they last to the end of the group, also when a macro sets them. So do the boxes of `\setbox` and the names of points.
Counters are in no scope. What a package defines holds everywhere, wherever `\usepackage` stands.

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
| `\if {n > 2}yes` | `\if without a matching \fi`, at the `\if` |
| `yes\fi` | `\fi without a matching \if`; the same of `\else` |
| `\the{stations.sould}` | `stations has no column 'sould'; there are name, line, opened, sold, Unit price` |
| `\set x = 5` | `what is computed stands in braces: \set x = {5}; …` |
| `\the{2n}` | `expected an operator before 'n'; 2 times n is written 2 * n` |
| `\if {\m{c} d = "c d"}` | `expected an operator before 'd'; a text that is put together stands in quotes, "\m{c} d"` |
| `\the{\m{1}cm}` | `expected an operator before 'cm'; a length is written \m{1} * 1cm`; where a length is wanted, `\hspace{\m{1}cm}` is one |
| `\set w {0.5\hsize}` | `0.5\hsize is not computed in a text; \set w = {0.5 * hsize} computes it` |
| `\set w {n + 1}\the{w * 2}` | `w is the text "n + 1", not a number; \set w = {n + 1} computes it` |
| `\the{\calc{n + 1}}` | ``Unknown command: \calc; \the{…} sets what an expression gives, and \set x = {…} keeps it`` |
| `\newcommand{\f}[x]{\the{x * 2}}\f{1 + 2}` | `x is the text "1 + 2", not a number; a parameter declared x: value takes one` |
| `\newcommand{\f}[x: value]{\the{x * 2}}\f{"red"}` | `\f: x is the text "red", not a number`, at the argument |
| `\set hsize {textwidht}` | `hsize: 'textwidht' is not a number or a dimension; did you mean \set hsize = {textwidth}?` |
| `\set headline {The Bell}` | `headline is read as a macro, and \set gives it nothing to run; write \renewcommand{\headline}{…}` |
| `\renewcommand{\hsize}{300pt}` | `hsize is a setting, and no macro is read there; write \set hsize {…}` |
| `\newcommand{\size}{…}` | `there is a command \size already, of texish; \renewcommand{\size} replaces it` |
| `\renewcommand{\sectoinstyle}{…}` | `there is no command \sectoinstyle to replace; did you mean \sectionstyle?` |
| `\newcommand{\bell}[color:navy]{…}` | `\newcommand{\bell}: color: navy has no kind of parameter after the colon, value, verbatim, address; an option is written color=navy` |
| `\newcommand{\greet}{Dear #1}` | `#1 is no parameter here; \newcommand{\greet}[1]{…} has one, and \#1 is the text` |
| `\newcommand{\bell}{x}\the\bell` | `\the: 'bell' is a macro and has no value; \bell runs it, and \set bell {…} makes it a variable` |
| `\the{costs.Boat}` | `'costs.Boat' is not set; did you mean costs.Boats?` |
| `\costs.Boat` | the same |
| `\MakeUppercase{\titel}`, `\set x {\titel}` | `'titel' is not set; did you mean title?` |
| `\for\c{\cots}{…}` | `'cots' is not set; did you mean costs?` |
| `\join{\stations.sould}{, }` | `stations has no column 'sould'; there are name, line, opened, sold, Unit price` |
| `\newcommand{\step-two}{x}` | `\newcommand{\step} has the name of the command alone in its braces` |
| `\AddToHook{my-hook}{x}` | `\AddToHook: 'my-hook' cannot be a name — a name is a letter, and after it letters, digits and _ between them` |
| `\value{figre}`, `\stepcounter{figre}` | `there is no counter 'figre'; did you mean figure?` |
| `\the{10 ^ 21}` | `this number is too large: whole numbers are exact up to 9007199254740991` |
| `\newcommand{\a}{\hbox{\a}}\a` | `\a: values are computed more than 500 deep inside one another — the macro calls itself and never comes to an end` |
| `\newcommand{\a}{x\par\a}\a` | `\a: stopped after 500000 lines — the macro never comes to an end` |
| `\while {n < 3}{x\par}`, and `n` stays | `\while: stopped after 500000 lines — the condition never became false` |
| `\while {true}{x}` | `\while: stopped after 1000 iterations — the condition is always true` |

The limits are in [What never ends](values.md#what-never-ends).

A macro of your own says what is wrong with `\error{…}`. One that reads a text [as it is written](#text-as-it-is-written) can show the
place in it: `\errorat{\text}{5}{…}` is an error at its fifth character. For an ordinary argument the number counts
the items that `\seq` makes of it. `\warningat{\text}{5}{…}` is a warning there.

A text keeps its place when it is put in a variable, handed on to another macro, divided with `\slice`, `\characters`, `\words` or `text[i]`, and
put together again: `\for\c{\characters{\text}}{\if {c = "?"}\errorat{\c}{1}{no questions here}\fi}` points to the question mark. A text that was
made has none, as what `\MakeUppercase` or `\replace` gives, and the error is then at the macro. A parameter is known only in the
body of its own macro: one that runs another, with `\inplace` or without, gives it the text as an argument or in a variable.

So it is with a text that is run again. A mistake in what `\scantokens` reads is shown where the document, or a file that it includes, has it. If the
text was made, the mistake is at the macro that made it, and the message shows the line of the text that it is in:

```texish error
\newcommand{\m}[code]{\scantokens{\replace{\code}{Q}{\chr{92}nosuch}}}

Here \m{a Q}.
```

```text
Unknown command: \nosuch (line 3, column 6):
(in the text that was made there: a \nosuch)
```

Where a macro runs `\ref`, `\pageref`, `\cutout` or `\wrapbox` and one of them has something to say, `\onbehalf{sight}{\ref{\key}}` has
the message name `\sight`, the macro that was written.

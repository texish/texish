# Projects

How a texish document of more than one file is put together: its manifest, packages, typefaces, files and data. A
design, decided on 2026-12-26. **Built: pieces 1 to 5 of [the order of work](#the-order-of-work)**, which
[the reference](reference/projects.md) describes; nothing else is. [packages.md](packages.md) holds for versions, the cache and the commands,
except where section 2 changes it. What the language or the engine has not got is marked **new**.

## A whole project

```text
harbor-lines/
  texish.hocon            what the document is, and what it is made with
  texish.sum              checksums of what was fetched; written by texish, kept in git
  main.texish
  chapters/lines.texish
  data/stations.csv
  images/harbor.jpg
  fonts/harborsigns/      HarborSigns-Regular.otf, LICENSE.txt
```

```hocon
document {
  main = "main.texish"
  output = "harbor-lines.pdf"
  title = "The Harbor Lines"
  subtitle = "Three stations, one summer"
  author = "Ann Lee"
  language = "en-US"
  date = "2027-05-04"
  edition = 2
  isbn = "978-0-306-40615-7"
  keywords = ["railways", "harbors"]
  texish = "0.1.0"
  press = "Quay Street Press"          // a field of the author's own
}
packages {
  book = "1.2.0"
  plot = "1.0.3"
  barcode = "1.0.0"
  ebgaramond = "1.0.0"                 // a typeface
}
assets = ["images", "data"]
```

`data/stations.csv` begins `name,line,opened,sold`, then `Ash,North,1884-06-01,412` and so on. `main.texish`:

```texish
\usepackage{book} \usepackage{plot} \usepackage{barcode}
\setmainfont{EB Garamond}
\set stations {\readdata[types={opened=date}]{stations.csv}}
\maketitle
\includegraphics{harbor.jpg}
\input{chapters/lines}
\plot[width=260, height=150]{\bars[x=name, y=sold]{\stations}}
{\fontspec{harborsigns} Mind the gap.}
\the{document.press}, edition \the{document.edition}. \isbn{\the{document.isbn}}
```

`chapters/lines.texish`, which needs no line of its own to know the stations:

```texish
\for\g{\groupby[by=line]{\stations}}{
  \section{The \g.key line}
  Its oldest station is \the{minimum(g.items, by: "opened").name}.
  \begin{tabular}{lrr}
    Station & Opened & Tickets \\
    \tablerows\r{\sort[by=sold, order=descending]{\g.items}}{\r.name & \the{r.opened.year} & \r.sold}
  \end{tabular}
}
```

`texish` alone, anywhere in the project, sets `main` and writes `output`. `texish chapters/lines.texish` sets that file with
the same manifest. `\plot` and `barcode` are as docs/package-style.md (branch `package-style`) proposes them.

## 1. The manifest

**The nearest `texish.hocon` above the document's file is its manifest, and its folder is the project's root.** Without one,
everything works as today, and `document` is not set.

- **`document` is a map that can be read and not changed**, in the sources and in packages. Lists are sequences, sections
  are maps. `given(document.isbn)` asks for a field that may be missing; to read one that is missing is an error.
- **Its values are plain text, never commands**: `$x$` in a title is a dollar, an x and a dollar. A title with a formula or a
  line break is written with `\title{…}`.
- **`title`, `subtitle`, `author`, `date` and `keywords` fill the title block and what the PDF says of itself; `language` acts as
  `\selectlanguage` does.** `\title{…}` in the source holds over the manifest in both.
- **Doubt.** After `\title{…}`, `\the{document.title}` still gives the manifest's title, so a cover and a title page can
  differ. I would warn where their words do; a `\\` or a change of font is no difference.
- The author's own fields stand among the known ones, so a misspelt one is no error. A name close to a known one is
  warned of: `texish.hocon:4: 'tilte' is no field texish knows; did you mean title?`
- `texish` is the least version of the engine. A newer engine may break a line elsewhere, so **pinned packages alone do
  not give the same pages in ten years**, as packages.md says they do. The engine has to be kept too.

## 2. Packages

As in packages.md: `music = "1.0.3"` is `github.com/texish/music`; anyone else's has its `git` in full; `path` is a
folder; the highest version that any manifest names is used, one copy of each. Added or changed:

- **What a package needs itself is not listed.** Fetching follows it, and `texish.sum` has a line for each package and
  version read. But a document that says `\usepackage{theorem}` itself must name `theorem`, though `solutions` brought it: else
  it breaks the day `solutions` no longer needs it.
- **A new major version is not taken in silence.** Highest wins is safe from 1.2 to 1.4, not from 1.4 to 2.0, where
  macros may mean something else. Where the first numbers differ, it is an error until the document's own manifest names
  the version, which then holds. Loading both, as Cargo does, is impossible: macros share one set of names.
- `commit`, with the whole id of 40 digits, pins a package that has no release. avin calls it `rev`.
- `license`, a name such as `MIT`, joins `description` in the `package` block.

**Offline.** What is in the cache is used and the network not asked. A project with a `vendor/` never fetches when it is
set; `texish add` and `texish update` still read and fill the cache, and say what `vendor/` has not got. Only
packages that a manifest names are fetched; nothing in a source can cause it.

## 3. Typefaces

**A typeface is a package whose manifest has a `typeface` block.** So it needs no second kind of dependency and no file of its own:

```hocon
package { name = "ebgaramond", version = "1.0.0", license = "OFL-1.1", texish = "0.1.0" }
typeface {
  title = "EB Garamond"                // its full name, by which a document may name it
  license = "OFL.txt"                  // the file, which must be there
  script = "Latn"
  faces = [
    { file = "fonts/EBGaramond-Regular.ttf" }
    { file = "fonts/EBGaramond-SemiBold.ttf", style = "semibold" }
  ]
}
```

- `style` is only for what the file does not say of itself. Without `faces`, every font in `fonts/`
  is one. The document names the typeface in `packages` and says `\setmainfont{EB Garamond}`, with no `\usepackage`. One that a
  package brings is there too.
- `title`, `kind`, `sans`, `mono` and `math` are its full name, what it is itself, and the typefaces that go with it
  ([the typefaces of a document](document-typefaces.md#2-the-model)).
- `baseline` and `ligatures` are for what the engine has to know of some typefaces: Gentium stands lower than its files say, and
  a font of small capitals has no fi. `ligatures` may be said of one face too.
- **A folder in the project's `fonts/` is a typeface of that name**, with no manifest. One file is named itself, `\setmainfont{type/Signs.otf}`.
- **One name, one typeface.** A folder of the project comes before a typeface that a package brings, and with a package that the
  manifest names it is an error. Either comes before the installed typeface of that name, so that every machine sets the same.
- **The engine's own list is such blocks**, one file for each typeface in `typefaces/`, with `list.hocon` for their order, for
  those that every installation has and for other names. They are built into the program, which so knows the typefaces that are
  not installed too. Their faces all say their style, so that no font is opened to learn it.
- **Fonts of the machine are never looked for.** LuaTeX does so by name, and one name gives two fonts on two machines.
- **In the installation**: Latin Modern with its math, New Computer Modern, JetBrains Mono, and the signs and emoji of
  Noto, at the engine's version. The others become repositories; the CJK fonts are 75 of today's 155 MB.
- **A character that no font has** is warned of with the cure: `There is no 漢 (U+6F22) in font lmroman, nor a typeface for
  Chinese here: texish add cjksc, or brew install edadma/tap/texish-fonts`. Without a manifest the cure is the formula alone. Only a
  typeface in the manifest or the installation stands in for another, that of the manifest first for the script it is made
  for. None is fetched by itself.

**Two agreed points contradict each other here.** With a small installation, a document that has no manifest and says
`\setmainfont{Gentium Plus}` stops working. I would keep both by a second Homebrew formula, `texish-fonts`, with all that
texish brings today.

**Licenses.** The Open Font License lets a font stand in a PDF, but wants its text beside a font file that is passed on.
So a typeface package without its license file is refused. A font in the project's own `fonts/` is set without one, as
you may have bought it; only `texish pack` refuses. Roboto, Great Vibes and MonteCarlo have no license file in the old
engine's tree, and need one first.

## 4. Files

With a manifest, a name is looked for so, for every command that reads a file:

| Written | Is |
|---|---|
| `images/harbor.jpg` | from the project's root |
| `./plan.png`, `../plan.png` | from the file that says it; never out of the root |
| `harbor.jpg` | in the root and in each folder of `assets`, not below them. In two of them is an error |
| `/Users/…`, `~/…` | an error |

- **This changes one habit**: a bare name is no longer looked for beside the chapter that says it. That is `./`.
- **A package has a root of its own**, and these rules within it. It cannot name a file of the project. A name that the
  document hands it, `\basemap{coast.png}`, is one of the document's, as today: what counts is where the argument was
  written. That holds for a name kept in a variable too, for a text keeps the folder of the file it was written in. A path in a data file
  counts from the root. In Typst a package could not open a file it was told of until paths became a type of their own.
- **Letter case must be exact.** `Harbor.jpg` for `harbor.jpg` works on a Mac and fails on Linux, so it is an error on both.
- **`texish pack`**, an idea for later: one archive of the files that were read in setting the project, with its packages
  and typefaces, for a publisher. The preview window already notes every file that is read.

## 5. Data

`\readdata{file}` gives a value, by the ending of the file: `\set stations {\readdata{stations.csv}}`, or
`\set stations = {readdata("stations.csv")}`. `as=csv` says it for another ending. It replaces `readtable` of package-style.md.

| Ending | Gives | Its values |
|---|---|---|
| `csv`, `tsv` | a sequence of maps, one a row, by the names in the first row; `header=false`: of sequences | texts |
| `sift` | a sequence of maps | as written: number, text, truth value, date, decimal |
| `jsonl` | a sequence | as in JSON |
| `json`, `yaml`, `hocon` | what the file holds | number, text, truth value, sequence, map; no dates |

- **Nothing is guessed in a CSV file.** A postal code `04101` keeps its zero. A text of digits already counts as a number
  where one is needed, so only dates need `types={opened=date}`. A field that does not fit is an error at its line.
- An empty field is an empty text, and `null` is `none`; `given(r.note)` is false for both. A column whose name has a
  space is `r["Unit price"]`.
- **A whole number too long for the engine's numbers stays a text**, so an identifier of 18 digits is not rounded.
- **Data is never read as source.** `\bfseries` or `$` in a field prints as it stands.

**Rows into pages.** `\groupby[by=line]{\stations}` gives a sequence of maps with `key` and `items`, in the order in
which the keys first come; items without the field are a group whose key is nothing. `\total[by=sold]{\rows}` adds a field. `\tablerows\r{rows}{cells}` writes one row of a table
for each item and ends it. In a plot, `x` and `y` name fields or are keys.

**Dates** are a new kind of value. `date("2027-05-04")` or `types` makes one; only `YYYY-MM-DD` is read, for
`04/05/2027` is two different days. `d.year`, `d.month`, `d.day` and `d.weekday` are numbers; `d < f` compares; `f - d`
is a number of days, `d + 30` a date; `format(d, "D MMMM YYYY")` writes it in the language of the text,
of which only the English names are known until avin has others; a pattern of numbers is written in every language.

**Exact decimals can wait.** Sums of money already come out right to the cent up to many billions, if printed with
`fixed`. What is lost is the last zero of `4.50`. So at first a decimal of SIFT is a text of its digits, which prints as
written and counts as a number.

## 6. Sorting

| Written | Orders by |
|---|---|
| `\sort{\names}` | the items themselves |
| `\sort[by=sold]{\stations}` | a field |
| `\sort[by=line sold, order=ascending descending]{\stations}` | the second field where the first is the same |
| `\sort[by=r -> r.sold / r.days]{\stations}` | a key, computed once for each item |

- **Bare words are fields, `->` begins an expression.** In a function the field stands in quotes, and a key as it is:
  `sort(stations, by: "sold")`, `sort(stations, by: r -> r.sold)`.
- `order` is one word for all fields, or one for each. In both directions equal items keep their order, and items
  without the field come last.
- **What a column is, is decided once for the whole column**: numbers if all are, else truth values if all are, else dates if
  all are, else texts. If each pair decided for itself, 9, 10 and `1a` would go in a circle: 9 before 10
  as numbers, `10` before `1a` and `1a` before `9` as texts.
- **Texts go in the order of the document's language**, so Évans is beside Evans; `order=characters` is the order of the
  code points. `\sortby` and `\sortwords` are gone; `\sortedgroups` stays for lists with letters as headings.
- `\minimum[by=…]` and `\maximum[by=…]` give the item and not the field; `\groupby` takes the same `by`.
- **A comparison, `a, b -> …`, is a mistake, I think.** For a thousand items it runs some ten thousand times, a key a
  thousand; one that contradicts itself gives an order that means nothing; and fields and a key say all I could find a
  use for. `->` leaves room for it.

## Security

A project from someone else must be safe to set. With a manifest:

- **Nothing outside the root is read**, nor written: `output` is a `.pdf` or `.png` below it. This is decided on the real
  path, so a link that leads out is refused. Only plain files are read, no devices or pipes.
- **A package reads its own folder and no other.** Links in a fetched one are dropped: the checksum does not cover them.
- **No command runs a program, opens an address or reads the environment**, and none will.
- **Fetching** is `git` over `https` only, without submodules or questions at the terminal, and with large-file filters
  and changes of line ends off, for those would give one release two checksums on two machines.
- A `path` package may lie outside the root, for its folder must hold a `texish.hocon` with a `package` block.
- **Not protected**: a document that never ends or fills the memory, and the first fetch of a package, which is
  believed. Its line in `texish.sum` guards every later one.

A document without a manifest reads what its author names, as today. `texish --root folder file` confines one that is not yours.

## What the errors say

Each names the file and line, in the manifest or the source.

| Case | Message |
|---|---|
| not in the manifest | `\usepackage: the package 'music' is not in texish.hocon: add it with texish add music` |
| brought by another | `\usepackage: 'theorem' is here only because solutions needs it: add it with texish add theorem@1.2.0` |
| no such version | `music has no release 1.0.9; the latest is 1.0.3` |
| two major versions | `solutions needs theorem 2.0.0 and exam needs 1.4.0: name the one to use in packages of texish.hocon` |
| checksum | `music 1.0.3 is not what texish.sum says: its release was changed. If you trust it, remove the line` |
| changed in the cache | `music 1.0.3 was changed on this machine after it was fetched: remove <folder>` |
| offline | `music 1.0.3 is not on this machine, and github.com cannot be reached` |
| older engine | `texish.hocon asks for texish 0.3.0, and this is 0.1.0: brew upgrade texish` |
| typeface | `there is no typeface 'gentium' here: texish add gentium, or brew install edadma/tap/texish-fonts` |
| license | `signs 1.0.0/texish.hocon:3: the typeface signs has no license file: its typeface.license names OFL.txt, which is not there` |
| read-only | `document is what texish.hocon says and cannot be set; \title changes the title` |
| two files | `\includegraphics: 'plan.png' is in images/ and in data/: write images/plan.png` |
| letter case | `\includegraphics: there is no 'Harbor.jpg'; there is harbor.jpg` |
| outside | `\input: '../../notes.texish' is outside the project, which is /Users/ann/harbor-lines` |
| data | `data/stations.csv:7: 'opened' is "June 1884", not a date such as 1884-06-01` |
| field | `\sort: no item has a field 'sould'; there are name, line, opened, sold` |

## What is missing

**In avin and its packages.**

- The tree of `avin-lang/json` gives `4.50` as 4.5 and rounds a number of twenty digits; it should keep a number's text,
  as those of `hocon` and `yaml` do.
- `format` of a date knows English names only. Names by language belong in avin.
- avin's own fetching leaves large-file filters and line ends as the machine has them, so its checksums have the fault
  named under "Security".
- Its code for coordinates, versions, checksums and `vendor/` is inside the compiler, in sysl. As an avin library it
  would serve texish too, and shorten pieces 3 and 4.

**In the macro language.** A value that cannot be set.

## The order of work

Pieces of about a day for one person. Numbers 1 to 4 follow one another; 5 needs 3; 7 to 10 need only 2.

| | First release |
|---|---|
| 1, built | The manifest: finding and checking it, `document`, `main`, `output`, `\title` over it |
| 2, built | Files: root, `./`, `assets`, letter case, nothing outside; packages with a root of their own, `path` |
| 3, built | Fetching: cache, versions, `texish.sum`, offline, a hostile project as a test |
| 4, built | The commands `add`, `remove`, `update`, `packages`, `vendor`; `texish` with no file |
| 5, built | Typefaces: the block, `fonts/`, licenses, the engine's own list read from such files |
| 6 | The typeface repositories, the small installation, `texish-fonts` |
| 7, built | `\readdata` for CSV, TSV, JSON and JSONL, with `types` |
| 8, built | `\sort`, `\minimum`, `\maximum`, `\total`, `\groupby` with `by`, a field or a key; the old commands converted |
| 9, built | Dates, with numbers and English names; SIFT |
| 10, built | `\tablerows`, fields and keys in plots, axes of dates |
| 11, built | `chess` moved to its repository from end to end |
| 12, 13 | The other packages |

**Later**, about a day each: YAML and HOCON as data; month names; `texish pack`; exact decimals (two
days). Of the first release, 7 to 10 could follow it if time is short; the others could not, for they change where a
document finds things.

## Decided

By the user, 2026-12-26, all as recommended. The first release of texish goes out without projects, but already with the small
installation and the formula `texish-fonts`; projects follow in the next version.

| Question | Decision |
|---|---|
| Small installation, though documents without a manifest use all typefaces? | Small, with `texish-fonts` beside it: both promises are then kept |
| Typefaces in `packages`, or in a section `fonts`? | `packages`: one list and one set of rules, and a package may bring a typeface |
| A typeface file of its own, or a block in its `texish.hocon`? | The block: the repository needs that manifest for its version anyway |
| Two major versions: highest wins, as in avin, or an error? | An error, for a macro that changed its meaning gives wrong pages and no message |
| Bare names beside the chapter that says them? | No, only with `./`: moving a chapter then breaks nothing that is not marked |
| `\title` differs from the manifest? | It holds, with a warning, for a cover made from `document.title` would be wrong |
| Text sorted by language, or by characters as now? | By language: a reader looks for Évans under E |
| A comparison in `\sort`? | No: fields and a key say it all, faster and without contradictions |
| Exact decimals in the first release? | No: a text that keeps its digits is enough until someone needs more |
| `	oday`? | Yes: the day the document is set, unless `document.date` or `--date` fixes it, so a finished book is the same every time |
| Confine a document without a manifest? | No, only with `--root`: it is your own file, and works as it does today |
| `commit` or avin's `rev`? | `commit`: a whole word, in a file that authors write |

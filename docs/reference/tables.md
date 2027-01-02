# Tables

`tabular` is a table that stands in the text as a word does. `longtable` stands between paragraphs and goes on over several
pages. Both are part of the engine; a table with a caption and a number, `\begin{table}`, and one made of a file of data,
`\datatable`, are in [the package `document`](packages/document.md).

```texish
\begin{tabular}{l S p{120pt}}
\toprule
Bell & Weight & Heard \\
\midrule
Ash & 240.5 & in all of the harbor, and in still weather at the lighthouse \\
Birch & 87.25 & as far as berth 9 \\
\bottomrule
\end{tabular}
```

`&` parts two cells, and `\\` ends a row. `\tabular{columns}{rows}` is the same as a command. Options stand after the name, before the columns:
`\begin{tabular}[t, width=300pt]{…}`.

| Option | What it is | Default |
|---|---|---|
| `width` | how wide the table is, a length or a part of the line, `0.5\linewidth`; `X` columns take what the others leave, and without any the spaces between the columns grow. What is too wide for it stands out at the right, with a warning. LaTeX has `tabular*` and `tabularx` for this | its own width |
| `pos` | which line stands on that of the text: the first, `t`, the last, `b`, or the middle, `c`. It needs no name, `\begin{tabular}[t]{…}` | `c` |

## Columns

| Written | What the column has |
|---|---|
| `l` `c` `r` | entries at the left, in the middle, at the right |
| `p{120pt}` | paragraphs of that width, hanging from their first line |
| `m{120pt}` `b{120pt}` | the same, standing by their middle, or on their last line |
| `X` | paragraphs in what the other columns leave of the `width` of the table; `X{2}` takes two shares |
| `S` | numbers with their points under one another. `tabulardecimal` is the sign that is the point, `.` |
| `\|` | an upright line |
| `>{\bfseries}l` | what is set before each entry of the column that comes next |
| `l<{ kg}` | what is set after each entry of the one before |
| `@{ : }` | what stands between two columns, in place of the space |
| `!{ : }` | the same, with the space |
| `*{3}{r}` | three columns alike |

## Rows and cells

| Command | What it does |
|---|---|
| `\\[4pt]` | ends the row and leaves so much more space |
| `\\*` | ends it, and no page ends there |
| `\hline` `\cline{2-3}` | a line across the table, or under some of its columns, touching the rows |
| `\toprule` `\midrule` `\bottomrule` | lines with space around them, for the top, below the head, and the bottom |
| `\hline[2pt]` | any of these four as thick as it says; also `[thickness=2pt]`. After `\hline` the bracket stands with no space before it, since the next row may begin with one |
| `\cmidrule(lr){2-3}` | a thin one under some columns; `(l)`, `(r)` or `(lr)` make it shorter at a side |
| `\multicolumn{2}{c}{…}` | a cell over several columns, with a column of its own |
| `\multirow{2}{*}{…}` | a cell over several rows; those below have an empty one. The width is `*`, its own, or a length; `[t]` or `[b]` before all, `\multirow[t]{2}{*}{…}`, puts it on the first or the last of them |
| `\rowcolor{lightblue}` | the row on a color, at its start |
| `\rowcolors{1}{white}{whitesmoke}` | the rows by turns, those with an odd number in the first color, from the row of the number given on; an empty color is none. Before a table it counts the rows of the tables that come in the group; at the start of a row, that row is 1 |
| `\cellcolor{pink}` | the cell; `\columncolor{pink}` in a `>{…}` the column. Both take `[opacity=0.5]` before the color |
| `\noalign{…}` | what is set between two rows, across the table |
| `\tablerows\r{items}{…}` | a row for each item of a list; see [rows from a list](#rows-from-a-list) |
| `\omit` | at the start of a cell: without what the column sets around it |

A cell is a group: what is changed in it ends with it. A line end in a cell of paragraphs is `\newline`. What a conditional passes over, `\if {…}a & b\fi`, ends no cell and no row, whatever is in it but the `\end` of the table.

```texish
\begin{tabular}{|l|r|r|}
\hline
\rowcolor{aliceblue}\multirow{2}{*}{Bell} & \multicolumn{2}{c|}{Beats} \\ \cline{2-3}
 & clear & fog \\ \hline
Ash & 4 & 12 \\
Birch & 5 & \cellcolor{mistyrose}13 \\ \hline
\end{tabular}
```

`tabcolsep` is the space at each side of a column, 6pt; it may stretch.

## Rows from a list

`\tablerows\r{items}{cells}` sets a row for each item of a list, which has the name `r` in its cells, and ends it. So there is no
`\\` to write, and none too many after the last. It stands at the start of a row:

```texish
\set stations = {readdata("stations.csv")}
\begin{tabular}{r l S}
\toprule & Station & Sold \\
\tablerows\g{\groupby[by=line]{\stations}}{
  \midrule \multicolumn{3}{l}{\bfseries \g.key} \\
  \tablerows\s{\sort[by=_.sold, order=descending]{\g.items}}{\forloop.index & \s.name & \fixed{\s.sold}{1}}
}
\bottomrule
\end{tabular}
```

- It may be in a `tabular`, a `longtable` and a `\halign`, in a matrix, a `cases` and an `align`, more than once, and in a loop, an
  `\if`, a macro or the cells of another `\tablerows`.
- A row is ended where one is open. So the cells may hold several rows with `\\` between them, a rule after the last one,
  `\\ \hline`, or space, `\\[4pt]`. An item for which they give nothing, by an `\if`, has no row, and an empty list has none at all.
- An empty field is an empty cell; `\if {given(s.sold)}…\else none\fi` sets something there.
- `\forloop.index` is the number of the item, and what `\set` sets goes on to the next one, as in [a loop](language.md#rows-of-a-table-from-a-loop).
- The item has to have a name. A `_` stands for it once only, and a row has many cells.

A mistake in a cell is shown where it is written, and says which item it is about:

```texish error
\set stations = {readdata("stations.csv")}
\tabular{ll}{\tablerows\s{\stations}{\s.name & \s.price}}
```

```text
's.price' is not set; given(s.price) asks whether there is one (item 1 of \tablerows, name Harbor) (line 2, column 48):
```

## Tables over several pages

```texish
\usepackage{document}
\begin{longtable}{l r}
\caption{The bells of the harbor}\label{tab:bells} \\
\toprule Bell & Beats \\ \midrule
Ash & 4 \\
Birch & 5 \\
\bottomrule
\end{longtable}
Table~\ref{tab:bells} has two.
```

The columns and rows are written as those of a `tabular`. The head, down to the first line across the table, is set again on each
page, and the line at the end closes each. To say it otherwise, `\endhead` stands after the head, `\endfirsthead` after another for
the first page, `\endfoot` after the foot of each page, and `\endlastfoot` after that of the last. `\newpage` between two rows ends
the page, and `\nobreak` forbids it.

`\caption` needs the package `document`. A package may define four macros that the table then runs: `\longtableopen` before
it, `\longtableclose` after it, `\longtablecontinued` for the line over the head on each page after the first, and
`\longtabletobecontinued` for that under the foot of each before the last. `\longtablecontinued` is run only for a table with a
`\caption`, since what goes on is named by its number.

## Tables from a template

`\halign` is the plain tool that has no space or lines of its own. Its first line is a template, with `#` for the entry; each row
ends with `\cr`:

```texish
\halign{#\hfil&\quad\hfil#\cr
Ash & 4 \cr
Birch & 12 \cr}
```

`&&` before a template repeats it, and those after it, as often as a row needs. `\span` in place of `&` lets an entry go on into the
next column, and `\multispan{2}` at the start of an entry has it go over two. `\halign[to=300pt]{…}` sets the table in a width by
the space `tabskip`, 0pt, that stands around its columns, and `\halign[spread=20pt]{…}` makes it wider by so much. Where
`tabskip` cannot stretch, the table is left as it is, with a warning.

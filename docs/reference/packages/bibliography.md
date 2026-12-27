# bibliography

`bibliography` cites works from a BibTeX or biblatex file, and prints the list of those that are cited.

```text
\use{bibliography}
```

It loads [`document`](document.md). In a book, load [`book`](book.md) before it.

- [A small example](#a-small-example)
- [The file of works](#the-file-of-works)
- [Citations](#citations)
- [Three ways to cite](#three-ways-to-cite)
- [The list](#the-list)
- [Settings and styles](#settings-and-styles)
- [Another form of entry](#another-form-of-entry)
- [Messages](#messages)
- [What it does not do](#what-it-does-not-do)

## A small example

```texish
\use{document}
\use{bibliography}
\bibliographydata{refs.bib}

Worms are deaf \cite[27]{darwin1881}, as \citet{hensen1877} knew.

\printbibliography
```

This prints: Worms are deaf (Darwin 1881, 27), as Hensen (1877) knew. Under it is the heading "References" with the two works, sorted by author. Each citation leads to its entry when it is
clicked.

The examples of this page use this file, `refs.bib`:

```text
@book{darwin1881,
  author = {Darwin, Charles},
  title = {The Formation of Vegetable Mould through the Action of Worms},
  publisher = {John Murray},
  address = {London},
  year = 1881,
  keywords = {primary},
  annotation = {Written after forty years of watching.}
}

@article{hensen1877,
  author = {Hensen, Victor},
  title = {The Work of the Earthworm},
  journal = {Journal of Zoology},
  volume = 28,
  pages = {354--364},
  year = 1877
}
```

## The file of works

```text
\bibliographydata{file.bib}
```

Reads a file, which stands beside the document, or in a [project](../projects.md#naming-files) where its path from the root says. It may be written more than once, for several files, and stands before the first citation. Programs that keep references export such files.

The file may hold more works than are cited; only the cited ones are printed.

A command in a field does what it does in the text: `title = {Hello {\typeface{cjkjp}世界}}`. It may be a macro of the document, which is
defined before `\bibliographydata`. One that changes what follows it, or whose arguments are not all in braces, is best put in braces with its text.
Works are sorted by the words that are printed, and not by the commands. LaTeX's `\textbf`, `\textit` and the like work too.

A range is written `354--364`. A single hyphen becomes the dash of a range between two pages, years or whole numbers, `354-364`, and stays a hyphen in a
name: volume `SE-5`, report `TR2003-1901`.

## Citations

```text
\cite[page]{key}
\cite{see @key, 12; @key, 30}
```

The argument is a key, or several with spaces between them. What stands in brackets, as a page, is said of the last work. To say something of each work, or before one, write the citation as it
is to be read, with an `@` before each key and a semicolon between works.

| Command | By author and year | By number |
|---|---|---|
| `\cite{…}`, `\citep{…}` | (Darwin 1881) | [1] |
| `\citet{…}` | Darwin (1881) | Darwin [1] |
| `\citeyear{…}` | (1881) | [1] |
| `\citeauthor{…}` | Darwin | Darwin |
| `\cite*{…}` | Darwin 1881 | 1 |
| `\citeyear*{…}` | 1881 | 1881 |

`\Citet` and `\Citeauthor` begin a sentence with a capital, for names such as "van Rhee". `\nocite{key}` puts a work into the list and prints nothing in the text; `\nocite{*}` does so for all works.

```texish
\bibliographydata{refs.bib}
Both have been read \cite{darwin1881 hensen1877}. Others heard it differently
\cite{see @darwin1881, 12; @hensen1877, 30}. The book of \citeauthor{darwin1881} is of \citeyear*{darwin1881}.
\printbibliography
```

## Three ways to cite

```text
\citationscheme{authoryear}
\citationscheme order:author {numeric}
\citationscheme{notes}
```

| Scheme | A citation | The list |
|---|---|---|
| `authoryear` | (Darwin 1881, 27). This is the default | sorted by author |
| `numeric` | [1, 27] | numbered, sorted by author; with `order:citation`, in the order in which the works are first cited |
| `notes` | a note at the foot of the page, in full the first time and short after it | sorted by author |

A work that names nobody is sorted by its title, and a title without the article that it begins with: *The Tempest* stands under
T for "Tempest" and *A Zoo* under Z. So does the name of a body, such as "The Boat Trust". The articles are those of the
language in the field `langid` of the work, or else of the document, so *Der Prozess* with `langid = {german}` stands under P. The
fields `sorttitle` and `sortname` give another place to one work.

Write the scheme before the first citation. The commands stay the same, so a document changes its scheme with this one line.

```texish
\citationscheme order:citation {numeric}
\bibliographydata{refs.bib}
First \cite{hensen1877}, then \cite[27]{darwin1881}.
\printbibliography
```

```texish
\citationscheme{notes}
\bibliographydata{refs.bib}
Worms are deaf.\cite[27]{darwin1881} They feel a touch.\cite[28]{darwin1881}
\printbibliography
```

## The list

```text
\printbibliography works:cited kind:{…} keyword:{…} without:{…} backreferences:off annotations:off note:{…} [title]
```

- **works:** `cited`, the works cited anywhere in the document; `all`, every work of the file; or `chapter`, those cited in this chapter so far, for a list at the end of each chapter.
- **kind:** only works of these types: `{book thesis}`.
- **keyword:** only those with one of these words in their field `keywords`. **without:** only those with none of them.
- **backreferences:** `on` ends each entry with the pages on which it is cited.
- **annotations:** `on` prints the field `annotation` under each entry.
- **note:** a text between the heading and the list.
- **title:** the heading, in place of `\bibliographyname`, "References", and in a book "Bibliography".

Several lists may stand in one document:

```texish
\bibliographydata{refs.bib}
\nocite{*}
\printbibliography keyword:primary annotations:on [Primary Sources]
\printbibliography without:primary note:{All of them are in the harbor library.} [Literature]
```

## Settings and styles

[Styling](../../styling.md) explains the names.

| Name | What it is | Default |
|---|---|---|
| `citationnames` | how many authors a citation names; of more it has the first and "et al." | 2 |
| `bibliographymaxnames`, `bibliographyminnames` | how many an entry names at most, and how many of a longer list | 10, 7 |
| `bibliographysortparticles` | `on`: van Rhee stands under V; `off`: under R | `on` |
| `bibliographyarticles` | the articles of languages, by their tags, that a title is sorted without, as `en {a an the}` | after the list of the Library of Congress |
| `bibliographybackreferences`, `bibliographyannotations` | `on`: every list has them | `off` |
| `bibliographyjustified` | `on`: the list is justified | `off` |
| `bibliographyibid` | `on`: "Ibid." for a note on the work of the note before | `off` |
| `bibliographynotesrestart` | `document`, or `chapter`: works are in full again in each chapter | `document` |
| `bibliographylanguages` | the languages a work may have in its field `langid`, with their tags | |
| `\citationstyle` | a citation | nothing |
| `\citationopen`, `\citationclose` | its brackets | ( ), and [ ] by number |
| `\citationyearsep`, `\citationnotesep`, `\citationsep` | before the year; before a page; between two works | a space; a comma; a semicolon |
| `\bibliographyentrystyle` | an entry | nothing |
| `bibliographyentryabove` | the space above it | 2pt plus 1pt |
| `bibliographyentryhang` | how far its other lines are set in | 18 |
| `\bibliographyentryindent` | by number: how far the entries are set in | the indent of a list, or more |
| `\bibliographyentrynumberstyle`, `bibliographyentrynumbersep` | the number, and the space after it | nothing; 5 |
| `\bibliographyauthorsstyle` | the names | nothing |
| `\bibliographytitlestyle` | the title of a book or a journal | italic |
| `\bibliographyparttitlestyle` | the title of an article or a chapter | nothing |
| `\bibliographylinkstyle` | an address | typewriter |
| `\bibliographyquoteopen`, `\bibliographyquoteclose` | quotation marks | “ ” |
| `\bibliographyinnerquoteopen`, `\bibliographyinnerquoteclose` | those inside them | ‘ ’ |
| `bibliographyquotestops` | `on`: a full stop or a comma stands before the closing mark | `on` |
| `\bibliographyannotationstyle` | an annotation | `\small` |
| `bibliographyannotationabove`, `bibliographyannotationindent` | the space above it, and how much further in it is | 2pt plus 1pt; 12 |

The words are macros too: `\bibliographyname`, `\bibliographyandname` (and), `\bibliographyetalname` (et al.), `\bibliographyinname` (in), `\bibliographyeditorname` (ed.), `\bibliographyeditorsname` (eds.),
`\bibliographytranslatorname` (trans.), `\bibliographyvolumename` (vol.), `\bibliographynumbername` (no.), `\bibliographyeditionname` (ed.), `\bibliographychaptername` (chap.),
`\bibliographynodatename` (n.d.), `\bibliographyaccessedname` (accessed), `\bibliographyibidname` (Ibid.), `\bibliographycitedpagename` (Cited on page), `\bibliographycitedpagesname` (Cited on pages) and
`\bibliographymonthname n`, the name of a month.

```texish
\bibliographydata{refs.bib}
\def citationyearsep {, }
\def bibliographyandname {und}
\def bibliographyname {Literatur}
\addto bibliographyentrystyle {\small}
Worms are deaf \cite{darwin1881}.
\printbibliography
```

## Another form of entry

Each kind of work has a layout: `\bibliographybooklayout`, `\bibliographyarticlelayout`, `\bibliographyincollectionlayout`, `\bibliographyinbooklayout`, `\bibliographythesislayout`,
`\bibliographyreportlayout`, `\bibliographyweblayout` and `\bibliographymisclayout`. A layout reads the fields of the work as `\bibliographywork.publisher`, and sets them with these commands, each
of which prints nothing for a field that is not there:

| Command | What it sets |
|---|---|
| `\bibliographyadd{sep}{text}` | the separator and the text |
| `\bibliographyaddas{sep}{style}{text}` | the same in a style |
| `\bibliographyaddtitle{sep}{text}` | the title of a whole work |
| `\bibliographyunit{text}` | a piece after a full stop, or in a note after a comma |
| `\bibliographyquoted{sep}{text}` | a text in quotation marks |

`\bibliographyentrylayout num`, `\bibliographynotelayout` and `\bibliographyshortnotelayout` are the whole of an entry, of a note and of a later note. The part "Formatting an entry" of
`packages/bibliography.texish` has all of them.

## Messages

**`'…' is not in the bibliography`**. The key is misspelled, or the file that has it is not read. The text has the key in bold with a question mark.

```texish error
\bibliographydata{refs.bib}
Worms are deaf \cite{darwin1818}.
\printbibliography works:all
```

```text
Warning: \cite: 'darwin1818' is not in the bibliography; did you mean 'darwin1881'? (line 2, column 16):
```

**`the document has no list of the works it cites; \printbibliography sets one`**. Write it at the end.

```texish error
\bibliographydata{refs.bib}
Worms are deaf \cite{darwin1881}.
```

```text
Warning: \cite: the document has no list of the works it cites; \printbibliography sets one (line 2, column 16):
```

**`'…' is in none of the lists of works`**. The options `kind:`, `keyword:` or `without:` leave the work out of every list.

**`no work is cited, so there is no list`**. Use `works:all` to print the whole file.

**`there is no command \…, so it is left out of the entry '…' and its argument is kept`**. The file has a command that texish does not know. Define
a macro of that name before `\bibliographydata`, or change the file. It is said once for each command.

**`nothing prints the field '…' of '…'`**. The work has a field that its kind of entry does not have. It may be misspelled in the file; if not, there is nothing to do.

## What it does not do

- It does not write or change the file of works.
- It does not read the style files of BibTeX or biblatex. The three schemes and the settings above are what there is.
- `\cite` of [`document`](document.md#a-list-of-references), with `thebibliography` written by hand, is replaced by that of this package.

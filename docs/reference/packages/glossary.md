# glossary

`glossary` keeps the terms of a document with their definitions, and its abbreviations. It marks them where the text uses them, and prints a list of those that were used.

```text
\use{glossary}
```

It needs [`document`](document.md), or a package made on it, as `book` is.

## A small example

```texish
\use{document}
\use{glossary}

\glossaryentry {compiler} {A program that turns source code into machine code.}
\newacronym {doi} {DOI} {digital object identifier}

\section{Tools}
A \term{compiler} reads source code. \Terms{compiler} differ.
A \term{doi} names a paper for ever, and two \terms{doi} name two.

\printacronyms
\printglossary
```

This prints: A *compiler* reads source code. Compilers differ. A digital object identifier (DOI) names a paper for ever, and two DOIs name two. Then come the headings "Abbreviations" and
"Glossary" with an entry each.

## Terms

```text
\glossaryentry term:{…} plural:{…} sort:{…} {key} {definition}
```

Declares a term. It prints nothing, and has to stand before the first use.

- **term:** the term as it is printed. Without it, the key.
- **plural:** its plural. Without it, the term with an s.
- **sort:** what it is sorted by. Without it, the term.

```text
\term{key}
\terms{key}
\Term{key}
\Terms{key}
```

Print the term; the plural; and each with a capital, for the beginning of a sentence. The first use in the document is in italics.

```texish
\use{document}
\glossaryentry term:{native code} {native} {Machine instructions.}
\glossaryentry plural:indices {index} {A list of words with their pages.}
\Term{native} is fast. The \terms{index} are long.
\printglossary
```

Entries may stand in a file of their own, `\include{terms.texish}`, that several documents share. Only the terms that a document uses are printed.

In a heading or a caption a term is printed plainly, and that does not count as its first use.

## Abbreviations

```text
\newacronym shortplural:{…} longplural:{…} sort:{…} {key} {short form} {long form}
```

Declares an abbreviation. It is used with the same four commands. The first use prints the long form and the short one in parentheses, and the later ones the short form. The plurals have an s
where none are given.

`form:short`, `form:long` and `form:full` print one form, wherever it stands:

```texish
\use{document}
\newacronym longplural:{Members of Parliament} {mp} {MP} {Member of Parliament}
\term form:long {mp}; \terms{mp}; \terms{mp}; \terms form:full {mp}.
\printacronyms
```

This prints: Member of Parliament; Members of Parliament (MPs); MPs; Members of Parliament (MPs).

`\resetterms` has every term begin again with its first use, and `\set acronymbychapter {on}` does so for abbreviations at each chapter of a [`book`](book.md).

## The lists

```text
\printglossary pages:first note:{…}
\printacronyms pages:none note:{…}
```

Print the terms and the abbreviations that were used, in alphabetical order, under a heading: a section, and in a `book` a chapter that is in the contents.

- **pages:** `first`, the page of the first use; `all`, every page; or `none`.
- **note:** a text between the heading and the entries.

```texish
\use{document}
\glossaryentry {tide} {The rise and fall of the sea.}
The \term{tide} is out.
\printglossary pages:all note:{The numbers are those of the pages.}
```

## Settings and styles

[Styling](../../styling.md) explains the names.

| Name | What it is | Default |
|---|---|---|
| `\termstyle`, `\termfirststyle` | a term, and its first use | nothing; italic |
| `\acronymstyle`, `\acronymfirststyle` | a short form, and the long one at the first use | nothing |
| `\acronymfulllayout long short` | the two together | long (short) |
| `acronymbychapter` | `on`: abbreviations are written out again in each chapter | `off` |
| `glossaryindex` | `on`: each use of a term is in the index too | `off` |
| `glossaryentryabove` | the space above an entry | 4 |
| `glossaryentryhang` | how far its other lines are set in | 18 |
| `\glossaryentrystyle` | an entry | nothing |
| `\glossarytermstyle` | its term, over that | bold |
| `\glossarytermsep` | between the term and the definition | 1em |
| `\glossaryentrylayout word text pages` | the arrangement | term, definition, pages |
| `\glossarypagenote pages` | the words around the pages | First used on page 4. |
| `\glossaryfirstusename`, `\glossarypagename`, `\glossarypagesname` | those words | First used on page, Page, Pages |
| `\acronymentrylayout short long pages` | an entry of the abbreviations | the long forms in a column |
| `acronymcolumnwidth` | how far in that column is; `auto` is by the widest short form | `auto` |
| `glossarygroups` | `on`: the letters stand over their groups | `off` |
| `glossarygroupabove`, `\glossarygroupstyle`, `\glossarygrouplayout letter` | the space above a letter, its look and arrangement | 8pt plus 3pt; as in an index |
| `\glossaryname`, `\acronymsname` | the headings | Glossary, Abbreviations |

The order is that of the language, as in [an index](document.md#the-index). The look of the note is that of `\headnotestyle` in `document`.

## Messages

**`'…' is not in the glossary`**. The key is misspelled, or its `\glossaryentry` stands later. The text has `??key` in its place.

```texish error
\glossaryentry {compiler} {A program.}
A \term{compilre}.
```

```text
Warning: \term: 'compilre' is not in the glossary; did you mean 'compiler'? (line 2, column 3):
```

**`no term is marked in the text with \term, so there is no list`**. No term has been used.

```texish error
\use{document}
\printglossary
```

```text
Warning: \printglossary: no term is marked in the text with \term, so there is no list (line 2, column 1):
```

**`'…' is described twice; the later is used`**. Two entries have the same key and different texts.

**`'…' is no abbreviation, and has no long form`**. `form:` belongs to what `\newacronym` made.

## What it does not do

- It does not find the terms in the text: each use is marked by you.
- It has no lists for groups of terms: there is one of terms and one of abbreviations.
- An entry has no picture of its own command: put what you need into the definition.

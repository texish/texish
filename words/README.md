# Lists of words

The words of the languages that are written without spaces between them, one to a line, in a file for each script. A line
of such text ends between two words, and these say where that is. They are the lists of ICU, taken **verbatim**.

| | |
|---|---|
| Upstream | <https://github.com/unicode-org/icu> |
| Path | `icu4c/source/data/brkitr/dictionaries/` |
| Revision | `7ae7b156983474a52d99bb5c579106a99d02efb1` (2023-09-08) |
| Files | `thaidict.txt`, `laodict.txt`, `khmerdict.txt`, `burmesedict.txt` |

Every file is byte-identical to its upstream copy, with the notice at its head. Nothing here is generated, edited or
reformatted. Upstream's `cjdict.txt` is not here: a line of Chinese or Japanese may end between any two ideographs.

A document may bring a list of its own: a file of the same name beside it, or in a `words` directory of an installed tree
that is looked in first, is read in place of the one here. A line whose first character other than a space is `#` is a
comment. The order of the words does not matter.

## Licences

`LICENSE` holds the licences of all four, from ICU's own file: the Unicode licence, version 3, which is over them all, and
the notices of the lists that those of Lao and Burmese were made from, which are of the BSD kind. All may be passed on
by anyone, with their notices.

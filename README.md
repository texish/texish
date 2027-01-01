# texish

A TeX-class typesetting engine with its own macro language, written in Avin.

How to use it is in [the reference](docs/reference/README.md), which begins with [a first document](docs/reference/start.md). A
language model that is to write texish reads [one page](docs/for-ai-models.md). The design is in [docs/design.md](docs/design.md).

## Installing

    brew install edadma/tap/texish

It comes with Latin Modern and its math, New Computer Modern, JetBrains Mono, Noto Serif and Noto Sans, the signs and emoji of
Noto, Bravura for music, and Alegreya Sans for slides. The other typefaces are in a formula of their own:

    brew install edadma/tap/texish-fonts

What each has, and how it is made, is in [packaging/README.md](packaging/README.md).

## Building

Besides Avin, the build needs the `sysl` command, a C compiler, `pkg-config`, and the Cairo, FreeType and
Oniguruma libraries. Oniguruma is `brew install oniguruma` on macOS and `libonig-dev` on Debian.

    avin check
    avin test
    avin build

## Seeing a document

    texish --view paper.texish

writes `paper.pdf` and opens it in the program that the system shows PDFs in. With `-t png` it is the images that are
written and opened. On Linux that needs `xdg-open`, which is in the package `xdg-utils`.

`texish new` makes a project, a folder with a document to begin with and a manifest that says what it is:

    texish new harbor-lines

It asks for the title, the author, the kind (an article, a book, a letter, slides or a résumé), the language and the paper. In
that folder `texish` alone sets the document. See [Projects](docs/reference/projects.md).

To see the pages while the document is being written, use [Scriptura](https://github.com/texish/scriptura), a window
that follows the file as it is saved.

`texish --help` lists the options.

## The day a document is set

`\today` in a document gives the day it is set, "December 26, 2026" in American English. A finished book is to come out the
same every time, so its day can be fixed:

    texish --date 2027-05-04 book.texish

`\today` is then May 4, 2027, and the PDF says that it was made on that day, so the same source gives the same file, byte for
byte. `SOURCE_DATE_EPOCH` in the environment, a number of seconds since the beginning of 1970, fixes the day too, as builds
that are to be repeated expect: it is the day in UTC at that time. `--date` goes before it. Without either it is the day that
the clock and the time zone of the machine give, one day for the whole document, also when it is set over midnight.

## Using it as a library

An Avin program that depends on this package sets documents with the module `texish`:

```avin
import texish.{installation, readDocument, setDocument}

toPdf(file: string) -> Result[unit, string]
  val source = readDocument(file)?
  setDocument(source, Some(file), installation(), report ->
    for warning in report.warnings do eprintln(warning)
    report.document.flatMap(document -> document.writePdf(s"$file.pdf")))
```

The document has the size of its pages, the links on them, and each page as an image, besides what writes it to a file.
`setDocument(…, time = noonOf(date(2027, 5, 4)))` fixes the day it is set; otherwise that is the clock's. What it reads can
be told as it is read, and the work stops when the scope of its thread is cancelled. The fonts, packages and patterns come
from an installed texish: from the directory that `TEXISHHOME` names, then from beside the program, then from beside the
`texish` on the `PATH`; and then the typefaces of `texish-fonts`, from beside the same. The modules below `texish` are the
engine's own, and change with it.

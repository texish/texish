# texish

A TeX-class typesetting engine with its own macro language, written in Avin.

The design is in [docs/design.md](docs/design.md).

## Installing

    brew install edadma/tap/texish

It comes with Latin Modern and its math, New Computer Modern, JetBrains Mono, Noto Serif and Noto Sans, the signs and emoji of
Noto, and Bravura for music. The other typefaces are in a formula of their own:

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

To see the pages while the document is being written, use [Scriptura](https://github.com/texish/scriptura), a window
that follows the file as it is saved.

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
What it reads can be told as it is read, and the work stops when the scope of its thread is cancelled. The fonts,
packages and patterns come from an installed texish: from the directory that `TEXISHHOME` names, then from beside the
program, then from beside the `texish` on the `PATH`; and then the typefaces of `texish-fonts`, from beside the same. The modules below `texish` are the engine's own, and change with it.

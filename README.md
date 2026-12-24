# texish

A TeX-class typesetting engine with its own macro language, written in Avin.

The design is in [docs/design.md](docs/design.md).

## Building

Besides Avin, the build needs the `sysl` command, a C compiler, `pkg-config`, and the Cairo, FreeType and
Oniguruma libraries, and SDL 3 for the preview window. Oniguruma is `brew install oniguruma` on macOS and
`libonig-dev` on Debian; SDL 3 is `brew install sdl3` and `libsdl3-dev`.

    avin check
    avin test

## Seeing a document as it is written

    texish --view book.texish

opens a window on the document and writes nothing. It is typeset again whenever it, or any file it reads, is
saved. A mistake in it is told below the page and on standard error, and the pages stay as they last were until it
is mended. The page is drawn at the density of the screen and follows the window's size. The wheel or a trackpad goes
over a page larger than the window and turns it at its end, and a tap on a link within the document goes to its place.
`texish --help` lists the keys.

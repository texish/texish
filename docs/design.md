# texish: design

texish is a native typesetting engine: a TeX-class layout core driven by its own macro language. It
writes PDF and PNG through Cairo and shows pages in a window.

## Structure

Each layer depends only on those above it in this table.

| Module | Holds |
|---|---|
| `texish.assets` | where files are found: documents, packages, patterns, grammars, images, fonts |
| `texish.hyphenation`, `texish.text`, `texish.usfm` | hyphenation patterns; index, bibliography and number formats; Scripture markup |
| `texish.lang` | source positions, errors, tokens, tokenizer, values, macro processor, language primitives, the `Handler` trait |
| `texish.layout` | colours, glue, boxes, the `Font` and `Canvas` traits, pictures, modes, line breaking, page builder |
| `texish.math` | math classes, styles, spacing, symbols, lists and boxes |
| `texish.code`, `texish.highlight` | excerpts, languages and colour themes of code listings; the grammar engine |
| `texish.document` | cross-references, the multi-pass driver, page arrangements |
| `texish.engine` | the modes text is set in, their parameters, the `FontLibrary` trait |
| `texish.font` | the catalogue of typefaces, font selection and fallback, OpenType tables, shaping, bidi; the `TypefaceSource` trait |
| `texish.render` | the Cairo and FreeType implementations of `Font`, `Canvas` and `TypefaceSource` |
| `main.avin` | the command line |

## Decisions

- **The language core knows nothing of typesetting.** The processor reports to a `Handler`. A handler
  that collects a string makes the core testable alone and usable as a template engine.
- **Errors are values.** A document error is a `TexishError` holding the message and its source position,
  carried by `Result` and `?`. A trap means a bug in texish, never a mistake in a document.
- **A position is plain data**: the source, and a line and column in it. Errors show the source line
  with a caret under the place.
- **Boxes are a sum type**, so drawing and measuring are checked for coverage.
- **The engine and the drawing backend are separate traits.** Layout asks for metrics; only shipping a
  page draws. Fixed test metrics let layout be tested with no graphics library.
- **texish shapes its own text** and hands the backend positioned glyphs.
- **Fonts are chosen above the part that reads them.** `texish.font` finds a font file, reads it once and
  hands its bytes to a `TypefaceSource`, which `texish.render` implements. The open face lends the same
  bytes back to whatever reads the tables of the font.
- **Text set in several fonts is one run.** A glyph from a fallback font names its font; the run keeps the
  text and the font that were asked for, so lines break and hyphenate as if there were one font.
- **Points everywhere.** Resolution exists only in raster output.
- **All assets come through one interface** (fonts, packages, hyphenation, grammars, images), so where
  they are found can change without touching the engine.

## Status

| Stage | Contents | State |
|---|---|---|
| 1a | positions, errors, tokens, tokenizer, values, dimension and glue parsing | done |
| 1b | processor: macros, arguments, scopes, expressions, `Handler` | done |
| 1c | language primitives: control, data, strings, arithmetic, environments, counters, modules | in progress |
| 2 | boxes, modes, line breaking, hyphenation, page builder | in progress |
| 3 | OpenType, shaping, bidi | |
| 4 | Cairo PDF and PNG, command line, page comparison over the script corpus | in progress |
| 5 | math, pictures, references, index, Scripture, code listings, packages | in progress |
| 6 | window, documentation, release | |

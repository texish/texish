# texish: design

texish is a native typesetting engine: a TeX-class layout core driven by its own macro language. It
writes PDF and PNG through Cairo. It is a library, and a command that uses it. A window that shows a document as it is
written is a program of its own, [Scriptura](https://github.com/texish/scriptura), which depends on the library.

## Structure

Each layer depends only on those above it in this table.

| Module | Holds |
|---|---|
| `texish.assets` | where files are found: documents, packages, patterns, grammars, images, fonts |
| `texish.data` | tables of data as files hold them: CSV, TSV, JSON, JSONL and SIFT |
| `texish.hyphenation`, `texish.text`, `texish.usfm` | hyphenation patterns; index, bibliography and number formats; Scripture markup |
| `texish.geography` | areas, lines and points from GeoJSON, and what is seen of them in the window of a map |
| `texish.lang` | source positions, errors, tokens, tokenizer, values, macro processor, language primitives, the `Handler` trait |
| `texish.layout` | colours, glue, boxes, the `Font` and `Canvas` traits, pictures, modes, line breaking, page builder |
| `texish.math` | math classes, styles, spacing, symbols, lists and boxes |
| `texish.code`, `texish.highlight` | excerpts, languages and colour themes of code listings; the grammar engine |
| `texish.document` | cross-references, the multi-pass driver, page arrangements |
| `texish.engine` | the modes text is set in, their parameters, the `FontLibrary` trait |
| `texish.font` | the catalogue of typefaces, font selection and fallback, OpenType tables, shaping, bidi; the `TypefaceSource` trait |
| `texish.typeset` | the handler that sets a document on the engine, the commands of typesetting by family, and `Typesetting`, which puts it all together |
| `texish.render` | the Cairo and FreeType implementations of `Font`, `Canvas` and `TypefaceSource` |
| `texish` | the library's surface: a document is given to `setDocument`, which answers its pages, warnings and messages; and where an installed texish has its fonts and packages |
| `texish.cli`, `main.avin` | the command line, and opening what it has written |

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

## Adding commands

**A family** is `registerX(t: Typesetting)` in a file of its own in `texish/typeset`, and one line in the list in
`families.avin`. It binds each command with `t.processor.register(name, (p, place) -> …)`, or with
`registerValue` where the command gives a value. Arguments that several families read are in `arguments.avin`:
`t.length`, `t.glue`, `t.wholeNumber`, `t.lengthOf`, `t.lineBox`, `t.readBox`, and `t.assign` for a setting that
`\global` and `\keep` apply to. Content is read with `p.readBareArgument` and run with `t.setTokens` inside `engine.hbox` or
`engine.vbox`, never with braces of its own: the last paragraph is then broken with the settings made in it. A
command that belongs to a line calls `engine.leaveVertical()` first.

A command that is a part of a line says so where it is bound, with what its arguments are, and is then recorded in a value
and carried out where the value is used (`values.md`): `t.bindInLine(name, [Setting, Body()], …)`, or `t.bindChange` for one
that changes how the rest of its group is set, as `\bfseries` does. The list has one `Part` for each argument, in the order
the command reads them: `Setting`, `Amount`, `Bracket`, `Quantity`, `Options`, `Sizes`, `AsTyped`, `Body`, `BoxArgument`;
see `texish/lang/recording.avin`. The command itself asks nothing about where it runs. One that is not marked is carried
out where it is written, and what it adds is held as its box. One that does something to the page itself, and adds no box,
as `\suppressfloats`, does it only where `engine.mode is not ValueMode`: what is read for its value is on no page.

A command says what the space after it is, by its `Effect` (`texish/lang/primitive.avin`). With `register` it `Sets`
something, and a space after it is a space. `bindChange` makes one that `Changes` how what follows is set: a space or one
line end after it sets nothing. `registerAction` and `registerNote` are for one that `Notes` something and sets nothing,
as `\set` and `\label`: the text has the spaces it would have without it. One that says what is read next, as `\if`,
`Steers`, and the space is after what it chose. A command that adds nothing and is bound with `register` alone leaves a
space too many.

**A mode** that reads a document its own way extends `ReadingMode`, and is pushed with `engine.push`. It says
what text, ties, line breaks, groups, the characters `$ ^ _ # &` and commands that nothing defines do in it. A
character that begins a mode in a line of text, as `$` does, is bound again with `registerActive`, and passes
on to `t.handler.active` what it does not take.

**A built environment** is `t.handler.registerEnvironment(name, build)`, where `build` reads from the processor up to
`\end` and answers whether it took the environment. One whose body is verbatim is `registerRawEnvironment`.

**A test** says `run(source)` for the vertical list, `typeset(source)` for the pages, or `errorOf(source)`; see
`tests/typeset/harness.avin`.

## Status

| Stage | Contents | State |
|---|---|---|
| 1a | positions, errors, tokens, tokenizer, values, dimension and glue parsing | done |
| 1b | processor: macros, arguments, scopes, expressions, `Handler` | done |
| 1c | language primitives: control, data, strings, arithmetic, environments, counters, modules | done |
| 2 | boxes, modes, line breaking, hyphenation, page builder | done |
| 3 | OpenType, shaping, bidi | done |
| 4 | Cairo PDF and PNG, command line, page comparison over the script corpus | done |
| 5 | math, pictures, references, index, Scripture, code listings, packages | done |
| 6 | documentation, release | done: 0.0.1 and 0.0.2 are of 2026-12-27 |
| 7 | projects, as [projects.md](projects.md) has them | begun: the manifest, files, packages in folders |

## After the port

In order of value. The second is done first, because the third and fourth build on it.

| | What | State |
|---|---|---|
| 1 | Fast preview: layout results are remembered, and only the paragraphs and pages an edit affects are set again | not begun |
| 2 | Real values: formulas and formatted text can be stored, passed around and picked from a list | begun: material in lists and variables |
| 3 | Styling by rule: "whenever this kind of thing appears, set it this way", on top of the packages' styling convention | after 2 |
| 4 | One general way for a document to ask for its own elements, their pages and positions, for lists of figures, running heads and margin notes | after 2 |
| 5 | Error messages that give the exact place, the real cause and a suggested fix | begun: warnings and errors show the way to write it |
| 6 | Tagged, accessible PDF | not begun |

The syntax stays texish's own, with no separate modes for markup and code, and none of these may cost typesetting
quality.

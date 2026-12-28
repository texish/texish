# Reference

What texish does and how it is written. Every example is a whole document, or can stand in one, and can be copied and run. New here? Begin with
[start](start.md). A model that writes texish reads [one page](../for-ai-models.md).

## The engine

| Page | What is on it |
|---|---|
| [Start](start.md) | installing, a first document, the command and its options, messages |
| [Projects](projects.md) | a manifest: the main file, the title, the language, the date; how files are named, packages and the commands for them |
| [Text](text.md) | what is typed, signs and accents, spaces, notes at the foot |
| [Fonts and languages](fonts.md) | typefaces, sizes, features; languages and scripts |
| [Paragraphs](paragraphs.md) | indents, alignment, lines and hyphens |
| [Pages](pages.md) | paper, margins, head and foot, columns, floats |
| [Boxes and glue](boxes.md) | boxes, frames, rules and space that stretches |
| [Tables](tables.md) | columns, rows, rules, tables over several pages |
| [Formulas](formulas.md) | everything between dollar signs, and displays |
| [Signs in formulas](symbols.md) | Greek letters, operators, relations, arrows |
| [Code](code.md) | programs in color, files, plain text as it is |
| [Links, labels and lists](references.md) | references, counters, contents, index, the outline |
| [Color](color.md) | names, codes, mixtures |
| [Drawing](drawing.md) | pictures from lines and shapes, and images |
| [The language](language.md) | variables, expressions, conditions, loops, macros, data |
| [Values, lists and files](values.md) | the commands that compute and that handle data |
| [Every command and setting](commands.md) | the list, with the page of each |

How a document or a package is given another look is told in [styling](../styling.md).

## Packages

A package is loaded with `\use{name}` at the beginning of the document. All of these come with texish.

| For | Package | What it is |
|---|---|---|
| Whole documents | [`document`](packages/document.md) | an article or a report: title, sections, lists, figures, contents, index |
| | [`book`](packages/book.md) | chapters and parts, front matter, covers, running heads |
| | [`letter`](packages/letter.md) | a letter for a window envelope |
| | [`resume`](packages/resume.md) | what someone has done, on a page or two |
| | [`slides`](packages/slides.md) | a talk |
| | [`usfm`](packages/usfm.md) | Scripture from a USFM file |
| Parts of a document | [`bibliography`](packages/bibliography.md) | citations and lists of works, from BibTeX |
| | [`box`](packages/box.md) | framed and tinted boxes that go over pages |
| | [`exercises`](packages/exercises.md) | exercises, with the solutions at the back |
| | [`glossary`](packages/glossary.md) | terms and abbreviations |
| | [`math`](packages/math.md) | theorems, proofs, truth tables |
| | [`units`](packages/units.md) | quantities with their units |
| | [`calendar`](packages/calendar.md) | a month or a year |
| | [`barcode`](packages/barcode.md) | bar codes, QR codes, Data Matrix codes |
| Drawings | [`diagram`](packages/diagram.md) | boxes and the lines between them: flowcharts, automata, trees |
| | [`venn`](packages/venn.md) | Venn diagrams: sets as circles, with regions shaded and marked |
| | [`plot`](packages/plot.md) | curves, points and bars on two axes |
| | [`circuit`](packages/circuit.md) | electronics and logic gates |
| | [`timing`](packages/timing.md) | signals over time |
| | [`railroad`](packages/railroad.md) | the syntax of a grammar |
| | [`chemistry`](packages/chemistry.md) | formulas, reactions, molecules |
| | [`map`](packages/map.md) | maps by longitude and latitude |
| | [`music`](packages/music.md) | staff notation |
| | [`chords`](packages/chords.md) | chord boxes for the guitar |
| | [`chess`](packages/chess.md) | games and positions |
| What the others share | [`base`](packages/base.md) | type sizes, spaces, alignment, quotations: for a poster or a card, without the rest of `document` |
| | [`typefaces`](packages/typefaces.md) | the typeface that packages set their own words in |
| | [`drawing`](packages/drawing.md) | the settings that all drawings follow |
| For writers of packages | [`blocks`](packages/blocks.md) | the space around what stands between paragraphs |
| | [`currentlabel`](packages/currentlabel.md) | what a `\label` names |

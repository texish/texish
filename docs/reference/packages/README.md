# Packages

A package is loaded with `\use{name}` at the beginning of the document. All of these come with texish.

Each link leads to the package's page. Those of `document` and the others that are part of texish itself are here. The rest have
a repository of their own each, at `github.com/texish/<name>`, and its `README.md` is the page: the links are to the version
that this texish comes with, which [`packages/texish.hocon`](../../../packages/texish.hocon) names. In a
[project](../projects.md#packages) these need an entry in the manifest, which `texish add <name>` makes.

The links are set by `tools/docs-commands.zsh --write`; the words are written here.

| For | Package | What it is |
|---|---|---|
| Whole documents | [`document`](document.md) | an article or a report: title, sections, lists, figures, contents, index |
| | [`book`](book.md) | chapters and parts, front matter, covers, running heads |
| | [`letter`](letter.md) | a letter for a window envelope |
| | [`resume`](resume.md) | what someone has done, on a page or two |
| | [`slides`](slides.md) | a talk |
| | [`usfm`](usfm.md) | Scripture from a USFM file |
| Parts of a document | [`bibliography`](bibliography.md) | citations and lists of works, from BibTeX |
| | [`box`](box.md) | framed and tinted boxes that go over pages |
| | [`exercises`](exercises.md) | exercises, with the solutions at the back |
| | [`glossary`](glossary.md) | terms and abbreviations |
| | [`math`](math.md) | theorems, proofs, truth tables |
| | [`units`](units.md) | quantities with their units |
| | [`calendar`](calendar.md) | a month or a year |
| | [`barcode`](barcode.md) | bar codes, QR codes, Data Matrix codes |
| Drawings | [`diagram`](diagram.md) | boxes and the lines between them: flowcharts, automata, trees |
| | [`venn`](venn.md) | Venn diagrams: sets as circles, with regions shaded and marked |
| | [`plot`](plot.md) | curves, points and bars on two axes |
| | [`circuit`](circuit.md) | electronics and logic gates |
| | [`timing`](timing.md) | signals over time |
| | [`railroad`](railroad.md) | the syntax of a grammar |
| | [`chemistry`](chemistry.md) | formulas, reactions, molecules |
| | [`map`](map.md) | maps by longitude and latitude |
| | [`music`](music.md) | staff notation |
| | [`chords`](chords.md) | chord boxes for the guitar |
| | [`chess`](https://github.com/texish/chess/blob/v1.0.0/README.md) | games and positions |
| What the others share | [`base`](base.md) | type sizes, spaces, alignment, quotations: for a poster or a card, without the rest of `document` |
| | [`typefaces`](typefaces.md) | the typeface that packages set their own words in |
| | [`drawing`](drawing.md) | the settings that all drawings follow |
| For writers of packages | [`blocks`](blocks.md) | the space around what stands between paragraphs |
| | [`currentlabel`](currentlabel.md) | what a `\label` names |

# Packages

A package is loaded with `\usepackage{name}` at the beginning of the document. All of these come with texish.

Each link leads to the package's page. Those of `document` and the others that are part of texish itself are here. The rest have
a repository of their own each, at `github.com/texish/<name>`, and its `README.md` is the page: the links are to the version
that this texish comes with, which [`packages/texish.hocon`](../../../packages/texish.hocon) names. In a
[project](../projects.md#packages) these need an entry in the manifest, which `texish add <name>` makes.

The links are set by `tools/docs-commands.zsh --write`; the words are written here.

| For | Package | What it is |
|---|---|---|
| Whole documents | [`document`](document.md) | an article or a report: title, sections, lists, figures, contents, index |
| | [`book`](https://github.com/texish/book/blob/v1.1.0/README.md) | chapters and parts, front matter, covers, running heads |
| | [`letter`](https://github.com/texish/letter/blob/v1.1.0/README.md) | a letter for a window envelope |
| | [`resume`](https://github.com/texish/resume/blob/v1.1.0/README.md) | what someone has done, on a page or two |
| | [`slides`](https://github.com/texish/slides/blob/v1.1.0/README.md) | a talk |
| | [`usfm`](https://github.com/texish/usfm/blob/v1.1.0/README.md) | Scripture from a USFM file |
| Parts of a document | [`algorithm`](https://github.com/texish/algorithm/blob/v1.0.0/README.md) | algorithms in pseudocode, with a float and a list of them |
| | [`bibliography`](https://github.com/texish/bibliography/blob/v1.1.0/README.md) | citations and lists of works, from BibTeX |
| | [`box`](https://github.com/texish/box/blob/v1.1.0/README.md) | framed and tinted boxes that go over pages |
| | [`exercises`](https://github.com/texish/exercises/blob/v1.1.0/README.md) | exercises, with the solutions at the back |
| | [`glossary`](https://github.com/texish/glossary/blob/v1.1.0/README.md) | terms and abbreviations |
| | [`math`](https://github.com/texish/math/blob/v1.1.1/README.md) | theorems, proofs, truth tables |
| | [`todonotes`](todonotes.md) | notes for a draft, in the margin and across the text, which one switch takes away |
| | [`units`](https://github.com/texish/units/blob/v1.1.0/README.md) | quantities with their units |
| | [`calendar`](https://github.com/texish/calendar/blob/v1.1.0/README.md) | a month or a year |
| | [`barcode`](https://github.com/texish/barcode/blob/v1.1.0/README.md) | bar codes, QR codes, Data Matrix codes |
| Drawings | [`diagram`](https://github.com/texish/diagram/blob/v1.1.0/README.md) | boxes and the lines between them: flowcharts, automata, trees |
| | [`venn`](https://github.com/texish/venn/blob/v1.1.0/README.md) | Venn diagrams: sets as circles, with regions shaded and marked |
| | [`plot`](https://github.com/texish/plot/blob/v1.1.0/README.md) | curves, points and bars on two axes |
| | [`circuit`](https://github.com/texish/circuit/blob/v1.1.0/README.md) | electronics and logic gates |
| | [`timing`](https://github.com/texish/timing/blob/v1.1.0/README.md) | signals over time |
| | [`railroad`](https://github.com/texish/railroad/blob/v1.1.0/README.md) | the syntax of a grammar |
| | [`chemistry`](https://github.com/texish/chemistry/blob/v1.1.0/README.md) | formulas, reactions, molecules |
| | [`map`](https://github.com/texish/map/blob/v1.1.0/README.md) | maps by longitude and latitude |
| | [`music`](https://github.com/texish/music/blob/v1.5.0/README.md) | staff notation |
| | [`chords`](https://github.com/texish/chords/blob/v1.1.0/README.md) | chord boxes for the guitar |
| | [`chess`](https://github.com/texish/chess/blob/v1.1.0/README.md) | games and positions |
| What the others share | [`base`](base.md) | type sizes, spaces, alignment, quotations: for a poster or a card, without the rest of `document` |
| | [`typefaces`](typefaces.md) | the typeface of the headings |
| | [`drawing`](drawing.md) | the settings that all drawings follow |
| For writers of packages | [`blocks`](blocks.md) | the space around what stands between paragraphs |
| | [`currentlabel`](currentlabel.md) | what a `\label` names |

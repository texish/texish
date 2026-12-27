# Styling

How the look of a document is changed, for those who style a book and for those who write packages. An element is
anything a package sets that has a name: a section, a quotation, a caption, the title of a plot. Each is in three parts:

1. **What it does**, in its command: `\section` numbers, marks, lists, bookmarks and keeps the heading with its text. No
   document redefines it.
2. **Its layout**: one macro that is given the pieces and arranges them.
3. **Its settings**: typeface and colour, the space above and below, and the like.

A document changes the third often, the second when it wants another design, and the first never.

## The names

The name of the element comes first and the part last, always spelled out, so a name can be guessed.

| Name | Made with | What it is |
|---|---|---|
| `\sectionstyle` | `\def` | how the letters look: `\font`, `\color`, the leading. It takes nothing and sets nothing |
| `\sectionnumberstyle` | `\def` | the same for one piece, set over the element's own style |
| `sectionabove`, `sectionbelow` | `\set` | the space around the element, which may stretch: `{14pt plus 3pt}` |
| `sectionnumbersep` | `\set` | the space after a piece, before the next: here after the number |
| `quoteindent` | `\set` | how far it is set in from the margins around it |
| `indexentryhang` | `\set` | how much further in its run-over lines are |
| `\sectionlayout num title` | `\def` | the arrangement of its pieces |
| `\quoteopen`, `\quoteclose` | `\def` | the layout of an environment: what is set over its text and under it |
| `\chaptername` | `\def` | a word the package prints itself, for another language |
| `boxfill`, `boxrulecolor` | `\set` | the colour of an area, and of a line or a drawing |
| `boxrule`, `boxpad`, `boxradius` | `\set` | the thickness of a rule, the room inside a frame, the radius of its corners |

What is a measure or a colour is a variable, made with `\set`. What sets something, or changes how things are set, is a
macro, made with `\def`. There is no `…font`, `…size` or `…format`: typeface, size and ink are one thing to whoever
chooses them, and are in the style.

An element that is a variant of another follows it until it is set itself: `\def quotationstyle {\inplace\quotestyle}`,
`\def quotationabove {\quoteabove}`. That is how `\headingfont` follows `\docfont`. The `\inplace` lets what the other style
sets hold here too: a macro run without it ends with what it has set, but for fonts, colors and the parameters of the page.

## Layouts

```texish
\def sectionlayout num title {
  \leftline{\sectionstyle\if {given(num)}{\sectionnumberstyle\num}\hskip\sectionnumbersep\fi\title}
}
```

**Every heading's layout is given the same two pieces, the number and the title**, in every package and at every level,
so one design serves them all. The number is as it is to be printed, without a word or a stop. It is empty where the
heading has none (`\section*`, a preface), and `\if {given(num)}…\else…\fi` asks. It is empty and not left out, since a macro
that may be given one piece or two would have to be written twice. The run-in `\paragraph` has the same two, though it has
no numbers.

`given` looks at the value of the piece. For a piece that may hold a footnote, a subtitle or the source
of an epigraph, `\ifwritten` asks the same of what is written there, and the footnote is set once.

**The pieces come without their style**, and the layout names it, in the box or group it puts them in. A style that the
package set around the layout would also change the leading above the heading, and so its place on the page.

**The package keeps its promises whatever the layout does.** It sets the layout in a group and in `\keeptogether`, and does
the marks, contents entry and bookmark after it. So a layout may use many lines, rules, and space at its end. No page ends
in it or between it and the text, what it sets ends with it, and a bookmark leads to its first line. A layout does not
write `\nobreak`, `\mark` or `\label`.

A design for several levels is one macro that each calls:

```texish
\def ruled style num title {
  \leftline{\style\if {given(num)}\num\quad\fi\title}
  \vskip 3pt
  \hrule
}
\def sectionlayout num title {\ruled{\sectionstyle}{\num}{\title}}
\def subsectionlayout num title {\ruled{\subsectionstyle}{\num}{\title}}
```

**An environment's layout is in two halves**, `…open` and `…close`, because its text cannot be handed over as a piece: it
may be pages long, and hold a listing that has to be read as it is written. Both are run inside the space above and below,
where the margins and the style hold already. `…open` is given the pieces known by then, such as a theorem's name, number
and note. The style of an environment is run before anything of it is set, so it may change the other settings too.
It is run before the indents are worked out too, and those are plain lengths, so `\centering` in a style is lost. A quotation
is centred in its `…open`: `\set leftskip {30 plus 1fil}`, and the same for `rightskip`.

Run-in headings begin the paragraph that the text goes on in, so `\section` cannot be made to run in by its layout alone;
`\paragraph` is the heading that does.

## Adding to a style

```texish
\use{document}
\addto sectionstyle {\color{navy}}
\addto sectionlayout {\vskip 3pt\hrule}
```

`\addto` puts code at the end of a macro and leaves the rest of it. Two packages that both do so both have their way, and
where they disagree the later one holds, as it is set last. The code may name the parameters of the macro, as the pieces of
a layout. It lasts to the end of the group. A misspelt name is an error, where `\def` would define a macro nobody uses.

`\let\old\sectionstyle` and then `\def sectionstyle {\inplace\old\color{navy}}` works once. Done twice with the same name `\old`,
the style calls itself without end, and neither of two packages can know what name the other took. That is why there is a
command, and since a macro cannot reach into another's body it is one of the engine's.

## Styles by context

Definitions end with their group, and an element's style is run in the group of the element. So a style says how other
elements look inside its own:

```texish
\use{document}
\use{box}
\addto boxstyle {\addto quotestyle {\itshape}}
```

A quotation in a box is in italics and others are not, with nothing new to learn. The same goes for one place in a
document: `{\addto sectionstyle {\color{navy}} … }`.

Two things groups do not give. An element cannot ask what comes before or after it ("a paragraph after a quotation"), only
what it is in. And what is set later, a running head or a folio, has the style that holds when its page ships. Neither has
been wanted enough to build something for.

A quotation in a quotation is not styled again, or each would be smaller than the one it is in.

## Kinds

Where a document makes its own elements, as `\newtheorem{lemma}` and `\newboxkind{warning}` do, the kind has one name of
its own, `\lemmastyle`. It is run after the family's `\theoremstyle` and before anything is set, so it may change any
setting of the family for that kind:

```texish
\def lemmastyle {\set theoremabove {12pt}\def theoremheadstyle {\upshape\scshape}}
```

The `\upshape` is there because the head's style is set over that of the text, which is italic. `\newtheorem{theorem}` has
no style of its own, since its name is the family's.

It need not exist. A package runs it with `\inplace{\cat{\env}{style}}`, which runs the macro whose name it works out, and
nothing where there is none. Every style and every `\…open` is run with `\inplace`, `\inplace\boxstyle`: what it sets then
holds for the element, where another macro's settings end with the macro.

## Themes

A theme is a file of such definitions beside the document, and `\use{mytheme}` is the whole of using it:

```texish
\use{book}

\def headingfont {cinzel}
\addto sectionstyle {\color{navy}}
\def chapterlayout num title { … }

\whenused{box}{
  \set boxrule {0pt}
  \addto boxtitlestyle {\color{navy}}
}
```

**It loads what it cannot do without.** A package is loaded once, so `\use{book}` in the theme does nothing where the
document has it already, and otherwise puts the package where it must be, ahead of what restyles it. So the theme may stand
before the document's packages or after them.

**It styles the rest in `\whenused`**, which runs its code when that package has been loaded: at once if it has, or else
straight after it is. If it never is, nothing happens. Without it the package's own definitions would replace the theme's
where it came later, and `\addto` would find nothing to add to where it came first.

What the document says after `\use{mytheme}` holds over the theme. Of two themes the later holds.

Packages could have been made to leave alone what is defined already. But then the order of packages would matter in
another way, as `book` replaces the title styles of `document`, and a theme could only replace a style and never add to
one. `\docfont` and `\headingfont` alone may be set before anything is loaded.

## What the engine has for it

Three small commands, each of general use: `\addto`, `\whenused` and `\inplace`. All else is macros. A macro can do none of
the three: it cannot reach the body of another, does not know what is loaded, and cannot let what another sets outlast it.

## Beside other systems

- **LaTeX.** Its own `\@startsection` puts style and behaviour in one call of six arguments. titlesec parts them, but with
  a shape chosen from a list, and KOMA-Script has an interface per kind of element (`\setkomafont`, `\RedeclareSectionCommand`).
  Taken: the vocabulary, KOMA's `\addtokomafont` for `\addto`, and the newer templates' division between what an element does
  and how it is laid out. Left: a separate interface for each package.
- **ConTeXt** has `\setuphead[section][style=…, before=…, command=…]`, the same keys for every element. That regularity is
  what the names here are for. Left: the keys themselves. A name of a macro or a variable is as regular, and `\def`, `\set`,
  `\let` and groups all work on it already.
- **Typst** has `set` for settings and `show` for replacing a layout, and rules that end with their block. Taken: settings
  and layout as two things, one way for all elements, themes as plain code. Left: `show` rules that match by pattern, for
  which an element would have to be a value that is styled after it is made, and texish sets things as it reads them.

## For whoever writes or converts a package

- Give every element that has type a `…style`, a `…layout` if it has pieces, and settings for each measure that is written
  into a macro as a number. A drawing (a chart, a chess board) has styles, colours and measures, and mostly no layout.
- Take the typeface in a style from `\docfont` or `\headingfont`. A package that needs the height of its type measures the
  text it has set, and does not keep the size apart.
- Set the element in a group. In an environment run the style first.
- Build a heading from `\headinglabel`, `\headingset`, `\headingend` of `document`, which hold the promises above.
- Set a title once. Measure it with `\widthof`, give what names it elsewhere `\currentlabelname`, and print it a second time
  in `\reprint`: a footnote, a label or an index entry in it is then there once.
- Names used only inside the package must not look like these. `box` has a `\boxopen` that begins every box and has to give
  the name up.
- Test each part alone: that it changes what it says and that numbers, contents, bookmarks and marks stay.
- With nothing styled, the pages must be as they were.

## Drawings

The package `drawing` holds the settings that all drawings follow, and the packages that draw load it as they are converted.
Each has settings of its own beside these, `\def circuitcolor {\drawingcolor}`, which follow until they are set.

| Name | Is |
|---|---|
| `drawingcolor` | the ink of lines; `auto` is the color of the text |
| `drawingfill` | the color of areas; `auto` is a tint of the page |
| `drawingrule` | the thickness of lines, `1pt` |
| `drawinggap` | the distance from thing to thing, `2.5em` |
| `drawingpad` | the room between words and the border around them, `0.8em` |
| `drawinghalosize` | how far the halo around a word that stands on lines reaches out from its letters, `1.2pt` |
| `\drawingstyle` | the words in a drawing; empty, so they are as the text around it |
| `\drawinglabelstyle` | the labels of lines and axes, 0.85 of that size |

A package draws with `\drawingInk{\circuitcolor}` and `\drawingPaint{\circuitfill}`, which give the colors that `auto` stands for.

`\levelwords at:above align:left {x}{y}{\drawinglabelstyle}{words}` sets words in a drawing on a baseline that does not
depend on their letters, so that those in a row stand on one line. `at:` says what of them is at y, `align:` what is at x, and
`\\` parts their lines.

**Sides** are `above`, `below`, `left` and `right`, and the corners `above-left`, `above-right`, `below-left` and `below-right`, for
every anchor, point of a border and loop: `\at anchor:above-right`, `(a.below 24)`, `loop:left`. The baseline has `baseline`,
`baseline-center` and `baseline-right`. The compass is left to the package `map`, where it is a direction: the window of `\drawmap west: south: east: north:`.

## Every name, and what it becomes

Old names are not kept: nothing is released, and two names for one thing are two to learn. The names LaTeX has too are kept
where they fit the pattern (`marginparsep`, `marginparwidth`, `\chaptername`, `\partname`, `\proofname`), and not otherwise.

**Done: `base`, `document`, `book`, `box`, `math`, `glossary`, `exercises`, `bibliography` and `usfm`, the drawing
packages named in this table, `music`, `chords`, `chess` and `calendar`.**

| Now | Becomes |
|---|---|
| `quotetopsep` | `quoteabove`, `quotebelow` |
| none | `centerabove`, `centerbelow`; `flushleftabove`, `flushleftbelow`, `flushrightabove`, `flushrightbelow` that follow them |
| `quoteindent`, `quotationindent`, `\quotestyle` | the same; new `\quoteopen`, `\quoteclose`, and all five for `quotation` |
| (none) | `\rubystyle`, new: a reading over characters, over the type of these |
| (none) | `verse`, new: `\versestyle`, `verseabove`, `versebelow`, `\verseopen` and `\verseclose` follow those of `quote`; `verseindent`, `verserunoverindent`, `versestanzasep` |
| `\sectionstyle`, `\subsectionstyle`, `\subsubsectionstyle` | the same; new `…numberstyle`, `…above`, `…below`, `…numbersep`, `…layout` |
| `\chapterstyle`, `\chapternumberstyle`, `\chaptername` | the same; new `chapterabove`, `chapterbelow`, `chapternumbersep`, `\chapterlayout` |
| `\partstyle`, `\partnumberstyle` | the same; new `partabove`, `partbelow`, `partnumbersep`, `\partlayout`, `\partname` |
| `paragraphskip`, `subparagraphskip` | `paragraphabove`, `subparagraphabove`; new `…titlesep`, `…layout` |
| `\paragraphstyle`, `\subparagraphstyle` | the same |
| `\headingmeta` | `\headinglabel`, `\headingset`, `\headingend` |

**`document`, the rest.** `tablelist…` follows `figurelist…`, as `quotation…` follows `quote…`.

| Now | Becomes |
|---|---|
| `\titlestyle`, `\subtitlestyle`, `\authorstyle`, `\datestyle` | the same; new `titlesep`, `subtitlesep`, `authorsep`, `titleblockabove`, `titleblockbelow`, `\titleblocklayout title subtitle author date`. `subtitlesep` is the space before the author, with a subtitle or without |
| `\abstractheadingstyle`, `\abstractstyle` | the same; new `\abstractname`, `abstractindent`, `abstractabove`, `abstractbelow`, `abstractheadingsep`, `\abstractopen name`, `\abstractclose` |
| `\footlinestyle` | the same; `\footline` and `\headline` are the layouts |
| `\tocformat`, `\tocindent` | the elements `contentspart`, `contentschapter`, `contentssection`, `contentssubsection`, `contentssubsubsection`, each with `…style`, `…above`, `…indent`, `…numbersep` and `…layout num title page`. `\contentsformat` chooses among them. New `contentspagesep` and `contentspagemargin`, for all of them. `\tocentry` is `\contentsentry`, and `\chapter* toc:on` is `\chapter* contents:on` |
| `\lofformat`, `\lotformat` | `\figurelistlayout`, `\tablelistlayout`, `num title page`, each with `…style`, `…above`, `…indent` and `…numbersep`. `\figurelistformat` and `\tablelistformat` are what the engine calls. A list has this one name everywhere: `\addcontentsline{figurelist}…`, `\listentries{figurelist}` |
| `\tableofcontentstitle`, `\listoffigurestitle`, `\listoftablestitle` | `\contentsname`, `\listoffiguresname`, `\listoftablesname` |
| `\indextitle`, `\glossarytitle`, `\bibname` | `\indexname`, `\glossaryname`, `\bibliographyname` |
| the words `Section`, `Figure`, `Table`; `see`, `see also` | `\sectionname`, `\subsectionname`, `\subsubsectionname`, new `\appendixname`, `\itemname` and `\footnotename`, `\figurename`, `\tablename`; `\seename`, `\seealsoname` |
| `\dropcaptext t` | `\dropcaptextstyle`; new `\dropcapstyle`, `dropcaplines`, `dropcapsep`, `dropcapwordsep` |
| `listtopsep`, `sublisttopsep` | `listabove`, `listbelow`, `sublistabove`, `sublistbelow` |
| `listitemsep`, `sublistitemsep` | `itemsep`, `subitemsep` |
| `listindent` | the same |
| `labelsep` | `itemlabelsep` |
| `\itemlabelstyle` | `\descriptionlabelstyle`; `\itemlabelstyle` is then for bullets and numbers |
| `\labelitemi` to `iv`, `\labelenumi` to `iv` | `\itemizelabeli` to `iv`, `\enumeratelabeli` to `iv` |
| `abovecaptionskip` | `captionabove`; new `captionbelow`, and `tablecaptionabove`, `tablecaptionbelow` that follow them. A caption at the top of its float has no space above it, and one at the foot none below |
| `\makecaption t` | `\captionlayout name num title`; new `\captionstyle`, `\captionnumberstyle` |
| `marginparwidth`, `marginparsep`, `\marginparstyle` | the same; new `marginparabove`, the least space between two notes |
| `indexindent`, `indexhang`, `\indexformat` | `indexentryindent`, `indexentryhang`, `\indexentrylayout level term pages`; new `\indexentrystyle` |
| `\indexgroupstyle`, `\indexgroup g` | `\indexgroupstyle`, `\indexgrouplayout letter`; new `indexgroupabove`, and the words `\indexsymbolsname`, `\indexnumbersname`, `\indexothername`, and `\indexlevelsep`; for the note over any list `\headnotestyle`, `\headnotelayout text`, `headnotebelow` |

**`book`, the rest.**

| Now | Becomes |
|---|---|
| `\halftitlestyle`, `\halftitlesubtitlestyle`, `\copyrightpagestyle`, `\headlinestyle`, `\tocpartstyle` | the same, the last as `\contentspartstyle`; new `\halftitlelayout title subtitle`, `halftitleabove`, `halftitlebelow`, `halftitlesep`; the copyright page's indent and paragraph space go into its style |
| `\foliostyle n` | `\folionumber n`: it says which numerals, and not how they look |
| `\dedicationfont t`, `dedicationdrop` | `\dedicationstyle`, `dedicationabove`, which is a length and no fraction |
| `\epigraphfont t`, `\epigraphsourcefont s` | `\epigraphstyle`, `\epigraphsourcestyle` |
| `epigraphskip`, `epigraphwidth` | `epigraphbelow`, `epigraphwidth`; new `epigraphtextsep`, `\epigraphlayout text source` |
| the head of a page written into `\headline` | `\runninghead`, the layout of the head on every page but the one a chapter or a part opens on, which has none; `\headline` chooses |
| rectos for every chapter and part | `chapterside`, `partside`: `right` or `any`, the next page |
| the space of a part above the back matter in the contents | `contentsendmatterabove`, above the first appendix or chapter of the back matter in a book with parts |
| `\frontcover[background][bleed]{…}` | `\frontcover[background]{…}`; the bleed is `\geometry bleed:`, and the drawing reads `coverbleed`, `coverwidth`, `coverheight` |
| | new `\coversheet`, `\spine[background]{…}`, which reads `spinelength` and `spinewidth`; `\barcodearea content` with `barcodewidth`, `barcodeheight`, `barcodesep`, `barcodefill` |

`\sectionsnumbered`, of `document`, is 1 where sections have numbers and 0 where they have none but are in the contents all the
same. `book` makes it 0 in a chapter without a number. `\def sectionsnumbered {0}` has a whole document so.

**Listings.** New: `\codenumberstyle`, `codenumbers` (`none`, `inside`, `outside`), `codenumberfirst`, `codenumberstep`,
`codenumbersep`, `codemarkfill`, and the same with `verbatim`; `\codelinename`; `\listingname`, `listingabove`, `listingbelow`,
`listingcaptionabove`, `listingcaptionbelow`; for the list, `\listingliststyle`, `listinglistabove` and so on, which follow those of `figurelist`.

**Tables of data.** New: `\datatableheadingstyle`, the look of the headings that `\datatable` sets.

**Tables over pages.** New: `longtableabove`, `longtablebelow`; its caption has the space of any table's, `tablecaptionabove` and `tablecaptionbelow`; the line over
the head on each page after the first, `\continuedlayout name num`, `\continuedstyle`, `continuedbelow` and the word
`\continuedname`; the line at the foot of each page before the last, `\tobecontinuedlayout`, `\tobecontinuedstyle`,
`tobecontinuedabove` and `\tobecontinuedname`. A word that is empty leaves its line out.

**Pages for a printer, and pages on their side.** Commands of the engine, for every document:

| Command | What it does |
|---|---|
| `\geometry bleed:3mm` | keeps what is drawn up to that far beyond the edges of the page, on a sheet that much larger. Nothing on the page moves. It has to come before the first page, as `innerbleed:` and `marks:` have to |
| `\geometry innerbleed:3mm` | the same at the spine of a document printed on both sides, which else has none |
| `\geometry marks:on` | marks on the sheet where it is to be cut, and where a cover is to be folded |
| `\geometry turnpages:on` | a PDF shows the pages of `\landscape` turned, for reading on a screen; not with a bleed or marks |
| `\picture width:… height:… cut:0pt {…}` | does not draw what is outside the picture, or further outside it than the length given, and does not warn of it |
| `\landscape{…}` | content on pages of its own that lie on their side, for what is wider than it is high. The text around it goes on filling the page, and the turned pages come next; their head and foot stay upright |

**Packages of text.**

| Package | Now | Becomes |
|---|---|---|
| `box` | `boxbg`, `boxtitlebg` | `boxfill`, `boxtitlefill` |
| | `\boxtitleformat t`, `boxtitlecolor` | `\boxtitlestyle` |
| | `boxparindent`, `boxparskip` | into `\boxstyle`; a kind made with `\newboxkind{rule}` has `\rulestyle` |
| | `\boxkindtitle heading num title` | `\boxtitlelayout name num title`, for every title: a framed box gives it no name or number |
| | `boxabove`, `boxbelow`, `boxrule`, `boxrulecolor`, `boxpad`, `boxradius`, `boxframe` | the same |
| | `\boxopen`, `\boxclose` (its own) | `\beginbox`, `\finishbox`; `\boxopen` and `\boxclose` are what is set over the text and under it |
| `math` | `theorempreskip`, `theorempostskip` | `theoremabove`, `theorembelow`, and `proofabove`, `proofbelow` that follow them |
| | `\theoremstyle{remark}` | an option, `\newtheorem style:remark …`, freeing `\theoremstyle` for the text; a kind has `\lemmastyle` |
| | the heading written into it | `\theoremheadstyle`, `\theoremopen name num note`, `\theoremclose`; `\proofstyle`, `\proofheadstyle`, `\proofopen note`, `\proofclose`, `\qedsymbol` |
| `glossary` | `\glsformat w`, `\glsfirstformat w` | `\termstyle`, `\termfirststyle` |
| | `\gls`, `\glspl`, `\Gls`, `\Glspl`; `\acrshort`, `\acrlong`, `\acrfull` and `…pl`; `\glsresetall`; the label `gls:key` | `\term`, `\terms`, `\Term`, `\Terms`; the same with `form:short`, `long`, `full`; `\resetterms`; `term:key` |
| | `glossaryskip`, `glossaryhang`, `\glossaryformat` | `glossaryentryabove`, `glossaryentryhang`, `\glossaryentrylayout word text pages`; new `\glossaryentrystyle`, `\glossarytermstyle`, `glossarytermsep`, and for headings `glossarygroups`, which is `on` or `off`, `glossarygroupabove`, `\glossarygroupstyle`, `\glossarygrouplayout letter` |
| | the words `First used on page`, `Page`, `Pages`; `\glossarypagenote key pages` | `\glossaryfirstusename`, `\glossarypagename`, `\glossarypagesname`; `\glossarypagenote pages` |
| `exercises` | `\solutionsgroupformat name num title` | `\solutiongrouplayout name num title`; new `\solutiongroupstyle`, `solutiongroupabove`, `solutiongroupbelow` |
| | `\solutionformat num lbl`, `\solutionmarker lbl` | `\solutionlayout name num label`, `\solutionmarkerlayout label`; new `solutionabove`, `solutionlabelsep`, `\solutionstyle`, `\solutionnumberstyle`, `\solutionmarkerstyle` |
| | the words `Exercise`, `page`, `Solution on page` | `\solutionexercisename` (what the exercise is called, else `\exercisename`), `\solutionpagename`, `\solutionmarkername` |
| `bibliography` | `\bibitemskip`, `bibhang` | `bibliographyentryabove`, `bibliographyentryhang`; new `\bibliographyentrystyle`, `bibliographyentryindent`, `\bibliographyentrynumberstyle`, `bibliographyentrynumbersep` |
| | `\bibannotationskip`, `bibannotationindent`, `\bibannotationstyle` | `bibliographyannotationabove`, and the others the same |
| | `\bibliographystyle` | `\citationscheme`: it chooses how works are cited, and is no style |
| | the brackets written into the citations | `\citationopen`, `\citationclose`; new `\citationstyle` |
| | `\bibformatauthors`, `…title`, `…year`, `…backref pages`, `…annotation a` | `\bibliographyauthorslayout names`, `\bibliographytitlelayout title`, `\bibliographyyearlayout year`, `\bibliographybackreferencelayout pages`, `\bibliographyannotationlayout text`; new `\bibliographyentrylayout num`, `\bibliographyentrynumberlayout num` |
| | `\bibformatarticle`, `…book`, `…incollection`, `…thesis`, `…publisher`, `…links` | `\bibliographyarticlelayout`, `\bibliographybooklayout` and so on, which read the entry from `bibliographywork`; new `\bibliographyinbooklayout`, `\bibliographyreportlayout`, `\bibliographyweblayout`, `\bibliographymisclayout`, `\bibliographypeoplelayout`, `\bibliographyvolumelayout`, and for notes `\bibliographynotelayout`, `\bibliographyshortnotelayout` |
| | the stops, the quotation marks and the words written into them | `\bibliographyadd{sep}{text}`, `\bibliographyunit{text}`, `\bibliographyquoted{sep}{text}`, which set what is before a piece; `\bibliographyquoteopen`, `\bibliographyquoteclose`; `\bibliographyeditedbyname`, `\bibliographyinname` and so on; `\citationsep`, `\citationyearsep`, `\citationnotesep` |
| | `\printbibliography[all annotations backrefs][Title]`, `\citationscheme[citation]{numeric}` | `\printbibliography works:all annotations:on backreferences:on [Title]`, `\citationscheme order:citation {numeric}` |
| | the prefix `bib` of settings, layouts and words, as in `bibmaxnames`, `\bibandname` | `bibliography`; `bibcitenames` is `citationnames`. Yes and no are `on` and `off`; the label `bib:key` is `work:key` |
| | the faces written into them | `\bibliographyauthorsstyle`, `\bibliographytitlestyle`, `\bibliographyparttitlestyle`, `\bibliographylinkstyle` |
| `usfm` | fonts written into `\usfms`, `\usfmmt` and the others; `\usfmversestyle` | `\usfmsstyle`, `\usfmmtstyle` and so on, by the marker, those of words and notes too; `\usfmversestyle` the same |
| | the spaces written into them | `usfmsabove`, `usfmsbelow` and so on; `usfmsubmt…` for the subtitles, `\mt2` and the rest |
| | `\usfmfamily`, `usfmqbase`, `usfmqstep` | `\docfont`, and `\headingfont` for titles and headings; `usfmqindent`, `usfmqlevelindent` |
| | the indents written into `\usfmpi`, `\usfmli` and the others | `usfmpiindent`, `usfmliindent`, `usfmphindent`, `usfmipiindent`, `usfmiliindent`, `usfmioindent`; `usfmpindent` for the first line of a paragraph |
| | `\usfmchapfig` | `\usfmclayout num`; new `\usfmcstyle`, `usfmcabove`, `usfmclines`, `usfmcsep` |
| | `\usfmversenum n` | `\usfmverselayout num`; new `usfmverseraise`, `usfmversesep` |
| | the footnote's font and caller, the look of a figure | `\usfmfootnotestyle`, `\usfmxrefstyle`, `\usfmcallerstyle`; `\usfmfiglayout file width caption`, `\usfmfigcaptionstyle`, `usfmfigcaptionabove` |
| | `\usfmcenter`, `\usfmleftpar` in the styles of headings | `usfmmtalign`, `usfmsalign` and so on, by the marker: `left`, `center` or `right`; they still work in a style |
| | no setting for how far a run-over line is in | `usfmqhang`, `usfmlihang`, `usfmilihang`, `usfmiohang`, `usfmphhang` |
| | no indent for a text in the text | `usfmpmindent`, `usfmmiindent` |
| | the color written into `\usfmwjstyle` | `usfmwjcolor`; `usfmredletter` |
| | a macro defined as nothing, to leave something out | `usfmnotes`, `usfmxrefs`, `usfmverses`, with `usfmintro` and `usfmfigures`; `usfmragged`, `usfmnotesby` |
| | no label for chapters, no range of verses | `\usfmcllayout label num`, `\usfmclstyle`, `usfmclalign`, `usfmclabove`, `usfmclbelow`; `\usfmrangelayout chapter verse tochapter toverse`; `\usfmcalayout num`, `\usfmvalayout num` |

**`letter` and `resume`**, new. Each piece of a letter has a style: `\letternamestyle`, `\lettersenderstyle`,
`\letteraddressstyle`, `\letterreturnstyle`, `\letterdatestyle`, `\lettersubjectstyle`, `\letterclosingstyle`,
`\letternotesstyle` and `\letterheadstyle`. Where the pieces of the first page stand is measured from the edges of the paper,
since the envelope is: `lettersendertop`, `letteraddresstop`, `letteraddressbottom`, `letteraddresswidth`, `lettersideleft`,
`lettertexttop`. They follow `letterenvelope`, `auto`, `american`, `din` or `none`, until they are set. `letterfolds` puts marks at the
edge. The later pages have `\letterheadlayout to date page last`, and the words are `\letterpagename`, `\letterofname`,
`\letterenclosuresname` and `\lettercopiesname`.

A resume has `\namestyle`, `\contactstyle`, `\sectionstyle`, `\entrytitlestyle`, `\entryplacestyle`, `\entrydatesstyle` and
`\resumeheadstyle`, the layouts `\entrylayout title place` and `\resumeheadlayout name page`, the column of the dates,
`resumedateswidth` and `resumedatessep`, the line under a heading, `sectionrule`, `sectionrulecolor` and `sectionrulesep`, the spaces
`entryabove`, `entrylineabove` and `entrytextabove`, and `resumekeep`, the number of lines up to which an entry is not parted.

**Packages of drawings.** A size goes into the style beside it, an ink ends in `color` and an area in `fill`. Measures of
the drawing itself (`diagramwidth`, `chordcw`) are no part of this and may keep their names.

| Package | Now | Becomes |
|---|---|---|
| `diagram`, `flowchart`, `automaton`, `er` | four packages | `\use{diagram}`, with `\diagram`, `\flowchart`, `\automaton` and `\entitydiagram` |
| | `dgface`, `dgfont`; `dglabelface`, `dglabelfont`; `dglabelgap` | `\diagramstyle`; `\diagramlabelstyle`; `diagramlabelsep` |
| | `dgfill`, `dglinecolor`; the numbers written into the package | `diagramfill`, `diagramcolor`; `diagramrule`, `diagramgap`, `diagrampad`, which follow those of all drawings |
| | `dgminw`, `dgminh`, `dgradius` | `diagramwidth`, `diagramheight`, `diagramradius`; new `diagramdoublegap`, `diagramloopheight`, `diagramhead`, `diagramheadsize` |
| | `dgsubbar`; the distance between states and between entities, and the arrow of the first state | `flowchartbarsep`; `stategap`, `entitygap`, `statestartsize` |
| | `dgslant`, `dgdiamondsx`, `dgdiamondsy`, `dghexcut`, `dgbend` | gone, as the engine has the borders |
| `circuit`, `logic` (now one, `circuit`) | `ckstyle`; `ckcolor`, `cklinewidth` | `circuitstandard`: it is ansi or iec; `circuitcolor`, `circuitrule`, which follow those of `drawing` |
| | `\ckface`, `ckfont`, `\cklabelfont`; `ckpinfont`; `cklabelgap` | `\circuitlabelstyle`, `\circuitsignstyle` for the letter in a meter and the signs of IEC; `\circuitpinstyle`; `circuitlabelsep` |
| | `ckresistor`, `ckinductor`, `ckdiode`, `ckfuse`, `ckswitch`; `ckheight`, `ckplate`, `cksource`, `ckdot`, `ckterminal`, halves | `circuitresistorwidth` and so on; `circuitpartheight`, `circuitplateheight`, `circuitcirclesize`, `circuitjunctionsize`, `circuitterminalsize`, wholes; all in `em` |
| | `ckcapgap`, `ckpitch`, `ckpinlength`; `ckenvelope` | `circuitplategap`, `circuitpingap`, `circuitpinwidth`; `circuitenvelope`, `on` or `off`; new `circuitgap` |
| | `lgwidth`, `lgpitch`, `lglead`, `lgbubble` | `gatewidth`, `gateinputgap`, `gateleadwidth`, `gatebubblesize` |
| `calendar` | `caltitlesize`, `calheadsize`, `caldaysize`, `caltitleink`, `calheadink`, `caltext` | into `\calendartitlestyle`, `\calendarheadstyle`, `\calendardaystyle`, with `\calendarweekendstyle` and `\calendartodaystyle` over it, and `\calendaryearstyle` |
| | `calweekendink`, `caltitlebg`, `calheadbg`, `calgrid`, `caltodayfill`, `calmarkedfill` | `calendarweekendfill`, `calendartitlefill`, `calendarheadfill`, `calendarrulecolor`, `calendartodayfill`, `calendarmarkfill`; new `calendarrule` |
| | `calcw`, `calch`, `caltitleh`, `calheadh`, `calpad` | `calendarcellwidth`, `calendarcellheight`, `calendartitleheight`, `calendarheadheight`, `calendarpad`, in `em`; new `calendarcompactwidth`, `calendarcompactheight`, `calendargap` |
| | `calweekstart`, `calweekend`, `caltoday`, `calmarked` | `calendarweekstart` and `calendarweekend`, with the days by their names; the options `today:` and `mark:` |
| `chess` | `chesscoordsize`, `\chesscoordfont`; `chessmovesize` | `\chesslabelstyle`; `\chessfigurinestyle`, a part of the size of the text; `\chessmovestyle` for the whole of a printed move, `\chessvariationstyle` for one of a variation |
| | `chesslight`, `chessdark`, `chesshighlightink`, `chessborder`, `chesspieceink` | `chesslightfill`, `chessdarkfill`, `chessmarkfill`, `chessrulecolor`, `chesspiececolor`; new `chessrule` |
| | `chesssquare`; `chesscoords`, `chessflip`, `chesshighlight`; `chessfigurines` 1 or 0 | `chesssquaresize`, in `em`; `chesslabels` and `chessview`, options of `\board` too, and its `mark:`; `outline`, `sides` or `letters` |
| `chords` | `chordnamesize`, `chordlabelsize`, `chordfingersize`; `chordnamegap` | into `\chordnamestyle`, `\chordlabelstyle`, `\chordfingerstyle`; `chordnamesep`; new `chordlabelsep`, `chordrule`, `chordnutrule`, `chordmarkrule` |
| | `chordcw`, `chordch`; the radii of dots and rings | `chordstringgap`, `chordfretgap`, `chorddotsize`, `chordmarksize`, `chordmarksep`, in `em`; new `chordstrings`, `chordfrets` |
| `barcode`, with what was `isbn`, `qrcode` and `datamatrix` | `isbndark`, `qrdark`, `dmdark`; `isbnlight`, `qrlight`, `dmlight` | `isbncolor`, `qrcodecolor`, `datamatrixcolor`; `isbnfill`, `qrcodefill`, `datamatrixfill`. They are black and white, and not the ink and the tint of drawings, since a scanner has to read them |
| | `qrecc`, `qrcell`, `qrquiet`, `dmcell`, `dmquiet` | `qrcodecorrection` (`low`, `medium`, `quartile`, `high`), `qrcodecell`, `qrcodequiet`, `datamatrixcell`, `datamatrixquiet` |
| | `\isbndigitstyle`, `\isbnlinestyle` | the same: a plain sans, `\typeface{noto}\sffamily`, in a size that goes with the bars |
| `map` | `\maplabelfamily`, `maplabelsize`, `maplabelshape`; `mapwatershape`; `mapfurnituresize`; `maplabelgap` | `\maplabelstyle`; `\mapwaterstyle`; `\mapfurniturestyle`; `maplabelsep` |
| | `mapsea`, `mapland`; `mapcoast`, `mapriver`, `mapborder`, `maproute`, `mapmarker` | `mapseafill`, `maplandfill`; the others with `color` |
| | `mapink` | `mapfurniturecolor`: it is the ink of the scale bar, the north arrow and the neatline, and of nothing else |
| | `\maplabelfont t`, `\mapfurniturefont t`; `\mapwaterfont t` | the styles; new `\mapwater{lon lat}{name}`, as `\maplabel` |
| | `\mapbounds{w}{s}{e}{n}` before the map; `mapMaxW`, `mapMaxH`; `mapdrawsea`; `mapdotr` | `\drawmap west: south: east: north: width: height: scale: {…}`; `mapwidth`, `mapheight`; `mapsea`, on or off; `mapdotsize` |
| | `\place[east]{lon}{lat}{name}`, `\marker{lon}{lat}`, `\graticule{1}`, `\scalebar{x}{y}`, `\northarrow{x}{y}` | `\place side:right {lon lat}{name}`, `\marker color: {lon lat}`, `\graticule step:1`, `\scalebar km: at:(x,y)`, `\northarrow at:(x,y)`; new `\route color: rule: line:`, `\region fill:`, `maprouterule`, `mapgraticulerule`, `mapframerule`, `mapregionopacity` |
| | `\basemap`, a macro of a coast that was projected beforehand | `\land{coast.geojson}`, `\lakes`, `\rivers`, `\borders` with `fill: color: rule: line:`; new `mapcoastrule`, `mapriverrule`, `mapborderrule`, and `maphalocolor` and `mapwaterhalocolor` for the halos of names, or `halo:` for one |
| `music` | `\musiclyricfont`, `musiclyricsize`; `\musicchordfont`, `musicchordsize`, `musicchordweight` | `\musiclyricstyle`; `\musicchordstyle`; new `\musicchordsignstyle` for the flats and sharps in chord names |
| | `musicfont`, `musiccolor` | the same: `musicfont` is what the notes are drawn from |
| | `musickey`, `musictime`, `musicclef`, `\lyrics{…}` before the score | `\score key: time: clef: lyrics: width: scale: {…}` |
| `plot` | `plottickfontsize`, `plotlabelfontsize`, `plottitlefontsize` | `\plottickstyle`, which follows `\drawinglabelstyle`; `\plotlabelstyle`, `\plotvaluestyle`, `\plotannotationstyle`, `\plotlegendstyle` and `\plotletterstyle`, which follow it; `\plottitlestyle` |
| | `plotareaw`, `plotareah`, `plotml`, `plotmr`, `plotmt`, `plotmb` | `plotwidth`, `plotheight`, of the whole; the margins are measured |
| | `plotPalette`, `plotPaletteLen`; no setting for the ink and the thickness of curves | `plotcolors`; `plotcolor`, `plotfill`, `plotrule`, which follow those of `drawing` |
| | `plotgridcolorminor`, `plotreflcolor`; `plotaxiscolor` | `plotminorgridcolor`, `plotreferencecolor`; the same, with `plotaxisrule` |
| | `plotticklen`, `plotmarkr`, `plotmarkshape`, `plotbarfrac`, `ploterrcap`, `plotbubblemin`, `plotbubblemax` | `plotticksize`, `plotmarksize`, `plotmarks`, `plotbarwidth`, `ploterrorsize`, `plotbubblesmallest`, `plotbubblelargest` |
| | `plotgrid`, `plotclip` of 1 or 0; `plotvalues`, `plotxminor`, `plotzeroaxis`, `plothistbins`, `plottickdec` | `on` or `off`; `\bars values:on`, `\xaxis minor:5 zero:on`, `\histogram bins:9`; the last is not needed |
| `chemistry` | `bondgap`, `doublesep` | `chemistrylettersep`, `chemistrybondsep`; new `\chemistrystyle` for the letters of formulas, `chemistrycolor` and `chemistryrule` for bonds, which follow `drawing`, `chemistrybondwidth`, `chemistrywedgewidth`, `chemistryarrowwidth` |
| `units` | | `\unitsstyle`; `unitssep`, `unitsgroupsep`, `unitstimessep`; `unitsdecimal` for another decimal mark than that of the language, `unitsgroupfrom`, `unitstimes` |
| `slides` | | `\slidestyle`, `\slidetitlestyle`, `\slidefootstyle`, `\slidenotesstyle`; `\slidetitlelayout title`, `\slidefootlayout section num`; the title slide and the sections go by `\titleblocklayout` and `\sectionlayout` of `document` |
| | | `slidefill`, `slidecolor`, `slideaccentcolor`, `slidequietcolor`, `slidepicturecolor`, `slidepicturefill`; `slidesize`, which all sizes go by; `slidewidth`, `slideheight`, `slidemargin`, `slideabove`, `slidebelow`, `slidefootbelow`, `slidetitlesep`, `slideparagraphsep`, `slidecolumngap`; `slideplace` |
| | | `slideoutput`: `screen`, `handout` or `notes`; `sectionslides`; `slidenotespaper`, `slidenotesmargin`, `slidenotessep`, `slidenotesrulecolor` |
| `railroad` | `rrlabelstyle`, `rrterminalstyle`, `rrclassstyle`, `rrtitlestyle` | `\railroadnamestyle`, `\railroadterminalstyle`, `\railroadclassstyle`, `\railroadtitlestyle`, each by itself. Terminals and classes are in the typewriter of the document |
| | `rrlinecolor`, `rrfill`; `rrtermdark`, `rrccdark`; `rrtintl`, `rrtintc`, `rrtinth` | `railroadcolor`, `railroadfill`, which follow those of all drawings; `railroadterminalfill`, `railroadclassfill`; gone |
| | `rrboxh`, `rrpadx`, `rrhgap`, `rrvgap`, `rrcr`, `rrah`; `rrahw`, `rrfork`, `rrloop`, `rrloopx`, `rrmargin`, `rrccpt` | `railroadboxheight`, `railroadpad`, `railroadgap`, `railroadrowgap`, `railroadradius`, `railroadheadsize`; gone, as they follow from these |
| | | new `railroadrule`, `railroadcolumn`, `railroadtitlesep`, `railroadabove`, `railroadbelow`, `railroadbetween` |
| `timing` | `\timinglabelstyle`, `\timingvaluestyle`, `\timingarrowstyle`, `\timingstatestyle` | the same, but `\timingperiodstyle` for the last |
| | `timingcolor`, `timingbusfill`, `timinglinewidth`, `timingrowh`, `timinglabelw`, `timingpad` | `timingcolor`, `timingfill` and `timingrule`, which follow those of all drawings; `timingrowheight`, `timinglabelwidth`, `timinglabelsep` |
| | the map `timingFill`; `timingunknown`, `timingunknownfill`, `timinghatchcolor`, `timinghatchgap` | `timingtints`, a list; the same |
| | | new `timingarrowrule`, `timingheadsize` |

`typefaces` has no names to change.

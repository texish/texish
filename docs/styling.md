# Styling

How the look of a document is changed, for those who style a book and for those who write packages. An element is
anything a package sets that has a name: a section, a quotation, a caption, the title of a plot. Each is in three parts:

1. **What it does**, in its command: `\section` numbers, marks, lists, bookmarks and keeps the heading with its text. No
   document redefines it.
2. **Its layout**: one macro that is given the pieces and arranges them.
3. **Its settings**: how the letters look, their size, weight and colour, the space above and below, and the like.

A document changes the third often, the second when it wants another design, and the first never.

## The names

The name of the element comes first and the part last, always spelled out, so a name can be guessed.

| Name | Made with | What it is |
|---|---|---|
| `\sectionstyle` | `\newcommand` | how the letters look: `\normalfont`, `\fontsize`, `\bfseries`, `\color`. It takes nothing and sets nothing |
| `\sectionnumberstyle` | `\newcommand` | the same for one piece, set over the element's own style |
| `listabove`, `\sectionabove` | `\set` or `\newcommand` | the space around the element, which may stretch: `{14pt plus 3pt}` |
| `\sectionnumbersep` | `\newcommand` | the space after a piece, before the next: here after the number |
| `\quoteindent` | `\newcommand` | how far it is set in from the margins around it |
| `indexentryhang` | `\set` | how far in its run-over lines are |
| `\sectionlayout{num}{title}` | `\newcommand` | the arrangement of its pieces |
| `\quoteopen`, `\quoteclose` | `\newcommand` | the layout of an environment: what is set over its text and under it |
| `\chaptername` | `\newcommand` | a word the package prints itself, for another language |
| `boxfill`, `boxrulecolor` | `\set` | the colour of an area, and of a line or a drawing |
| `boxrule`, `boxpad`, `boxradius` | `\set` | the thickness of a rule, the room inside a frame, the radius of its corners |

What is a measure or a colour is a variable, made with `\set`. A length in `em` or `ex` that is to go by the type where it is used is a macro, as `\sectionabove`, `3.5ex plus 1ex minus .2ex`: a variable would
keep the length that it was where it was set. A document changes either with `\set sectionabove {20pt}`. What sets something, or changes how things are set, is a
macro too. The package makes it with `\newcommand`, and a document that replaces it says `\renewcommand`. There is no `…font`, `…size` or `…format`: typeface, size and ink are one thing to whoever
chooses them, and are in the style.

An element that is a variant of another follows it until it is set itself: `\renewcommand{\quotationstyle}{\inplace\quotestyle}`,
`\renewcommand{\quotationabove}{\quoteabove}`. That is how `\headingfont` follows `\rmfamily`. The `\inplace` lets what the other style
sets hold here too: a macro run without it ends with what it has set, but for fonts, colors and the parameters of the page.

## Styles

**A style says how large and how heavy, and names no typeface**:

```texish
\usepackage{document}
\renewcommand{\sectionstyle}{\normalfont\headingfont\LARGE\itshape}
\renewcommand{\footlinestyle}{\normalfont\fontsize{9}\itshape}
\section{Four beats}
```

`\normalfont` is the start of a style: the main family of the document, upright and in the usual weight, whatever the text around has. So what a package sets follows `\setmainfont` by itself.
`\headingfont` after it goes on in the typeface of the headings, which is the main family until the document says something else.
The size is best one of the commands from `\tiny` to `\Huge`, which bring the distance of the lines with them; `\fontsize{14}{17}` says both itself.

Three things may be wanted, and each has its own way:

| Wanted | Written |
|---|---|
| a document in another typeface | `\setmainfont{EB Garamond}` |
| all headings and titles in one of their own | `\setfontfamily\headingfont{Cinzel}`, or `\renewcommand{\headingfont}{\sffamily}` |
| one element in one of its own | `\addto\titlestyle{\fontspec{Cinzel}}` |

What the document says holds over what a package says, and its `\setmainfont` may stand before the packages or after them. See
[the families of a document](reference/fonts.md#the-families-of-a-document).

## Layouts

```texish
\usepackage{document}
\renewcommand{\sectionlayout}[num, title]{
  {\inplace\sectionstyle\leftpar{\if {given(num)}\headinghang{{\inplace\sectionnumberstyle\num}\hspace{\sectionnumbersep}}\fi\title}}
}
```

**Every heading's layout is given the same two pieces, the number and the title**, in every package and at every level,
so one design serves them all. The number is as it is to be printed, without a word or a stop. It is empty where the
heading has none (`\section*`, a preface), and `\if {given(num)}…\else…\fi` asks. It is empty and not left out, since a macro
that may be given one piece or two would have to be written twice. The run-in `\paragraph` has the same two, though it has
no number unless `secnumdepth` is 4.

`given` looks at the value of the piece. For a piece that may hold a footnote, a subtitle or the source
of an epigraph, `\ifwritten` asks the same of what is written there, and the footnote is set once.

**The pieces come without their style**, and the layout names it, in the box or group it puts them in. What stands in a group with the style, as above, has the
distance of lines of that style above its first line too, so that a title of one line and one of two stand alike. In a box, `\leftline{\inplace\sectionstyle\title}`, the first line keeps the
distance of the text.

**The package keeps its promises whatever the layout does.** It sets the layout in a group and in `\keeptogether`, and does
the marks, contents entry and bookmark after it. So a layout may use many lines, rules, and space at its end. No page ends
in it or between it and the text, what it sets ends with it, and a bookmark leads to its first line. A layout does not
write `\nobreak`, `\mark` or `\label`.

A design for several levels is one macro that each calls:

```texish
\usepackage{document}
\newcommand{\ruled}[style, num, title]{
  \leftline{\style\if {given(num)}\num\quad\fi\title}
  \vspace{3pt}
  \hrule
}
\renewcommand{\sectionlayout}[num, title]{\ruled{\sectionstyle}{\num}{\title}}
\renewcommand{\subsectionlayout}[num, title]{\ruled{\subsectionstyle}{\num}{\title}}
```

**An environment's layout is in two halves**, `…open` and `…close`, because its text cannot be handed over as a piece: it
may be pages long, and hold a listing that has to be read as it is written. Both are run inside the space above and below,
where the margins and the style hold already. `…open` is given the pieces known by then, such as a theorem's name, number
and note. The style of an environment is run before anything of it is set, so it may change the other settings too, and
`\renewcommand{\quotestyle}{\centering}` centers quotations. It is run before the margins are worked out, so a `leftskip` or `rightskip` that it sets is counted from the margin of the text, and one
that is set in `…open` takes the place of the element's own.

Run-in headings begin the paragraph that the text goes on in, so `\section` cannot be made to run in by its layout alone;
`\paragraph` is the heading that does.

## Adding to a style

```texish
\usepackage{document}
\addto\sectionstyle{\color{navy}}
\addto\sectionlayout{\vspace{3pt}\hrule}
```

`\addto` puts code at the end of a macro and leaves the rest of it. Two packages that both do so both have their way, and
where they disagree the later one holds, as it is set last. The code may name the parameters of the macro, as the pieces of
a layout. It lasts to the end of the group. A misspelt name is an error, with `\renewcommand` as with `\addto`.

`\let\old\sectionstyle` and then `\renewcommand{\sectionstyle}{\inplace\old\color{navy}}` works once. Done twice with the same name `\old`,
the style calls itself without end, and neither of two packages can know what name the other took. That is why there is a
command, and since a macro cannot reach into another's body it is one of the engine's.

## Styles by context

Definitions end with their group, and an element's style is run in the group of the element. So a style says how other
elements look inside its own:

```texish
\usepackage{document}
\usepackage{box}
\addto\boxstyle{\addto\quotestyle{\itshape}}
```

A quotation in a box is in italics and others are not, with nothing new to learn. The same goes for one place in a
document: `{\addto\sectionstyle{\color{navy}} … }`.

Two things groups do not give. An element cannot ask what comes before or after it ("a paragraph after a quotation"), only
what it is in. And what is set later, a running head or a folio, has the style that holds when its page ships. Neither has
been wanted enough to build something for.

A quotation in a quotation is not styled again, or with a style that makes it smaller each would be smaller than the one it is in.

## Kinds

Where a document makes its own elements, as `\newtheorem{lemma}` and `\newboxkind{warning}` do, the kind has one name of
its own, `\lemmastyle`. It is run after the family's `\theorembodystyle` and before anything is set, so it may change any
setting of the family for that kind:

```texish
\newcommand{\lemmastyle}{\set theoremabove {12pt}\renewcommand{\theoremheadstyle}{\upshape\scshape}}
```

The `\upshape` is there because the head's style is set over that of the text, which is italic. `\newtheorem{theorem}` has
no style of its own: `\theoremstyle{definition}` is the command that chooses among the looks of the package.

It need not exist. A package runs it with `\inplace{\cat{\env}{style}}`, which runs the macro whose name it works out, and
nothing where there is none. Every style and every `\…open` is run with `\inplace`, `\inplace\boxstyle`: what it sets then
holds for the element, where another macro's settings end with the macro.

## Themes

A theme is a file of such definitions beside the document, and `\usepackage{mytheme}` is the whole of using it:

```texish
\usepackage{book}

\setfontfamily\headingfont{Cinzel}
\addto\sectionstyle{\color{navy}}
\renewcommand{\chapterlayout}[num, title]{ … }

\whenused{box}{
  \set boxrule {0pt}
  \addto\boxtitlestyle{\color{navy}}
}
```

**It loads what it cannot do without.** A package is loaded once, so `\usepackage{book}` in the theme does nothing where the
document has it already, and otherwise puts the package where it must be, ahead of what restyles it. So the theme may stand
before the document's packages or after them.

**It styles the rest in `\whenused`**, which runs its code when that package has been loaded: at once if it has, or else
straight after it is. If it never is, nothing happens. Without it the package's own definitions would replace the theme's
where it came later, and `\addto` would find nothing to add to where it came first.

What the document says after `\usepackage{mytheme}` holds over the theme. Of two themes the later holds.

Packages could have been made to leave alone what is defined already. But then the order of packages would matter in
another way, as `book` replaces the title styles of `document`, and a theme could only replace a style and never add to
one. Only the typefaces may be said before anything is loaded: what the document says of them holds over every package.

## What the engine has for it

Three small commands, each of general use: `\addto`, `\whenused` and `\inplace`. All else is macros. A macro can do none of
the three: it cannot reach the body of another, does not know what is loaded, and cannot let what another sets outlast it.

## Beside other systems

- **LaTeX.** Its own `\@startsection` puts style and behaviour in one call of six arguments. titlesec parts them, but with
  a shape chosen from a list, and KOMA-Script has an interface per kind of element (`\setkomafont`, `\RedeclareSectionCommand`).
  Taken: the vocabulary, KOMA's `\addtokomafont` for `\addto`, and the newer templates' division between what an element does
  and how it is laid out. Left: a separate interface for each package.
- **ConTeXt** has `\setuphead[section][style=…, before=…, command=…]`, the same keys for every element. That regularity is
  what the names here are for. Left: the keys themselves. A name of a macro or a variable is as regular, and `\newcommand`, `\set`,
  `\let` and groups all work on it already.
- **Typst** has `set` for settings and `show` for replacing a layout, and rules that end with their block. Taken: settings
  and layout as two things, one way for all elements, themes as plain code. Left: `show` rules that match by pattern, for
  which an element would have to be a value that is styled after it is made, and texish sets things as it reads them.

## For whoever writes a package

- Give every element that has type a `…style`, a `…layout` if it has pieces, and settings for each measure that is written
  into a macro as a number. A drawing (a chart, a chess board) has styles, colours and measures, and mostly no layout.
- Begin a style with `\normalfont`, that of a heading with `\normalfont\headingfont`, and name no typeface in it. A package with a class of elements that
  may have a typeface of its own makes a command for it, `\providecommand{\signfont}{\rmfamily}`. A package that needs the height of its type measures the
  text it has set, and does not keep the size apart.
- Make the package's own macros with `\newcommand`: it refuses a name that texish or another package has.
- Set the element in a group. In an environment run the style first.
- Build a heading from `\headinglabel`, `\headingset`, `\headingend` of `document`, which hold the promises above.
- Set a title once. Measure it with `\widthof`, give what names it elsewhere `\currentlabelname`, and print it a second time
  in `\reprint`: a footnote, a label or an index entry in it is then there once.
- Names used only inside the package must not look like these: `box` begins every box with `\beginbox`, since `\boxopen` is what a
  document sets over the text.
- Test each part alone: that it changes what it says and that numbers, contents, bookmarks and marks stay.

## Drawings

The package `drawing` holds the settings that all drawings follow, and the packages that draw load it.
Each has settings of its own beside these, `\newcommand{\circuitcolor}{\drawingcolor}`, which follow until they are set.

| Name | Is |
|---|---|
| `drawingcolor` | the ink of lines; `auto` is the color of the text |
| `drawingfill` | the color of areas; `auto` is a tint of the page |
| `drawingrule` | the thickness of lines, `1pt` |
| `\drawinggap` | the distance from thing to thing, `2.5em` |
| `\drawingpad` | the room between words and the border around them, `0.8em` |
| `drawinghalosize` | how far the halo around a word that stands on lines reaches out from its letters, `1.2pt` |
| `\drawingstyle` | the words in a drawing; empty, so they are as the text around it |
| `\drawinglabelstyle` | the labels of lines and axes, 0.85 of that size |

A package draws with `\drawingInk{\circuitcolor}` and `\drawingPaint{\circuitfill}`, which give the colors that `auto` stands for.

`\levelwords[at=above, align=left]{x}{y}{\drawinglabelstyle}{words}` sets words in a drawing on a baseline that does not
depend on their letters, so that those in a row stand on one line. `at` says what of them is at y, `align` what is at x, and
`\\` parts their lines.

**Sides** are `above`, `below`, `left` and `right`, and the corners `above-left`, `above-right`, `below-left` and `below-right`, for
every anchor, point of a border and loop: `\at[anchor=above-right]`, `(a.below 24)`, `loop=left`. The baseline has `baseline`,
`baseline-center` and `baseline-right`. The compass is left to the package `map`, where it is a direction: the window of `\drawmap` has `west`, `south`, `east` and `north`.

## Where the names are listed

The page of each package in [`reference/packages`](reference/packages) has a table of its styles, layouts and settings, with their defaults. Those of sections, lists, quotations, captions, the contents and the index are on the page of
[`document`](reference/packages/document.md#settings-and-styles), and those of chapters, parts and covers on that of [`book`](https://github.com/texish/book/blob/v1.1.0/README.md#settings-and-styles).

Where LaTeX has a name for exactly the same thing, that is the name here too, `marginparsep`, `\chaptername`, `\labelitemi`, `abovecaptionskip`. All others follow the pattern.

# The typefaces of a document

One way to choose them, a design. A document has three families of letters, **the main one, the sans-serif and the monospaced**, and
a math font. One line is enough where a typeface has companions, and each can be chosen by itself:

```texish
\setmainfont{Noto Serif}
```

```texish
\setmainfont{EB Garamond}[Numbers=OldStyle]
\setsansfont{Alegreya Sans}[Scale=MatchLowercase]
\setmonofont{JetBrains Mono}[Scale=MatchLowercase]
\setmathfont{STIX Two Math}
```

**The names of the commands and options are those of LaTeX's packages fontspec and unicode-math**, where texish has the same idea: a name
is arbitrary, and theirs are known. **The model is texish's own.** [Below](#8-beside-fontspec-and-unicode-math) is where it departs
from theirs, and why.

The brackets, with `=` and commas, are those of the whole language ([requests](requests.md#latexs-names-for-what-comes-from-plain-tex-or-latex)).
The page on [styling](styling.md) says what a style and a theme are.

## 1. What follows what without the three families

Tested with texish 0.0.4: which command changes the typeface of what.

| What is set | `\font`, `\typeface` | `docfont` | `headingfont` | `monofont` | `\sfdefault`, `\ttdefault` |
|---|---|---|---|---|---|
| the text, lists, quotations, tables, theorems | yes | | | | |
| footnotes, captions, lines of the contents | yes | | | | |
| words in pictures and drawings, axes and legends of a plot, days of a calendar, the title of a box | yes | | | | |
| `\text` in a formula, the number of an equation | yes | | | | |
| title, headings, the word Contents, `\paragraph`, chapters, the name of a month | | yes | yes | | |
| author, abstract, terms of a `description`, notes in the margin | | yes | | | |
| page numbers, running heads | | yes | | | |
| slides, all of their words | | yes | their titles | | |
| the text of `letter`, `resume`, `usfm` | yes, after `\use` | only before `\use` | | | |
| `\sans`, `\sffamily` | the sans-serif of that typeface, if it has one | | | | only where the typeface around has none |
| `\mono`, `\ttfamily`, `\verb`, `verbatim`, `\url` | the same, monospaced | | | yes | the same |
| `code` | | | | | |
| formulas, with `\mathrm`, `\mathsf`, `\mathtt` and `\sin` | | | | | |

`code` has a setting of its own, `codefont`, and is in JetBrains Mono. Formulas are always in Latin Modern Math.
So a document in EB Garamond needs `\font`, `\def docfont` and `\set monofont`.

Seven things go wrong in it. The design does away with all of them, with piece 2 of the [work](#9-the-work); `tests/typeset/font_families.avin` and
`tests/packages/typefaces/families.avin` have a test for each:

| Input | What happens |
|---|---|
| `\set monofont {jetbrains} {\ttfamily a \rmfamily b}` | b stays in JetBrains Mono. `\serif` in `\mono` and `\normalfont` do not lead back either |
| `\set monoscale {0.5} {\ttfamily a \rmfamily b \ttfamily c}` | b is half as large as the text, and c a quarter |
| `\set monofont {jetbrains} {\ttfamily a \typeface{noto} b}` | b is in Noto Serif without the warning that there is no typewriter in it |
| `\sfdefault{noto} \sans{a}` in Latin Modern | a is in Latin Modern Sans, and nothing is said. The same in Noto |
| `\typeface{alegreyasans} \sans{a}`, and `\sans` on a slide | a is in Latin Modern Sans, in the midst of another sans-serif |
| `\typeface{ebgaramond} \use{document} a` | a is in Latin Modern: the package `base` chooses it anew |
| `\use{letter} \def docfont {ebgaramond} a` | a is in Latin Modern; before the `\use` it would not be |

## 2. The model

**Text is in one of the three families of the document, or in a typeface of its own.** Which of the four it is, is kept, and not
only the name of a typeface. `\rmfamily`, `\sffamily` and `\ttfamily` go to the families, and `\normalfont` to the main one. So the letters
change with the family that they are in, whoever set them, and `\rmfamily` always leads back.

**What each family is** is the first of these that there is:

1. what the document says, `\setsansfont{…}`;
2. what a package or a theme says;
3. the companion of the main typeface. Noto Sans goes with Noto Serif, and Latin Modern Sans and Mono with Latin Modern Roman.
   A main typeface that is itself a sans-serif is its own sans-serif, and a monospaced one its own monospaced;
4. Latin Modern Roman, Sans and Mono.

**A typeface is one design in its weights and slopes, and its description names its companions.** So `lmroman` and `noto`, which now
hold three and two designs, become Latin Modern Roman, Latin Modern Sans, Latin Modern Mono, Noto Serif and Noto Sans. Each can be chosen by
itself, and the main one brings the rest:

```hocon
package { name = "noto", license = "OFL-1.1" }
typeface {
  title = "Noto Serif"
  sans = "notosans"
  faces = [ … ]
}
```

A package of a typeface that you make fills all roles in the same way, with `sans`, `mono` and `math`.

`kind = "sans"` or `"mono"` says there what a typeface is itself, and `"serif"` that it is neither, for a font whose tables are wrong. Without it a
font counts as monospaced where its tables say so, and
as sans-serif where its PANOSE is that of letters for text, with a serif style of 11 to 15. Many fonts leave that empty; for them rule 4 holds. A
typeface is not its own companion: that is what `kind` is for, and a `sans` beside `kind = "sans"` is an error.

A companion may be given by any of its names. One that is not there is an error where it is set. A package names those that texish does not bring in its
own `packages`. Of the typefaces of the project the one with that name is meant, as everywhere. The
style words `sans` and `mono` go [in the end](#9-the-work), since they are names of typefaces then.

**A change for a few words does not change the three.** After `\fontspec{Cinzel}` the letters are in Cinzel; `\textsf` in it is in the
sans-serif of the document, at the same weight and size. **A change for a part of the document is `\setmainfont` in a group.** It
changes the main family and its companions, to the end of the group:

```texish
{\setmainfont{Noto Serif} Here \textsf{this} is in Noto Sans.}
```

`\setmainfont` keeps the size, the weight and the slope. It changes the words that come after it where they are in the main family, and
leaves those of `\fontspec`, as `\setsansfont` changes only what is in the sans-serif.

**Heads, feet and page numbers have the families of the document, outside all groups.** A page may be full in the midst of such a group,
and its number does not change for that.

**A scale belongs to the family.** The text keeps the size that was asked for, and the letters are drawn at that times the
scale of the family that they are in. So there is nothing to undo on the way back. **A companion has the scale of the main family**, `\setmainfont{Noto Serif}[Scale=0.9]`,
since the two are drawn to go together. A family is matched to the main one, upright and in the weight of text, and it does not matter which of
the two is said first; the main one takes a number only. A listing that has a size of its own, `\set codesize {8}`, is drawn at that size. `em` and `ex` are those of the letters as drawn; in
`\fontsize` alone `em` is the size asked for, or `1em` there would make scaled letters smaller.

**What packages set follows by itself.** A style says how large and how heavy, and names no typeface. `\normalfont` is the
start of a style:

```texish
\newcommand{\headlinestyle}{\normalfont\fontsize{9}{11}\itshape}
\newcommand{\sectionstyle}{\normalfont\headingfont\fontsize{14}{17}\bfseries}
```

**A class of elements that may have a typeface of its own has a command for it**, `\headingfont`, `\codefont`, `\verbatimfont`. It is `\rmfamily`
or `\ttfamily` until the document says something else, which may be another of the three or a typeface of its own:

```texish
\renewcommand{\headingfont}{\sffamily}
\setfontfamily\headingfont{Cinzel}
```

For one element there is its style: `\addto\titlestyle{\fontspec{Cinzel}}`.

## 3. The commands

| Command | What it does |
|---|---|
| `\setmainfont{font}[options]` | the main family, and its companions |
| `\setsansfont{font}[options]` | the sans-serif, for `\textsf` and `\sffamily` |
| `\setmonofont{font}[options]` | the monospaced, for `\texttt`, `\ttfamily`, `\verb`, `\url`, `verbatim` and `code` |
| `\setmathfont{font}[options]` | the font of formulas ([below](#5-the-math-font)) |
| `\newfontfamily\signs{font}[options]` | makes `\signs`, which goes on in that typeface, as `\sffamily` does in its own. A name that is taken is an error by the rule of [`\newcommand`](latex-names.md#3-defining-commands), so that in a macro only that macro's own count |
| `\renewfontfamily`, `\providefontfamily`, `\setfontfamily` | the same where there is one already; where there is none yet; in either case. A command that the document has made so holds over a package that makes it |
| `\fontspec{font}[options]` | goes on in that typeface to the end of the group, in the size, weight and slope of the text |
| `\addfontfeatures{options}` | goes on with these features, over those of the family |

All hold to the end of the group. The options may stand before the name too, since many documents have them there.

### Which names are taken

A **font** is one of these:

- **the name of a typeface**, `EB Garamond`. Capitals, spaces and hyphens do not count, so `ebgaramond` is the same;
- **its short name**, by which it stands in `texish.hocon`: `lmroman`, `cjksc`, `heading` in `heading { google = "Playfair Display" }`;
- **a folder of font files**, `type/harbor/`, known by the slash in it, each with the weight and slope that it says of itself, as in `fonts/` of a project;
- **a file**, where it ends in `.otf` or `.ttf`: `\setmainfont{Harbor-Regular.otf}`. Files and folders are found as every file is
  that a document names.

The name in full is what the documentation uses, since it is what people know and what `texish add` takes. A typeface is looked for in the
folders of `fonts/` of the project, in its packages, among which are the families of Google Fonts, and in what texish knows, whether it is installed or
not. **The first place that has the name settles what it means**, and within one place short names come before full ones, and then what is named first.
So a folder that has the files of EB Garamond is `EB Garamond` on every machine. One exception keeps a short name for its owner: written exactly as in `texish.hocon` or in texish's
list, it is that typeface, and no font file is opened to compare names. Without this a font in the project whose family is called Chess would take the place of `chess`,
which the package of that name asks for. **The fonts of the machine
are never looked for**: one name would give two fonts on two machines. A name that nobody knows is an error where it is written:

```text
\setmainfont: there is no typeface 'EB Garamnd' (did you mean 'EB Garamond'?); if it is a family of Google Fonts: texish add "google:EB Garamnd"
```

Every typeface that comes with texish has its full name in its description, `title`. That of a family of Google Fonts is its name there.
For a folder it is the name of the folder, and the family name in its font files does as well. A package of the project that takes the place of one that texish
knows has the full name of that too, as well as its own.

### What becomes of the present ones

| Now | Then |
|---|---|
| `\typeface{ebgaramond}` for the document | `\setmainfont{EB Garamond}` |
| `\typeface{cinzel}` for some words | `\fontspec{Cinzel}` |
| `\font ebgaramond 11 regular` | `\setmainfont{EB Garamond}`, and `\fontsize` for the size |
| `\def docfont {…}` | gone: `\normalfont` is the typeface of the document |
| `\def headingfont {cinzel}` | `\setfontfamily\headingfont{Cinzel}` |
| `\set monofont {jetbrains}`, `\ttdefault{…}` | `\setmonofont{JetBrains Mono}` |
| `\set monoscale {0.9}`, `matchlowercase` | `Scale=0.9`, `Scale=MatchLowercase` |
| `\sfdefault{noto}` | `\setsansfont{Noto Sans}` |
| `\set codefont {…}`, `verbatimfont` | `\setfontfamily\codefont{…}`, `\verbatimfont` |
| `codefeatures`, `verbatimfeatures` | options of these |
| `\loadfont{harbor}{Harbor.otf}` | `\newfontfamily\harbor{Harbor.otf}`, or a folder `fonts/harbor/` |
| `\fontfeatures{oldstyle ss01 -liga}` | `\addfontfeatures{Numbers=OldStyle, StylisticSet=1, Ligatures=CommonOff}` |

None of the names on the left stays in the end; [the work](#9-the-work) says which hold until the packages are converted. LaTeX's own `\sfdefault` and `\familydefault` hold codes that mean nothing here, so a document that
defines them is told of `\setsansfont` and `\setmainfont`. The package `typefaces` keeps one thing, `\headingfont`.

If the renaming has a `\fontfamily`, it takes the same names. `\fontspec` does all that it could, in one step and not two, so it is not needed.

**`code` follows `\setmonofont`** where the document or a package has said it. Without, it is in JetBrains Mono, as now.

**What stands in for letters that a typeface lacks** stays as it is. A file that one of the commands names is asked last, as
one of `\loadfont` is now.

## 4. The files of a family

A typeface with a name and a folder have their faces already. The options are for loose files, and for another choice among the faces:

```texish
\setmainfont{EB Garamond}[BoldFont=EB Garamond SemiBold]
\setmainfont{Harbor-Regular.otf}[
  BoldFont=Harbor-Bold.otf,
  ItalicFont=Harbor-Italic.otf,
  BoldItalicFont=Harbor-BoldItalic.otf,
]
```

| Option | What it is |
|---|---|
| `UprightFont`, `BoldFont`, `ItalicFont`, `BoldItalicFont`, `SlantedFont`, `BoldSlantedFont`, `SmallCapsFont` | the face for that style: a file, or a typeface with the words of a style after it |
| `Scale` | a number, `MatchLowercase` or `MatchUppercase` |
| `Numbers` | `OldStyle`, `Lining`, `Proportional`, `Monospaced`, `SlashedZero`; two of them in braces |
| `Ligatures` | `Common`, `Rare`, `Historic`, `Contextual`, each with `Off` after it to leave them out |
| `StylisticSet`, `CharacterVariant` | their number, or several in braces |
| `RawFeature` | any other, by its four letters: `{+swsh, -kern}` |
| `UprightFeatures`, `BoldFeatures`, `ItalicFeatures`, `BoldItalicFeatures`, `SmallCapsFeatures` | features for that style alone |

- A style without a file is set as today: in the nearest face, with a warning, and a bold is drawn heavier.
- Files named so have the style that the option says, whatever their tables say. A file that is the font itself is its upright face.
- `BoldFont=Cinzel`, with no words of a style, is the regular face of that typeface.
- Features go with the font that they are said of. The companions have its `Scale`, and not its features, which mean something else in another design.
- For the features of one style, slanted counts as italic, and `SmallCapsFeatures` come over those of the weight and slope.
- An option that is none of these is an error, with the one that may have been meant. For an option of fontspec it says the way to do it here:
  `Color` is `\color`, `Path` and `Extension` are a folder.
- A feature that the font has not is warned of, as now.

**`Scale=MatchLowercase` is sound.** It is the height of the x in the main family, upright and of the usual weight, over that in the family that
is scaled. Both are measured on the letter as it is drawn, not taken from a table that a font may have wrong. The same measure is there for
`monoscale` today, and gives what it should: beside EB Garamond, whose x is 0.40 em high, JetBrains Mono with 0.55 is set at 0.73 of its size. Two things change:

- The other side is the main family, not the text around. So `\texttt` in a heading in Cinzel is as large as in the text.
- It is worked out when it is used, so `\setmonofont` may stand before `\setmainfont`.

A typeface without an x, and `MatchLowercase` for the main family itself, are errors. `MatchUppercase` is the same with the H.

## 5. The math font

```texish
\setmathfont{STIX Two Math}
\setmathfont{texgyrepagella-math.otf}[Scale=MatchLowercase]
\setmathfont{XITSMath-Regular.otf}[mathcal=ss01]
```

It is any OpenType font with a table `MATH`; without one it is an error. `texish add "google:STIX Two Math"` brings the first. It holds to the
end of the group.

**The engine was nearly there** before `\setmathfont`. A folder `fonts/lmmath/` in a project took the place of Latin Modern Math. STIX Two Math, XITS Math, TeX Gyre Pagella
Math, Euler Math, Garamond-Math, Libertinus Math and Fira Math were set so, with fractions, roots, limits, fences, accents, matrices and all alphabets. To the
eye the pages are right but for what the table below has.

| In the engine | Is it for any font? |
|---|---|
| the measures of scripts, fractions, roots, limits and bars; the axis; the sizes of scripts | yes: from the constants of the font |
| fences, large operators, wide accents, long arrows | yes: from its larger glyphs and its pieces. Where it has none, the usual glyph is set, as `\widehat` and `\xrightarrow` in Fira Math |
| the italic correction, where an accent stands, kerns at corners, letters for scripts (`ssty`) | yes: from its tables. No name or number of a glyph is written in the engine |
| the alphabets | yes: by the characters of Unicode |
| the heights of the fences of `\binom`, 2.4 em and 1.01 em | yes: no table has them, and they are parts of the size |
| what the font lacks, from New Computer Modern Math | yes, at the size at which the axes are level |
| **the two names `lmmath` and `newcmmath`** (`font/typefaces.avin`, `typeset/math_font.avin`) | no: a constant, and to be the choice of the document |
| **`\mathscr` is the feature `ss01`** (`math/alphabet.avin`) | no: right in New Computer Modern Math and STIX Two Math. In XITS Math `\mathcal` and `\mathscr` change places, and in Garamond-Math both are the round hand |
| **`\varnothing` is U+2300, `\emptyset` U+2205** (`math/symbols.avin`) | no: right where U+2205 is the slashed zero, as in Latin Modern Math and TeX Gyre Pagella Math. In STIX Two Math and XITS Math it is the round sign, and U+2300 is a smaller one, for a diameter |
| **a font without a table `MATH`** is set by the measures of Computer Modern | no: right for a stand-in, and an error for `\setmathfont` |

What it takes:

- **The two hands.** The description of a math typeface may say which feature has which hand: `mathcal = "ss01"`, `mathscr = "ss01"`. A document
  says the same as an option, which comes before the description, for each hand by itself. `none` says that the font lacks that hand, which then comes from New Computer Modern Math:
  so it is for the round hand of Latin Modern Math. In Garamond-Math `mathcal` is `ss03`, whose capitals are those of Computer Modern. Where nobody says anything, the selectors of Unicode for the two hands are asked, U+FE00 and U+FE01; New Computer
  Modern Math has the second. A font that says nothing at all has one hand, for both commands. STIX Two Math is one: it has its second hand by `ss01` alone, and needs `mathscr=ss01`.
- **The empty set.** Unicode has the slashed zero as U+2205 with U+FE00 after it. Where a font has that, as STIX Two Math, Euler Math and New Computer
  Modern Math do, it is `\emptyset`, and `\varnothing` is U+2205. In all others the two stay as they are, and in those that have the usual glyph for the sequence.
- For both the table `cmap` is read in its format 14, which is not read now.

**`\mathrm`, `\mathsf`, `\mathtt` and `\sin` stay letters of the math font**, as they are now, so that `\mathrm{lim}` and `\lim` are alike.
`\text` is there for the letters of the text.

- **Pairs of letters and the pieces of fences.** Garamond-Math has kerns for ordinary letters next to each other, as in 𝑉𝐴, by the feature `kern` of the script `math`: rule 14 of
  appendix G of The TeXbook uses them. Its brace is built of pieces of unlike widths, which line up at their left ends.

**A typeface may have a math font for a companion**, `math = "…"` in its description: another typeface by its name, or a font file that comes in the same package. Then
`\setmainfont` changes the formulas too, until `\setmathfont` says another. The font that is brought has the scale of the main family, as every companion; `\fontspec` and `\sffamily` leave the formulas as they are, and a
formula has the size that the text asks for, whatever the scale of the family around it. New Computer Modern and EB Garamond have one. A math font that is named and is not there is an error at the
first formula, with what brings it.

Left out at first is a bold math font for headings. The letters of a formula in a heading are of the usual weight, as now.

## 6. Optical sizes

A typeface may be cut anew for small and for large type: letters for 8 points are wider and sturdier than those for 10 made smaller, and those
for 17 finer. Latin Modern Roman has cuts for 5, 6, 7, 8, 9, 10, 12 and 17 points. texish has the one for 10 only.

The description of a typeface names the sizes of a cut, from the first up to but not with the last:

```hocon
faces = [
  { file = "fonts/LatinModernRoman/lmroman10-regular.otf", style = "regular", sizes = "9.5-11" }
  { file = "fonts/LatinModernRoman/lmroman5-regular.otf", style = "regular", sizes = "-5.5" }
  { file = "fonts/LatinModernRoman/lmroman17-regular.otf", style = "regular", sizes = "15-" }
]
```

- **Latin Modern has the sizes of LaTeX's font definitions** (`t1lmr.fd`, `t1lmss.fd` and `t1lmtt.fd`), and not those that its files say. These differ at one place: a file of 17 points says that it is for 14 and more, where
  LaTeX takes the one for 12 up to 15, and up to 15.5 in the sans-serif. So `\Large`, 14.4, is in the cut for 12.
- Regular has cuts for 5 to 10, 12 and 17, bold for 5 to 10 and 12, italic for 7 to 10 and 12, slanted for 8 to 10, 12 and 17; the sans-serif for 8 to 10, 12 and 17, upright and oblique; the monospaced for 8 to 10 and 12, upright. All else
  has one cut, for 10. So has Latin Modern Math: formulas do not change.

- Without `sizes` a file is asked, if there is another of its style: the feature `size` of its table `GPOS`, which Latin Modern has, or the optical sizes in its table `OS/2`. A folder of cuts
  so needs no manifest, and a document no option.
- **The cut is that whose sizes hold the size of the letters as drawn**, after `Scale`. If none does it is the nearest. What a `\scalebox` or a drawing
  does to them later does not count.
- The style is chosen first and the size within it. Two files of one style are an error only if their sizes meet.
- A `Scale` is measured with the cut for 10 points, so that it is one number for all sizes.

**It is the last piece of the work, and has its place kept.** Nothing in the three families depends on it. It changes every page
that is set in Latin Modern, since footnotes grow wider, and brings some thirty font files, 3.4 MB. That is a change to be looked at by itself.

## 7. Packages and themes

**What the document says holds over what a package or a theme says, whichever comes first.** This is so for each of the four fonts and for
each command of `\setfontfamily`.

```texish
\setmainfont{EB Garamond}
\usepackage{slides}
```

`slides` says `\setmainfont{Alegreya Sans}`. The slides are in EB Garamond, and would be with the two lines in the other order. What stands in a file that
`\usepackage` reads is said by the package, while it is read; everything else is said by the document. That goes for a command of a
package too, if the document runs it: `\darktheme` counts as said where it stands.

- **Between a package and a theme the later one holds.** A theme loads the package that it restyles first, as it does for all else, so it is the later.
- A package says a typeface only where that is its purpose, as `slides`. `document`, `book`, `letter`, `resume`, `usfm` and `base` say none, so that the text is in
  the typeface that the document has chosen, before them or after.
- A package that has a class of elements says `\providefontfamily` or `\providecommand{\headingfont}{\rmfamily}`.
- **Typefaces of signs** follow nothing: the figures of `chess` and the notes of `music` stay names in settings of these packages, for a document that
  wants other signs. The digits under a bar code are `\fontspec{Noto Sans}`.
- A theme that brings its typeface names it among the packages of its own manifest, and is then the same on every machine.

A theme for a book:

```texish
\usepackage{book}
\setmainfont{EB Garamond}[Numbers=OldStyle]
\setfontfamily\headingfont{Cinzel}
\addto\chapterstyle{\color{navy}}
```

## 8. Beside fontspec and unicode-math

Taken are the names: of the commands, of the options, and of their values. Where texish does otherwise:

| There | Here | Why |
|---|---|---|
| each family is chosen by itself | the main typeface brings its companions, the math font too | what was drawn together is set together, by one line |
| the later `\setmainfont` holds, a package's as well | the document holds over packages | the order of two lines should not decide it |
| a name is looked for among the fonts of the machine | in the project and in what is installed | a document is the same on every machine |
| files are listed with `Path`, `Extension` and patterns with `*` | a folder is a family | a font file says its own weight and slope |
| `MatchLowercase` is worked out at the command, against the main font of that moment | when it is used, against the main family | the order of the commands does not matter |
| a scale is a part of the font in use, and of its `em` in `\fontsize` | of the family | nothing to undo on the way back |
| `SizeFeatures` and `OpticalSize` | the font files say their sizes | a table of the font has it |
| `\setmathfont` once more with `range` and `StylisticSet` for `\mathcal` | the option `mathcal`, or nothing where the font is known | it is one property of the font |
| `range` for the signs that the font lacks | they come from New Computer Modern Math by themselves | a sign that is missing is never wanted |
| `\mathrm` is in the font of the text, and `\symup` in the math font | `\mathrm` is in the math font, and `\text` in that of the text | one command for each |
| `Ligatures=TeX`, `Script`, `Language`, `Renderer`, `Mapping` | none | dashes are always read, and script and language are those of the text |

Left out until someone needs them: `\defaultfontfeatures`, `\newfontface`, `\setmathrm`, `\IfFontExistsTF`, `LetterSpace`, axes of variable
fonts, and files with several fonts, `.ttc`.

## 9. The work

Each piece is one agent's work, with its tests, its pages of the reference and its rows in `decisions.md`, and leaves `dev` green.

| | Piece | Files, about | The renaming first? |
|---|---|---|---|
| 1 | **Names of typefaces.** `title`, `kind`, `sans`, `mono` in descriptions and manifests; full names, names without capitals and spaces, family names of files; messages. Latin Modern and Noto parted into their designs, the style words `sans` and `mono` still leading there | 8 of the engine, 45 descriptions, 6 of tests | no |
| 2 | **The three families.** The text knows which family it is in; `\setmainfont`, `\setsansfont`, `\setmonofont` with a name and `Scale`; `\fontspec`; the document over packages; heads and feet. The seven faults of section 1. The older names stay for a while, [as below](#the-older-names-until-the-packages-are-converted) | 15 and 12 | no: options in brackets are read already in some places. `\textsf` or `\sans`, whichever is there |
| 3 | **The math font.** `\setmathfont`, `cmap` 14, the two hands, the empty set, `math` in a description. Compared with LuaLaTeX by `tools/math-shakedown` in three fonts | 9 and 5 | no |
| 4 | **Files, features and commands for families.** The options of section 4, folders, `\newfontfamily` and the others, `\addfontfeatures`. `\loadfont` and `\fontfeatures` stay with the older names | 8 and 8 | yes: brackets with nested braces, and a command as an argument |
| 5 | **The packages.** `\docfont` goes and `\headingfont` becomes a command in all styles; `\codefont` and `\verbatimfont`; the older names of piece 2 go; examples | 4 packages here, 13 in repositories of their own, 5 of the engine, 12 of tests, 30 examples | yes: every line of a style changes in both, so it is best done in the pass that renames the packages |
| 6 | **Optical sizes**, with the cuts of Latin Modern in all formats of release | 7, 3 descriptions, 32 fonts, 4 of tests | no |

1 comes before 2, and 2 before 4, and 4 before 5. 3 needs only 1, and can be made beside 2. In 1 and 2 no page changes in a document that says
nothing new and meets none of the faults; in 3 only the formulas of a document in New Computer Modern or EB Garamond, which
get the math font that goes with it. Between 2 and 5 `\docfont` still
holds the name of a typeface, so the packages stay right.

The packages in repositories of their own are not right with an older texish after piece 5. Their new versions and that of texish come out together.

### The older names, until the packages are converted

**`\typeface`, `\font` with a typeface, `\sfdefault`, `\ttdefault`, `\loadfont`, `\fontfeatures`, `monofont`, `monoscale` and the style words `sans` and `mono` stay until piece 5.** The packages
in repositories of their own and the books use them, and all are converted in one pass. Each only says one of the things of section 2 in another way,
with no way of its own to a font, so that taking them away is a deletion:

| Name | What it is in the model |
|---|---|
| `\typeface{x}`, `\font x 11 regular` | x in the place of the main family, with its companions, for a passage: heads and `\docfont` do not follow. Said by a package while it is read, it is what the package proposes for the document, whose own choice holds |
| `\sfdefault{x}` | `\setsansfont` with the companion of x |
| `\ttdefault{x}`, `monofont`, `monoscale` | `\setmonofont` with the companion of x and a `Scale`, where nobody has said `\setmonofont`; `code` does not follow |
| `\loadfont{harbor}{Harbor.otf}` | a face of a typeface called `harbor`, as a file is one that a folder or an option gives |
| `\fontfeatures{…}` | features over those of the family, as `\addfontfeatures` has them, in other words; `\normalfont` leaves them (`lastingFeatures`) |
| the style words | `\sffamily` and `\ttfamily` |
| `\docfont` | the name of the main typeface, by `\maintypeface`, until a package or the document defines it otherwise |

The code of all but the style words and `\docfont` stands together at the end of `texish/typeset/font_families.avin`, and the words of `\fontfeatures` at the end of `texish/font/features.avin`.


## 10. Decided by the user

1. **`\textsf` in a passage of another typeface is in the sans-serif of the document.** `{\fontspec{Noto Serif} a \textsf{word}}` sets the word in
   that, not in Noto Sans. It is one rule with no exception, `\rmfamily` and `\sffamily` always lead to the same two places, and
   `{\setmainfont{Noto Serif} …}` gives Noto Sans.
2. **Formulas follow `\setmainfont` where a math font was drawn for the typeface.** After `\setmainfont{EB Garamond}` they are in Garamond-Math, which
   texish brings with EB Garamond (Open Font License), so a formula matches the text by itself. Of ours it is so for EB Garamond and New
   Computer Modern. With any other typeface they are in Latin Modern Math until `\setmathfont` is said.
3. **`\setmonofont` changes `code` too.** After `\setmonofont{Latin Modern Mono}` listings are in Latin Modern Mono. Who says nothing keeps
   JetBrains Mono.
4. **Latin Modern gets its optical sizes, as the last piece.** Small type in every document that names no typeface becomes sturdier and about 6 in 100
   wider at 8 points, and large titles finer and narrower. Lines and pages may break elsewhere.

**Decided here**, and to be changed by a word: fontspec's `\setfontfamily\headingfont` in place of a `\setheadingfont` of our own; the document over
packages in any order; full names in the documentation; no fonts of the machine; the scale on the family and measured against the main one; heads and
feet by the families outside groups; `\normalfont` ends `\addfontfeatures`, and keeps the size; `\mathrm` from the math font; `\fontspec` as the one command for a few words.

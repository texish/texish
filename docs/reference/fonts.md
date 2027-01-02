# Fonts and languages

Which letters the text is set in, how large, and by the rules of which language.

A font has a **typeface**, as EB Garamond; a **size**, in points; and a **style**, as `bold italic`. Each can be changed by
itself. A change holds to the end of the group it is made in: `{\bfseries four} beats`.

## Shapes

These take the words that they change:

| Command | What it does |
|---|---|
| `\emph{…}` | emphasis: italic, and upright in a text that is italic already |
| `\textbf{…}` `\textit{…}` `\textsl{…}` | bold, italic, or upright letters that lean |
| `\textsc{…}` `\allsmallcaps{…}` | small capitals: for the small letters, or for the capitals too |
| `\textup{…}` `\textmd{…}` `\textnormal{…}` | upright, not bold, or the main family without any of these |
| `\textsf{…}` `\textrm{…}` `\texttt{…}` | the sans-serif, the main or the monospaced [family of the document](#the-families-of-a-document) |

These change all that comes after them in the group:

| Command | What it does |
|---|---|
| `\bfseries` `\mdseries` | bold, and the usual weight again |
| `\itshape` `\slshape` `\upshape` | italic, slanted, upright |
| `\em` | as `\emph`: italic, or upright where the text is italic |
| `\scshape` `\allscshape` | small capitals |
| `\rmfamily` `\sffamily` `\ttfamily` | the main, the sans-serif and the monospaced family |
| `\normalfont` | the main family, upright and not bold, in the size of the text |

```texish
\emph{Ash} rings, \textbf{Birch} answers, and \textsc{Cedar} waits. {\itshape Nobody speaks, \emph{ever}.}
```

In a formula each of them sets text, with its spaces, as [`\text`](formulas.md#building-a-formula) does:

```texish
$p \gets \textbf{nil}$, and $n_{\textsc{max}}$ is set $\textbf{if $n > 0$}$.
```

`\set shapebreaklimit {12}` keeps the words of a command of the first table on one line where they have 12 characters or
fewer; it is 0 otherwise. `monobreaklimit` is the same for `\texttt`, and 20.

## The families of a document

A document has three families of letters: **the main one, the sans-serif and the monospaced**. The commands and options are those of LaTeX's package fontspec, and need no package here. One line
changes all three where a typeface has companions, and each can be chosen by itself:

```texish
\setmainfont{Noto Serif}
\setmonofont{JetBrains Mono}[Scale=MatchLowercase]
\newcommand{\instrument}[name]{\textsf{\textbf{\name}}}
Text in Noto Serif, \textsf{this in Noto Sans, which goes with it}, and \texttt{this in JetBrains Mono}. The \instrument{bell} rings.
```

**For a whole document `\setmainfont` is the command**: the text, the headings, the footnotes and the running heads follow it. For a few words it is `\fontspec` in a group. `\setmainfont` in a group is for
a part of the document: there the main family and its companions are others, and the heads and page numbers stay as they are.

| Command | What it does |
|---|---|
| `\setmainfont{EB Garamond}` | the main family, for the text and all that the packages set, and with it the companions that the typeface has |
| `\setsansfont{Alegreya Sans}` | the sans-serif, for `\textsf` and `\sffamily` |
| `\setmonofont{JetBrains Mono}` | the monospaced, for `\texttt`, `\ttfamily`, `\verb`, `\url`, `verbatim` and `code` |
| `\setmathfont{STIX Two Math}` | [the font of formulas](formulas.md#the-math-font); without it that goes with the main family |
| `\fontspec{Cinzel}` | goes on in this typeface, in the size, weight and slope of the text. The families stay as they are, so `\textsf` after it is in the sans-serif of the document |
| `\newfontfamily\signs{Cinzel}` | for a typeface that is used in many places: makes the command `\signs`, which goes on in that typeface, as `\fontspec{Cinzel}` does. A name that is taken is an error, by the rule of [`\newcommand`](language.md#macros) |
| `\renewfontfamily\signs{…}` | the same for a name that has a meaning; it is an error where it has none |
| `\providefontfamily\signs{…}` | the same where the name has no meaning, and nothing where it has one, as for a package that proposes a typeface |
| `\setfontfamily\signs{…}` | the same in either case |
| `\addfontfeatures{Numbers=OldStyle}` | goes on with these [features](#files-and-features), over those of the font, until the group ends or `\normalfont` |

```texish
\newfontfamily\signs{Noto Sans}[Scale=0.9]
The words {\signs in this typeface} and those in the other.
```

- All of them hold to the end of the group. The size, the weight and the slope stay as they are.
- **Where you name no sans-serif**, it is the companion of the main typeface: Noto Sans for Noto Serif, Alegreya Sans for Alegreya. A main typeface that is
  itself a sans-serif is its own. For any other it is Latin Modern Sans. The same goes for the monospaced, with Latin Modern Mono. A package of a
  typeface [names its companions](projects.md#typefaces) with `sans` and `mono`.
- **A [project](projects.md#defaults) can name the four families in its manifest**, for all its documents. A command in the document holds over that.
- **What the document says holds over what a package says**, whether it stands before the `\usepackage` or after it. Of two packages the later holds.
- **`code` is in JetBrains Mono** until `\setmonofont` is said. `\setfontfamily\codefont{…}` and `\setfontfamily\verbatimfont{…}` choose [the typeface of a listing](code.md#settings) alone.
- `\normalfont` leads back to the main family from everywhere, upright and in the usual weight. A style in a package begins with it.
- A running head and a page number are in the families outside all groups, also where a page ends in a group with others.

**`Scale` makes the letters of a family larger or smaller** than the size of the text, in brackets after the name or before it:

| Option | What it does |
|---|---|
| `[Scale=0.9]` | nine tenths of the size. On the main family it holds for its companions too |
| `[Scale=MatchLowercase]` | so that an x is as high as in the main family |
| `[Scale=MatchUppercase]` | so that an H is |

The other family is always the main one of the document, upright and of the usual weight, and it is measured when the text is set: the order
of the commands does not matter. The size itself stays: the lines are as far apart as before, and `\fontsize{1em}` changes nothing. Any other `em`, and `ex`,
are those of the letters as they are drawn. A typeface that has no x cannot be matched by it:

```texish error
\setsansfont{Bravura}[Scale=MatchLowercase]
```

```text
\setsansfont: typeface 'bravura' has no x by which its letters could be matched to others: give Scale a number (line 1, column 1):
\setsansfont{Bravura}[Scale=MatchLowercase]
```

## Files and features

**Where one of these commands takes a typeface, it takes a font of yours too**: a file, whose name ends in `.otf` or `.ttf`, or a folder of
them, written with a slash. They are found as [every file](projects.md#naming-files) is that a document names.

```text
\setmainfont{type/harbor/}
\newfontfamily\signs{type/Signs.otf}
```

In a folder each file has the weight and the slope that it says of itself. A file by itself is the upright face, and the others of its family are
given by options, as is another choice among the faces of a typeface:

```text
\setmainfont{Harbor-Regular.otf}[
  BoldFont=Harbor-Bold.otf,
  ItalicFont=Harbor-Italic.otf,
]
\setmainfont{EB Garamond}[BoldFont=EB Garamond SemiBold]
```

| Option | What it is |
|---|---|
| `UprightFont`, `BoldFont`, `ItalicFont`, `BoldItalicFont`, `SlantedFont`, `BoldSlantedFont`, `SmallCapsFont` | the face for that style: a file, or a typeface with the words of a style after it. Without such words it is the regular one |
| `Scale` | a number, `MatchLowercase` or `MatchUppercase`, [as above](#the-families-of-a-document) |
| `Numbers` | figures: `OldStyle` or `Lining`, `Proportional` or `Monospaced`, and `SlashedZero` |
| `Ligatures` | letters cut as one: `Common`, `Rare`, `Historic`, `Contextual`. With `Off` after it, `CommonOff`, they are left out |
| `StylisticSet`, `CharacterVariant` | other shapes that the font has, by their number, up to 20 and up to 99 |
| `RawFeature` | any other feature, by its four letters with a sign: `+swsh`, or `-kern` to leave it out |
| `Protrusion` | how far characters go past [the margin](paragraphs.md#marks-in-the-margin), `{A={50,50}, r={,30}}`, or `false` where nothing of this font is to |
| `UprightFeatures`, `BoldFeatures`, `ItalicFeatures`, `BoldItalicFeatures`, `SmallCapsFeatures` | features for text of that style alone, in braces: `BoldFeatures={Numbers=Lining}`, and `Protrusion` too |

Several values of one option are in braces, `Numbers={OldStyle, Proportional}`. The features are those of the font, and its companions do not
have them. `\addfontfeatures` takes the options from `Numbers` to `Protrusion`:

```texish
\setmainfont{New Computer Modern}[Numbers=OldStyle]
In 1998, and {\addfontfeatures{Numbers=Lining} in 1998}.
```

**`Protrusion` gives characters amounts of their own**: the left and the right, in thousandths of the width of the character, as in LaTeX's package microtype, so that
its tables can be copied. They count where marks hang in the margin:

```texish
\setmainfont{New Computer Modern}[Protrusion={A={50,50}, r={,30}, {,}={,500}, —={200,200}}]
```

- 1000 puts the whole character outside, as it is with a comma where nothing is said. One with less, as the comma here, goes out by that part of its width, and what is inside of it
  stays in. Less than 0 moves it in.
- What is left empty, and every character that is not named, goes out by what is reckoned from the font. A letter with an accent goes with the letter, unless it is named itself.
- A character is written as in the text, `—` or `--`, or by a command for it. A comma and an equals sign stand in braces.
- It holds for all styles of the font, a small capital by the letter that is typed. `\addfontfeatures{Protrusion=…}` changes some characters for a passage and leaves the others.
- What a document says holds over [the description of a typeface](projects.md#packages-with-a-typeface).

With all the options:

- A style that the font has no face for is set in the nearest, with a warning, and a bold is drawn heavier.
- A feature that the font has not is warned of.
- What fontspec has besides is written in another way: `Color` is `\color`; for `Path` and `Extension` a file is named with its folder, or the
  folder is the font; the script and the language are those of the text.

## Sizes

| Command | What it does |
|---|---|
| `\fontsize{11}{13}` | letters of 11 points, with the lines 13pt apart. `\fontsize{11}` has the lines 1.2 times the size apart, and `\fontsize{0.8em}` is a part of the size there is |
| `\fontscale{0.8}{italic}` | the typeface of the text at a part of its size, in the style named |

The sizes by name, `\small`, `\large` and the rest, are those of [the package `base`](packages/document.md#type-sizes-and-spaces).

**`\fontsize` works at once**, where LaTeX's waits for `\selectfont`. It is the size of the letters that come after it, to the end of the group:

```texish
{\fontsize{16}{20}\bfseries Four beats} ask, and {\fontsize{8}four} answer.

{\fontscale{0.8}{bold} smaller and bold}
```

The styles that `\fontscale` and an option such as `BoldFont` take are `regular`, `bold`, `italic`, `slanted` (or `oblique`), `smallcaps` and `allsmallcaps`, and the
weights `thin`, `extralight`, `light`, `medium`, `semibold` (or `demibold`), `extrabold` and `black`, where the typeface has them. Several stand side by side, `bold italic`.

## A typeface for the headings

The packages set headings and titles in `\headingfont`, which is the main family until the document says something else:

```texish
\usepackage{document}
\setmainfont{EB Garamond}
\setfontfamily\headingfont{Cinzel}

\section{Four beats}
The bell rings {\fontspec{Cinzel} IV} times.
```

`\setfontfamily` and not `\newfontfamily`, since the package has the command already. More of this is with [the package `typefaces`](packages/typefaces.md), and how one element is given a
typeface of its own under [styling](../styling.md).

## The typefaces

**A typeface goes by its full name**, `EB Garamond`, wherever one is named, and capitals, spaces and hyphens in it do not count: `ebgaramond` is
the same. Many have a short name besides, `cjksc` for Noto Serif SC. The [typefaces of a project](projects.md#typefaces) are found first. The fonts of the machine are never looked for, so that a document is the
same on every machine.

A name that nobody knows is an error where it is written:

```texish error
\setmainfont{EB Garamnd}
```

```text
\setmainfont: there is no typeface 'EB Garamnd' (did you mean 'EB Garamond'?); if it is a family of Google Fonts: texish add "google:EB Garamnd" (line 1, column 13):
\setmainfont{EB Garamnd}
```

**Any family of Google Fonts** can be added, by one command in the folder of the document:

```sh
texish add "google:Lora"
```

`\setmainfont{Lora}` then chooses it. A folder of fonts that you have does as well. [Typefaces of a project](projects.md#typefaces) has both.

These typefaces come with texish:

| Name | Short name | What it is |
|---|---|---|
| Latin Modern Roman | `lmroman` | what a document starts in, at 10 points. `\textsf` and `\texttt` in it are the next two |
| Latin Modern Sans | `lmsans` | its sans-serif |
| Latin Modern Mono | `lmmono` | its monospaced |
| New Computer Modern | `newcm` | has Greek and Cyrillic too |
| Noto Serif | `noto` | has Noto Sans for its `\textsf` |
| Noto Sans | `notosans` | a sans-serif in nine weights |
| JetBrains Mono | `jetbrains` | for code |
| Alegreya Sans | `alegreyasans` | in which slides are set |

**Latin Modern is drawn anew for each size**, as in LaTeX: the letters of a footnote are wider and sturdier than those of a title. texish takes the font for the size of the type by
itself. The upright and the bold are drawn for 5, 6, 7, 8, 9, 10 and 12 points, and the upright for 17 too, the italic for 7, 8, 9, 10 and 12; Latin Modern Sans for 8, 9, 10,
12 and 17, and its bold for 10 alone; Latin Modern Mono for 8, 9, 10 and 12. A size between two has the font of one of them: type of 14.4 points is in the font for 12, and of 17 in that for 17.

Latin Modern Math (`lmmath`), New Computer Modern Math (`newcmmath`), Bravura, Noto Sans Symbols 2 (`chess`) and Noto Emoji (`emoji`) have only signs, and are used
by the engine and the packages. [Formulas](formulas.md#the-math-font) are set in the first, or beside New Computer Modern in the second, which also has the signs
that a math font lacks. With `texish-fonts`
[installed](start.md#installing) there are also:

- for Latin letters EB Garamond, Alegreya, Gentium Plus (`gentium`), Gentium Book Plus (`gentiumbook`), Cinzel, PT Sans Narrow (`pt`), Nosifer and
  Rubik Wet Paint;
- for other scripts Ezra SIL (`ezra`) and Amiri, and of Noto Serif Hebrew, Devanagari, Bengali, Gujarati, Gurmukhi, Kannada, Telugu, Tamil and Ethiopic, each with
  its script for a short name; Noto Naskh Arabic (`arabic`), Charm (`thai`), Noto Serif SC (`cjksc`, Chinese, simplified), Noto Serif TC
  (`cjktc`, Chinese, traditional), Noto Serif JP (`cjkjp`) and Noto Serif KR (`cjkkr`);
- Garamond-Math (`garamondmath`), in which formulas beside EB Garamond are set;
- Petaluma, for music that looks handwritten;
- Charis SIL (`charis`), Petrona and Playfair Display (`playfair`) for text, Great Vibes and MonteCarlo, which are written with a pen, Roboto, a
  sans-serif, and Galatia SIL (`galatia`), for Greek.

A font is set by its tables `GSUB` and `GPOS`, which nearly every font has. Some of those that come with a Mac have only Apple's own,
`morx` and `kerx`; letters are then not joined and not kerned, and a warning says so.

A character that the typeface of the text does not have
is taken from one of those that are installed, and a warning says which for a whole script. One that no typeface has is not printed, and is warned of:

    Missing character: There is no 𐀀 (U+10000) in font lmroman (line 3, column 5)

In a formula the warning names the command too, where one asks for the character:

    Missing character: There is no ж (U+0436) in the math fonts lmmath and newcmmath (line 3, column 5)

## Measures of the font

`em` is the size of the letters as they are drawn and `ex` the height of its x, wherever a length is written. `\glyphwidth{Latin Modern Roman}{10}{65}`,
`\glyphheight` and `\glyphdepth` give in points how far the ink of a character reaches to the right, above the baseline and
below it; the last argument is its number in Unicode. A character that the typeface lacks is measured, and warned of, as text sets it.
`\maintypeface` gives the short name of the main typeface, `lmroman` where none was chosen, for a macro that needs it.

`\strut` is an invisible box as high and as deep as a line, and `\/` room for a letter that leans over what
comes next.

## Languages

The language says where words are parted at the end of a line, how quotations are written, and the order of an index. The day that
[`\today`](language.md#today) gives is in words for English, Chinese, Japanese and Korean, and in digits for the others.

| Command | What it does |
|---|---|
| `\selectlanguage{fr}` | the text is French, to the end of the group. The names are those of the web: `en-us`, which a document starts in, `en-gb`, `de`, `sr-Cyrl`, `ja`. With `none` no word is parted |
| `\foreignlanguage{de}{Schadenfreude}` | a few words in another language |
| `\languagename` | the language as it is now |
| `\enquote{…}` `\enquote*{…}` | a quotation in the marks of the language, see [Quotations](#quotations) |
| `\setquotemarks[de]{» « › ‹}` | other marks for a language, to the end of the group |
| `\hyphenation{boat-swain texish}` | where these words are parted, in the language in force; one without a hyphen nowhere |
| `\loadhyphenation{elvish}{elvish.tex}` | patterns from a file, for a language of that name. The file may be one that [the manifest names](projects.md#files-in-the-document), `files:elvish` |
| `\rtl` `\ltr` | the text is read from the right, or from the left. Before anything else in the document, `\rtl` is said of the pages too, which are then bound at the right |

A word is parted between two letters that the font draws as one, too: `dif-ferent` with an ff, `dif-fi-cult` with an ffi. In the
languages of India at least two letters stay on either side of the hyphen, a letter being a consonant, or several joined, with the signs on it.

Capitals, small letters and small capitals are those of the language. In Turkish and Azeri i and İ are one letter, and ı and I another:
`\MakeUppercase{ilik}` gives İLİK there, and `\textsc{ilik}` has the dots too, in typefaces without rules for Turkish as well. Lithuanian
keeps the dot of a small i under an accent, and has none in the capital. A few words in another language have the letters of that, also in a value
and in the outline of the PDF: `\MakeUppercase{\foreignlanguage{tr}{iki} iki}` is İKİ IKI.

```texish
\MakeUppercase{ilik} \selectlanguage{tr} \MakeUppercase{ilik ılık} \textsc{ilik ılık}
```

The PDF says which language most of its text is in, so that a program that reads it aloud pronounces it right. In a document that is
not in English, say its language even if nothing in it is parted, as in Japanese.

Chinese, Japanese, Thai, Lao, Khmer and Burmese have no spaces between words. A line of them ends between two characters or two words,
and on either side of a link, a box, a formula or a change of font, but not before a comma or after an opening bracket.

```texish
\selectlanguage{fr}
Il était une fois un gardien. \foreignlanguage{en-us}{Nobody speaks.} Il écoutait.
```

### Quotations

`\enquote{…}` sets its text in the quotation marks of the language that the text is in, and no package is needed. A quotation in another one has the
inner marks, and one in that the next, or the first again. `\enquote*{…}` has the inner marks wherever it stands.

```texish
\enquote{She said \enquote{no}, and left.}

\selectlanguage{de}
\enquote{Sie sagte \enquote{nein} und ging.}

\selectlanguage{fr}
\enquote{Elle dit \enquote{non} et partit.}
```

| Language | |
|---|---|
| English, Portuguese of Brazil, Spanish of Latin America, Turkish, Chinese | “a ‘b’” |
| English of Britain, Ireland, India, South Africa, Australia and New Zealand, Dutch | ‘a “b”’ |
| French, Italian, Spanish, Portuguese, Catalan, Greek | «a “b ‘c’”» |
| German, Czech, Slovak, Slovene, Croatian, Estonian, Icelandic | „a ‚b‘“ |
| German and French of Switzerland, Romansh, Persian | «a ‹b›» |
| Russian, Ukrainian, Belarusian | «a „b“» |
| Swedish, Finnish, Hebrew | ”a ’b’” |
| Norwegian | «a ‘b’» |
| Polish, Romanian | „a «b»” |
| Hungarian | „a »b«” |
| Japanese, Chinese in the older characters | 「a『b』」 |

These are a part of what texish knows, which is every language that [Unicode's CLDR](https://cldr.unicode.org) has marks for. The country counts:
`en-gb` and `de-ch` have others than `en-us` and `de`. Of Latin, Ancient Greek, Church Slavonic and Pali none are known. They have those of
English, with a warning, until `\setquotemarks` says what they are.

A few words in another language, and who quotes them, are told apart by what stands in what:

```texish
\enquote{\foreignlanguage{de}{Ich komme}} has the marks of this text,
and \foreignlanguage{de}{\enquote{Ich komme}} those of German.
```

- The marks are letters like any other. They are kerned, they hang in the margin, and they are in the font around the quotation.
- White space at the ends of the braces is not set. A full stop or a comma stands where you write it, inside the braces or after them.
- In French there is room inside « and ». It is the same as where the marks are typed, and no line ends at it. A narrow no-break space, U+202F, that is typed there is that room, and adds none.
- A quotation may have several paragraphs. It has one mark at its beginning and one at its end.
- In a title the marks are in the contents and in the outline of the PDF too. They are settled where the title is written. So they are in a variable.
- A footnote, a float and a note in the margin begin anew with the outer marks.

`\setquotemarks{…}` gives the language of the text other marks, or with `[de]` the language named, in all its countries. They are written with
spaces between them: an opening and a closing one, then those of a quotation in it, and so on.

```texish
\setquotemarks[de]{» « › ‹}
\selectlanguage{de}
\enquote{Sie sagte \enquote{nein} und ging.}
```

[`\blockquote`](packages/base.md#commands) of the package `base` sets a long quotation by itself, and a short one in the line.

`\numeral{1200}` prints a number in the numerals of the document. `\set numerals {persian}` chooses them, and
`\numeral[in=hebrew]{15}` for one number. There are `arabic` (1 2 3, what a document starts with), `arabic-indic`, `persian`,
`devanagari`, `bengali`, `gurmukhi`, `gujarati`, `odia`, `tamil`, `telugu`, `kannada`, `malayalam`, `thai`, `lao`, `tibetan`, `burmese`,
`khmer`, `ethiopic`, `hebrew`, `hebrew-marked`, `chinese`, `chinese-traditional`, `chinese-digits` and `japanese`.

| Setting | What it is | Default |
|---|---|---|
| `numerals` | the numerals of the document | `arabic` |
| `sortlanguage` | the language whose order an index, `\sort` and `\sortedgroups` go by, as `de-u-co-phonebk` | that of the text |
| `cjklatinspace` | the space between a Chinese or Japanese character and a Latin letter, as a part of the width of the former | 0.25 |
| `hangulpenalty` | what it costs to end a line inside a Korean word: 0 is after any syllable, 10000 only at a space | 5000 |
| `pardir` | 1 where the paragraph is read from the right; what `\rtl` sets | 0 |
| `pagedir` | 1 where the pages are bound at the right | 0 |

## The day

`\today` is the day the document is set: December 26, 2026, or 2026-12-26 in a language whose months the engine does not know. In
an expression `today` is a date, with which you can calculate, and `\format` writes one by a pattern; see [the language](language.md#dates).

# Projects

A document of more than one file, or one that is worked on for longer, can have a **manifest**: a file `texish.hocon` that says what
the document is, which file it begins in and where the PDF goes. The folder it is in, with all that is below, is the project.
A document needs none. Without one everything works as the other pages say.

```text
harbor-lines/
  texish.hocon
  main.texish
  chapters/lines.texish
```

```hocon
document {
  main = "main.texish"
  output = "harbor-lines.pdf"
  title = "The Harbor Lines"
  subtitle = "Three stations, one summer"
  author = "Ann Lee"
  language = "en-US"
  date = "2027-05-04"
  keywords = ["railways", "harbors"]
  texish = "0.0.2"
  press = "Quay Street Press"          // a field of your own
}
```

[`texish new`](#new) makes such a project: it asks a few questions, and writes the manifest and a document to begin with.
[`texish add`](#add) makes a manifest too, where there is none. The manifest is written in [HOCON](https://github.com/lightbend/config/blob/main/HOCON.md). `//` and `#` begin a comment.

## Setting a project

| Command | What is set | Where it is written |
|---|---|---|
| `texish` | the file `main`, from any folder of the project | `output`, or without that beside the file |
| `texish main.texish` | the same | the same |
| `texish chapters/lines.texish` | that file alone, with the same manifest | beside it, `chapters/lines.pdf` |
| `texish -` | what is piped to it | `out.pdf` |

- **The manifest of a document is the nearest `texish.hocon`** in the folder of its file or in one above. Where no file is named
  it is looked for from the working directory.
- **Options go before the manifest.** `-o` names another file, `-t png` writes an image in place of the PDF, and `--date` gives
  another day.
- The folder of `output` is made if it is not there.

## The fields

All are optional.

| Field | What it does |
|---|---|
| `main` | the file that `texish` sets, a path from the folder of the manifest |
| `output` | the file that it is written to, a path that ends in `.pdf` or `.png` |
| `title`, `subtitle`, `author` | stand in the title block of [`document`](packages/document.md#the-title) and `book` until the document gives them itself; the PDF has the title and the author among its properties. They print nothing by themselves: the document writes `\maketitle` |
| `date` | the day of the document, `YYYY-MM-DD`. [`\today`](fonts.md#languages) gives it, `document.date` is it as a [date](language.md#dates), the title block prints it, and the PDF names it as the day it was made, so that the same source gives the same file on any day |
| `language` | the language the text begins in, as with [`\selectlanguage`](fonts.md#languages) |
| `keywords` | a list of texts for the properties of the PDF |
| `texish` | the least version of texish that the document needs. An older one stops, and says so |

Both paths stay inside the project.

Any other field is your own. One of them is read by a package: `todonotes = false` takes [the notes of a draft](packages/todonotes.md#the-final-copy) away. One whose name is nearly that of a field above is warned of, `'tilte' is no field texish knows; did
you mean title?`, unless the manifest has that field too.

## Defaults

The section `defaults` says what the documents of the project begin with, where that is not what texish begins with. It is one place for a book, its
cover and a chapter that is set alone:

```hocon
document {
  main = "main.texish"
  texish = "0.0.5"
}

defaults {
  hyphenation = false
  paper = "a5"
  margin = "18mm"
  mainfont = "EB Garamond"
}
```

| Field | Value | The same in a document |
|---|---|---|
| `protrusion` | `true` or `false`: whether [marks hang in the margin](paragraphs.md#marks-in-the-margin). Without it they do | `\microtypesetup{protrusion=false}` |
| `hyphenation` | `true` or `false`: whether words are parted at the end of a line. With `false` a line may still end after a hyphen that is written | `\hyphenpenalty=10000` |
| `paper` | a [paper](pages.md#paper-and-margins) by its name or its size, `"a5"`, `"6x9"`, `"148x210mm"` | `\geometry{paper=a5}` |
| `margin` | a length for all four margins, with its unit | `\geometry{margin=18mm}` |
| `mainfont` | a [typeface](fonts.md#typeface-and-size), a font file or a folder with a `/` in its name, without options | `\setmainfont{EB Garamond}` |
| `sansfont` `monofont` `mathfont` | the same for the sans-serif, the monospaced and formulas | `\setsansfont{…}` `\setmonofont{…}` `\setmathfont{…}` |

**A default acts as its command does on a line before the first of the document.**

- **What the document says holds over it**, for all of the document or for a group.
- **A typeface that a package proposes gives way to it**, as to `\setmainfont` in the document.
- **A package that sets its own page has it**: `slides` sets the paper and the margins, `letter` and `resume` the margins. `book` leaves both.
- The paper goes before the option `--paper`, as that of `\geometry` does.
- Files and folders of fonts are looked for [from the root](#naming-files).
- It holds for each document of the project, and for what is piped to `texish -`. The section in the manifest of a package is for what is set in the
  folder of that package, and does nothing for a document that uses it.
- `document` has nothing of it. `\the{paperwidth}` gives what holds.

All else that a document begins with, as the size of the text, single margins and options of fonts, is written in the document or in a package of the project.

**Write `texish = "0.0.5"` in `document` with it.** An older texish only warns that it does not know the section, and sets the document without it.

## Reading the manifest

The section `document` is a map of that name, in the document, in the files it includes and in packages:

```text
\the{document.press}, \the{document.date}
\if {given(document.isbn)}ISBN \the{document.isbn}\fi
\for\k{\the{document.keywords}}{\k; }
```

- A list is a sequence, and a section within `document` a map: `document.press.name`.
- **The values are plain text and no commands.** `$x$` in a title is a dollar, an x and a dollar. A title with a formula or a
  line break is written in the document, with `\title{…}`.
- A number that would lose digits keeps them: `4.50` is printed as 4.50, and one can still calculate with it.
- To read a field that is not there is an error. `given(document.isbn)` asks.
- `document` cannot be set. In a document without a manifest it is a name like any other.

**A `\title{…}` in the document goes before the manifest**, on the page and in the PDF. `\the{document.title}` still gives the title of the
manifest, so texish warns where the two have different words. A line break, a change of font, capitals and punctuation are no
difference.

## Naming files

In a project these rules hold for every command that reads a file: `\input`, `\includegraphics`, `\codefile`,
`\verbatiminput`, `\usfm`, `\readdata`, `\readgeojson`, `\readbibtex`, `\loadhyphenation`, `\usepackage`,
and [`\setmainfont` and its kin](fonts.md#files-and-features) where they name a file.

| Written | Is |
|---|---|
| `images/harbor.jpg` | from the folder of the manifest, the root |
| `./plan.png`, `../plan.png` | from the file that says it |
| `harbor.jpg` | in the root, or in a folder of `assets`, not below them |
| `files:stations`, `files:maps/harbor.png` | what the manifest names so in its section [`files`](#grammars-color-themes-and-files) |
| `/Users/ann/harbor.jpg`, `~/harbor.jpg` | an error |

```hocon
assets = ["images", "data"]
```

- **A chapter names a file beside it with `./`.** Outside a project a plain name is looked for there too.
- **Nothing outside the project is read**, not through a link either.
- **A bare name that is in two of the folders is an error**, and so is one that is in the root and in one of them.
- **The case of letters must be right.** `Harbor.jpg` for `harbor.jpg` would work on one machine and not on another.
- **A name counts from where it was written.** In `\poster{./plan.png}` that is the chapter, though the macro `\poster` is from
  elsewhere, and in `\set plan {./plan.png}` it is where that line stands. A name that is put together, `\folder/plan.png`, counts from where its
  first part was written. A path in a data file counts from the root, or [from the folder](#files-in-the-document) of `files` that the data is in.
- [Grammars and color themes](code.md#a-grammar-of-your-own) for listings may be in the folders `grammars/` and `codethemes/`, and those of a package serve the
  document too.
- Fonts, grammars, hyphenation patterns and lists of words are found where texish is installed too, as everywhere.
- The files of a book that were set without a manifest may need `./` before some names. The message says where each was looked for.

A document **without** a manifest names what files it likes. `texish --root folder file.texish` sets one that is not your own: what is
outside the folder is not read, but for what comes with texish. Names are looked for as without a project, and a manifest above
the folder does not count.

## Packages

A package is a set of macros with its files, in a repository of its own. The manifest names each that the document uses, and texish
fetches it when the document is set. [`texish add`](#the-commands) writes the entry for you:

```hocon
packages {
  music = "1.0.3"
  seating { git = "github.com/someone/seating", version = "0.4.0" }
  draft { git = "github.com/someone/draft", commit = "3f9a2c1d5e8b4a6f7c0d1e2f3a4b5c6d7e8f9a0b" }
  signs { path = "../signs" }
}
```

| Written | Is |
|---|---|
| `music = "1.0.3"` | release 1.0.3 of `github.com/texish/music`, one of texish's own |
| `git` with `version` | a release of the repository at that address, its tag `v0.4.0` |
| `git` with `commit` | one commit of it, by its whole id, for what has no release |
| `path` | the package [in that folder](#packages-in-a-folder), or the [fonts](#folders-of-fonts) |
| `google` | a family of [Google Fonts](#google-fonts) |

- **The document names all that it uses itself.** What its packages need is fetched too, but `\usepackage{theorem}` in the document wants
  `theorem` in the manifest, though another package brought it.
- **The packages that are part of texish need no entry**: `document`, `drawing` and [others](packages/README.md) are there as
  installed. Those that come with texish and have a repository of their own, as `chess` has, are for documents without a
  manifest. A project names each that it uses, so that its pages stay as they are when a newer texish is installed:
  `texish add chess`.
- **Of each package there is one copy, the highest version that any manifest names**, and never a newer one that nobody
  named. Where the first numbers differ, as in 1.4.0 and 2.0.0, that is an error until the manifest of the document names the
  package: then its first number holds. A commit or a folder that it names holds in every case.
- The name in `packages` is the one that the package has in its own manifest: letters, digits, `-` and `_`.
- An address is written without `https://` and `.git`, in one way for all.

### What is fetched, and where it is kept

Families of Google Fonts are fetched over `https`, and packages with the program `git`, over `https` too, from repositories that everybody may read. Texish says so in a line for each. No password
is asked for or sent, and your settings of git are not used. A proxy is taken from the variable `https_proxy` of the environment.

They are kept for all documents in `~/Library/Caches/texish/pkg`, and on Linux in `~/.cache/texish/pkg`. **What is there is used without
the network.** With the option `--offline` nothing is fetched, and a package that is missing is an error. The folder can be removed at any time.

**`texish.sum`**, beside the manifest, has the checksum of each version that was read. Texish writes it; keep it with the document, in
git too. When a release is fetched later and is not the same, texish stops. The first time a package is seen it is believed.

```text
github.com/someone/seating v0.4.0 sha256:6f1b…
```

A family of Google Fonts has a line of its own for each font besides, with its address.

A project that has a folder `vendor/` uses the packages in it and fetches nothing when it is set. [`texish vendor`](#vendor) makes
that folder.

**Only the manifests have packages fetched**, that of the project and those of its packages; nothing in a document does. A fetched package reads the files in its own folder
and no others. Links in its repository, and other repositories within it, are left out.

### Packages in a folder

A package of your own, or one you work on, can be in a folder, in the project or beside it. The folder has a `texish.hocon` with
a section `package`, and each `.texish` file in it is a name for `\usepackage`:

```text
signs/
  texish.hocon        package { name = "signs", version = "0.1.0" }
  signs.texish
  marks/arrow.png
```

`signs { path = "../signs" }` then finds it there, also where texish has a package of that name.

- **It has a root of its own**: `\includegraphics{marks/arrow.png}` in `signs.texish` is its own picture, by the same rules and with its own
  `assets`. It cannot name a file of the project. A name that the document gives to one of its macros is the document's.
- `fonts/`, `grammars/`, `codethemes/`, `hyphenation/` and `words/` in it are looked in as those of the project are.
- It names the packages it needs in `packages` of its own manifest. What the manifest of the project says of a name holds for all.
- `texish` in the section `package` is the least version of texish that it needs.
- **With a `version` beside the `path`** the package in the folder has to be of that version or a higher one with the same first
  number. A package that is fetched is read by its version, or commit, and not by its `path`, which is on the machine of its author. So
  an entry may have both.

All this holds for a package that is fetched too: its repository is such a folder.

## Grammars, color themes and files

Three more sections name what a document needs from elsewhere: the **grammar** of a language for its listings, a **color theme** for them,
and **files** such as data, a bibliography or pictures. Any repository will do: it needs no `texish.hocon`.
Write `texish = "0.0.8"` in `document` with them: an older texish only warns that it does not know these sections.
[`texish add`](#grammars-color-themes-and-files-by-their-address) writes an entry from the address in the browser.

```hocon
grammars {
  klingon { git = "github.com/ann/klingon-syntax", version = "1.2.0", file = "syntaxes/klingon.tmLanguage.json" }
  perl { path = "perl.tmLanguage.json", extensions = ["pl", "pm"] }
}
codethemes {
  harbor { path = "../house/harbor-color-theme.json" }
}
files {
  stations { url = "https://data.example.org/2026/stations.csv" }
  maps { git = "github.com/ann/harbor-maps", commit = "3f9a2c1d5e8b4a6f7c0d1e2f3a4b5c6d7e8f9a0b", folder = "png" }
}
```

| Written | Is | In |
|---|---|---|
| `git` with `version`, and `file` | a file of a release of that repository, by its path there | all three |
| `git` with `commit`, and `file` | a file of one commit, by its whole id | all three |
| `git` with one of these, and `folder` | a folder of it with all that is below; `"."` is the whole | `files` |
| `path` | a file on this machine, from the folder of the manifest; in `files` a folder too | all three |
| `url` | the one file at that address | all three |
| `name` beside `url` | what the file is called, where the address does not end in a name such as `stations.csv` | all three |
| `sha256` beside `url` | the checksum of the file | all three |
| `extensions` | the endings of files that the grammar is for, without the point, in place of those that it says itself | `grammars` |

- The names on the left have letters, digits, `-` and `_`, as those of packages have.
- **`version` is the tag `v1.2.0`, or `1.2.0` where there is none.** What has other tags is named by a `commit`.
- **Of a repository only what is named is fetched**, and the files `LICENSE`, `COPYING` and `NOTICE` of its root with it. Whether you may use a thing is for you to
  see. With a color theme come the files that it builds on, by `include` or by a path in `tokenColors`, 15 at the most. Links are left out, and a file that Git LFS keeps elsewhere is an error.
- **A `url` is `https` to a host by its name**, without a password or a port. A query is allowed. Where the server leads on to another address, texish
  follows up to five times, by the same rules. A page of HTML in place of a file is an error.
- Nothing is unpacked and nothing is run. An entry has at most 256 megabytes and 50000 files, as a package has, and a color theme 4 megabytes.
- **A server that sends next to nothing for half a minute is given up**, and so is one that has not sent the whole in an hour.
- **A `path` may lead out of the project.** It is not fetched, has no checksum and is not copied by `texish vendor`. Beside a `git` the project uses the `path`,
  and who fetches the manifest as that of a package uses the repository.

**All is fetched once**, when the document is set, and [kept as packages are](#what-is-fetched-and-where-it-is-kept), with a line in `texish.sum` for each entry:

```text
data.example.org/2026/stations.csv url sha256:0b77…
github.com/ann/harbor-maps//png r3f9a2c1d… sha256:91c4…
github.com/ann/klingon-syntax//syntaxes/klingon.tmLanguage.json v1.2.0 sha256:6f1b…
```

**One address gives one file.** Where two entries, of the project or of its packages, say another `sha256` for the same `url`, or a package says another than `texish.sum` has for
the project, texish stops and names both. [`texish update`](#update) brings those of the project together, or to what the package says.

The first file that is seen at a `url` is believed, and its line has the checksum of the file itself. Where another machine finds another file there, texish
stops. With a `sha256` in the manifest the first one is checked too, and the manifest then goes before `texish.sum`.

**A package may have the three sections in its manifest too**, each for itself: there is no highest version among them. There a `url` needs its `sha256`, or nobody would
hear of a change of the file.

### Files in the document

A document names a file of the section `files` with `files:` before its name. In a folder a `/` and the path follow:

```text
\set stations = {readdata("files:stations")}
\includegraphics[width=3in]{files:maps/harbor.png}
```

- **Each command that reads data or a picture takes such a name**: `\includegraphics`, `\readdata`, `\readbibtex`, `\readgeojson`, `\codefile`,
  `\verbatiminput`, `\usfm` and `\loadhyphenation`, and the functions of these names in an expression.
- **`\input`, `\usepackage` and the commands that choose a font do not.** Commands and typefaces from elsewhere are packages.
- **What kind of file it is, its own name says**: `stations.csv` at the end of the `url` is CSV, whatever stands on the left in the manifest.
- **In a folder the rules of a project hold**: the case of letters must be right, and nothing outside the folder is read. `assets` has no part in it.
- **In a file of a package `files:logo` is that of the package**, also in a macro that the document calls. In the document it is the document's, also in
  what it gives to such a macro.
- A name that stands in a file of such a folder, as that of a figure in a book of Scripture or a path in a table, counts from that folder. In a file that is an entry by itself it counts
  from the folder of the manifest.
- `files:` at the beginning of a name always means the manifest. A file that is really called `files:stations` is written `./files:stations`.

## Typefaces

`\setmainfont{harbor}`, `\fontspec{harbor}` and [the others that choose a typeface](fonts.md#the-families-of-a-document) find, besides [those that are installed](fonts.md#the-typefaces), the typefaces of the project. None of
them needs a `\usepackage`. There are four ways to have one more:

| The typeface is | What to do |
|---|---|
| in [Google Fonts](#google-fonts) | `texish add "google:Lora"` |
| in a folder of the machine, which other documents use too | [`texish add "../my fonts/Harbor"`](#add) |
| to be kept with the document | put its folder in `fonts/` of the project |
| a [package](#packages-with-a-typeface) | `texish add` and the name of the package |

**The name in `\setmainfont` is the short one**, that of the folder or on the left in `packages`, **or the full one**: that of the family in Google
Fonts, the `title` of a package, or for a folder the family name in its font files. Capitals, spaces and hyphens do not count.

Where several have one name, the first of these places that has it settles which is meant: the folders of the project, its packages, and what texish knows. Within
one place short names come before full ones. So a document has the same typeface on every machine. Only a short name written
exactly as it stands in `texish.hocon`, or in [texish's own list](fonts.md#the-typefaces), is always that typeface.

### Google Fonts

[Google Fonts](https://fonts.google.com) has more than a thousand families, free to use in print and in PDF. Look there for one that you like, and add it by its
name, in the folder of the document:

```sh
texish add "google:Lora"
```

```text
fetching lora 37 from Google Fonts
made texish.hocon
added lora 37 from Google Fonts: \setmainfont{lora} chooses it
```

The document then begins with `\setmainfont{lora}`, and `\bfseries` and `\itshape` find the bold and the italic of the family. No account is needed.

- **In a document the name of the family does too**: after `texish add "google:Playfair Display"` it is `\setmainfont{Playfair Display}`, or
  `\setmainfont{playfairdisplay}`. The quotes in the command are for the spaces. The address of the page on the family, copied from the
  browser, does as well as its name.
- The name is that of Google Fonts with its capitals. For one in small letters the same with a capital for each word is tried.
- **It is fetched once on a machine**, and all documents use it from then on, without the network. Only `texish add`, `texish update`
  and the setting of a document whose manifest names the family ever fetch it; a `\setmainfont` does not.
- **A document keeps the fonts that it began with.** `texish.sum` has the version of the family, 37 here, and a checksum of each
  font. Another machine gets the same fonts or an error. [`texish update`](#update) takes the family as it is now.
- Sent are the name of the family and the version of texish, and nothing of you or the document.
- The license of the family is kept beside its fonts. One for which none is given is not taken.

In the manifest the family has an entry like a package. The name on the left is the short one, and may be another. `\setfontfamily\headingfont{heading}` and `\setfontfamily\headingfont{Playfair Display}` are here the same:

```hocon
packages {
  lora { google = "Lora" }
  heading { google = "Playfair Display" }
}
```

Of a family there are the weights that it has, each upright and italic. Where it also comes condensed or drawn for several sizes
of type, the plain width is taken, and the size nearest to 10 points. For another cut, download the family there, and put the fonts that you want in a
folder of `fonts/`.

**Without `texish add`** any family can be downloaded in the browser, with "Get font" and "Download all". Unpack it, and put the folder
in `fonts/` of the project, as below.

### Folders of fonts

**A folder in `fonts/` of the project is a typeface of that name**, and by the family name in its files. It needs no manifest:

```text
harbor-lines/
  texish.hocon
  main.texish
  fonts/harbor/       HarborSigns-Regular.otf, HarborSigns-Bold.otf
```

Each `.ttf` and `.otf` file in the folder is a face, of the weight and slope that it says of itself. Files in folders below it
are not read, but for a folder `static`: a family downloaded from Google Fonts has its fonts there, and then those are taken, of the plain width
and size as above. Where two files are of one style, choosing the typeface is an error that names both.

**A folder that is somewhere else** is named by its path, and is a typeface in the same way, without a manifest of its own.
`texish add "../my fonts/Harbor Signs"` writes the entry, whose name is that for `\setmainfont`:

```hocon
packages {
  harborsigns { path = "../my fonts/Harbor Signs" }
}
```

### Packages with a typeface

**A package with a section `typeface` is a typeface**, under the name of the package. The document names the package in `packages`, or
another package brings it. In the package:

```hocon
package { name = "signs", version = "1.0.0" }
typeface {
  title = "Harbor Signs"
  license = "OFL.txt"
  script = "Latn"
  faces = [
    { file = "fonts/Signs-Regular.otf" }
    { file = "fonts/Signs-Caps.otf", style = "smallcaps" }
  ]
}
```

| Field | What it is |
|---|---|
| `title` | its full name. Without it only the name of the package is one |
| `sans` `mono` | the typefaces that go with it, by one of their names: `\textsf` and `\texttt` in this one are set in them. The package names those that texish does not bring in its own `packages` |
| `kind` | what it is itself, `sans` or `mono`, or `serif`; for one whose font files do not say so. A sans-serif has no `sans`, nor a monospaced a `mono` |
| `math` | what formulas beside it are set in: a typeface by one of its names, or a font file of the package, `"fonts/Signs-Math.otf"`, which is none of its `faces`. Without it that is Latin Modern Math |
| `mathcal` `mathscr` | for a typeface that is itself a math font: its feature with the letters of `\mathcal` or `\mathscr`, as `"ss01"`, or `none` where it has them not ([the math font](formulas.md#the-math-font)) |
| `protrusion` | how far characters go past [the margin](paragraphs.md#marks-in-the-margin), where that is not to be what is reckoned from the font: the left and the right in thousandths of the width of the character, `protrusion { A = [50, 50], "," = [null, 500] }`, with `null` where nothing is said and marks in quotes; or `false` where nothing hangs. The [option of a document](fonts.md#files-and-features) holds over it |
| `license` | the file with the text of the license. It has to be there: a typeface without it is refused |
| `faces` | the font files, by their paths in the package. Without it they are all the `.ttf` and `.otf` files in `fonts/` itself |
| `script` | the script it is made for, by its code in ISO 15924, as `Grek`; where another typeface lacks letters of that script, this one is asked for them first. A typeface for Latin letters is asked last |
| `ligatures` | what is formed as it is typed, where the font has it: `usual`, quotes, dashes and letters joined as in fi; `marks`, without the letters, which then stay apart even where the font itself would join them; `all`, with arrows too; `none`. It is `usual` otherwise |

In `faces`, `file` is the font. `style` is for what the file does not say, as small capitals, or says wrongly; it replaces the whole
style of the file, in [the words of `\fontscale`](fonts.md#sizes). `ligatures` may be said of one face. Where all
faces have a `style`, only the fonts that are used are opened.

**`sizes` is for a style that is drawn more than once**, with sturdier letters for small type and finer ones for large. It says for which sizes a file
is, in points, from the first up to the last and without it. Either may be left out:

```hocon
  faces = [
    { file = "fonts/Signs-Small.otf", style = "regular", sizes = "-9" }
    { file = "fonts/Signs-Regular.otf", style = "regular", sizes = "9-15" }
    { file = "fonts/Signs-Large.otf", style = "regular", sizes = "15-" }
  ]
```

Type of 9 points is then in `Signs-Regular.otf`. A size that no file is for has the file of the sizes nearest to it. Where two files are of one style and `sizes` is not
given, each is asked for the sizes that it says itself, in its feature `size`. Two files of one style are an error where they share a size, or where those of one are not known.

**A package has several typefaces**, such as a serif, its sans-serif and its math font, **in a section `typefaces`** in place of `typeface`. Each stands
there under its short name, with the fields above. Its `faces` have to be listed, since they say which font is whose:

```hocon
package { name = "signs", version = "1.0.0" }
typefaces {
  signs {
    title = "Harbor Signs"
    sans = "signssans"
    license = "OFL.txt"
    faces = [{ file = "fonts/Signs-Regular.otf" }]
  }
  signssans {
    title = "Harbor Signs Sans"
    kind = "sans"
    license = "OFL.txt"
    faces = [{ file = "fonts/SignsSans-Regular.otf" }]
  }
}
```

`texish add signs` brings them all, and `\setmainfont{Harbor Signs Sans}` chooses the second by itself. None of them need have the name of the package, and no two may
have one name, short or full. texish knows this section since 0.0.7, so such a package says `texish = "0.0.7"` in `package`.

- **There is one typeface of each name.** That of the project or of a package takes the place of an installed one, on every
  machine alike. A folder, and a package that `packages` names, come before a package that only another one brings. A folder and a package of
  `packages` with a typeface of the same name are an error, and so are two packages, unless `packages` names one of them alone.
- **A typeface of a package stands in** for characters that others lack, as the installed ones do. One in a folder does not.
- Nothing is fetched for a character or a name that is missing, and the fonts of the machine are never looked for. A
  warning or an error names `texish add` where texish knows a typeface for it.
- A document in the folder of such a package has the typeface too, so that a specimen can be set.

## The commands

One command makes a project, and five change and show which packages it has, and which grammars, color themes and files. Each is typed where the file would stand. The five
work on the project of the working directory: the nearest `texish.hocon` in it or above.

| Command | What it does |
|---|---|
| `texish new [<folder>]` | makes a project, and asks what is to be in its manifest |
| `texish add <package>...` | names packages in the manifest and fetches them; [`grammar:`, `codetheme:` and `file:`](#grammars-color-themes-and-files-by-their-address) before an address name the rest |
| `texish remove <name>...` | takes packages out of the manifest, or the rest by a name such as `grammar:klingon` |
| `texish update [<name>...]` | names newer releases of these, or of all, and fetches files from the web anew |
| `texish packages` | lists what is used, and why each is there |
| `texish vendor` | copies what was fetched into the folder `vendor/` of the project |

- **The only option that the five take is `--offline`.** Those of `texish new` are [below](#new).
- A file that has the name of a command is set with `./` before it, as in `texish ./add`, or after `--`.
- **A command that fails changes nothing**: the manifest, `texish.sum` and `vendor/` stay as they were.
- **The manifest stays as you wrote it.** Only the entry that a command is about is changed; comments, the order and the
  layout stay. A comment on a line that is taken out goes with it, and one above it stays.

### new

```sh
texish new harbor-lines
```

```text
Title [Harbor Lines]:
Author [Ann Lee]:
Kind: article, book, letter, slides, resume [article]: book
Language [en-US]:
Paper [letter]: a5

Made harbor-lines/ with texish.hocon, main.texish, chapters/introduction.texish and .gitignore
Set it with: cd harbor-lines && texish
```

What stands in brackets is the default, which Enter takes. Without a folder the project is made in the working directory. The manifest is then

```hocon
document {
  main = "main.texish"
  output = "harbor-lines.pdf"
  title = "Harbor Lines"
  author = "Ann Lee"
  language = "en-US"
  texish = "0.0.10"
}

defaults {
  paper = "a5"
}

packages {
  book = "1.1.0"
}
```

| Question | Option | Default |
|---|---|---|
| Title | `--title <text>` | the name of the folder, with spaces and capitals |
| Author | `--author <name>` | the `user.name` of git. Where there is none, an empty answer leaves the field out |
| Kind | `--kind <kind>` | `article`. The package is [`document`](packages/document.md) for that, and otherwise [the one of that name](packages/README.md): `book`, `letter`, `slides`, `resume` |
| Language | `--language <tag>` | `en-US` |
| Paper | `--paper <paper>` | `letter`. Any other goes to [`defaults`](#defaults). `slides` have a page of their own, so they are not asked, and take no `--paper` |

- **What an option says is not asked.** `--yes` asks nothing and takes the defaults. So it is too where no one can answer, as in a script: where the input or the output is no
  terminal, what is piped to the command is not read. `--title=` and `--author=` with nothing after them leave the field out.
- A wrong answer is told and asked again. Ctrl-D in place of an answer ends the command, and nothing is made.
- **No file that is there is written over.** In a folder with a `texish.hocon` the command stops. A `main.texish` that is there is kept, and gets a manifest and a
  `.gitignore`; then answer the question of the kind by the package that it uses.
- **`main.texish`** is short and can be set at once. It takes the title and the author from the manifest. In a language that [`\today`](fonts.md#languages)
  is not written out in, or needs a typeface of its own for, as Japanese does, a line `\date{…}` has the day in numbers. A book has its first chapter in a file of its own, in
  `chapters/`. Write over all of it.
- **`.gitignore`** names the PDF. No repository of git is made.
- **Nothing is fetched** by this command. The manifest names the package of the kind in the version that comes with your texish, and it is fetched when the project is first set.

### add

Start with a package in a folder beside the project, as [above](#packages-in-a-folder):

```sh
texish add ../signs
```

```text
made texish.hocon
added signs in ../signs
```

The first line is there only where there was no manifest, which is then made in the working directory. The manifest now
has:

```hocon
packages {
  signs { path = "../signs" }
}
```

A package is named in one of these ways, and several can stand in one command:

| Written | Is |
|---|---|
| `music` | the newest release of one of texish's own, `github.com/texish/music` |
| `music@1.0.3` | that release of it |
| `github.com/someone/seating` | the newest release of the repository at that address |
| `github.com/someone/seating@0.4.0` | that release of it |
| `github.com/someone/draft@` and 40 digits | one commit, by its whole id, for what has no release |
| `../signs`, `./signs`, `~/signs`, `/Users/ann/signs` | the package in that folder, or the typeface, where it has fonts and no manifest |
| `fonts/signs` | the same: what has a slash, and does not begin with a host such as `github.com`, is a folder |
| `google:Lora`, `"google:Playfair Display"` | the family of [Google Fonts](#google-fonts) |

Of a package that is part of texish, such as `document`, `texish add` says that it needs no entry.

```sh
texish add github.com/someone/seating
```

```text
fetching seating 0.4.0 from github.com/someone/seating
added seating 0.4.0 from github.com/someone/seating
```

- A release is a tag such as `v1.0.3`. An address is written without `https://` and `.git`.
- The entry has the name that the package gives itself in its own manifest.
- A package that is in the manifest already gets the state that you ask for: `seating 0.4.0 from github.com/someone/seating, was 0.3.0`. Where nothing
  would change, `texish` says `seating 0.4.0 from github.com/someone/seating is in texish.hocon already`.
- **A name alone means the repository that the manifest has for it.** To change the repository, give the address.
- What the packages need is fetched too, and not named in your manifest.

#### Grammars, color themes and files by their address

A word before the address says what it is of, `grammar:`, `codetheme:` or `file:`, and these may stand in one command with packages:

```sh
texish add grammar:https://github.com/ann/klingon-syntax/blob/v1.2.0/syntaxes/klingon.tmLanguage.json
texish add codetheme:../house/harbor-color-theme.json
texish add file:https://data.example.org/2026/stations.csv
```

```text
fetching klingon 1.2.0 from github.com/ann/klingon-syntax
added grammar:klingon 1.2.0 from github.com/ann/klingon-syntax: \begin{code}[klingon] uses it
added codetheme:harbor in ../house/harbor-color-theme.json: \set codetheme {harbor} chooses it
fetching stations from data.example.org
added file:stations from data.example.org: files:stations is its name in the document
```

| Written after the word | Is |
|---|---|
| the address of the page of a file at `github.com`, `gitlab.com` or `codeberg.org` | `git` and `file` |
| the address of the page of a folder there, or the first page of a repository | `git` and `folder`, in `files` alone |
| any other address with `https://` | `url` |
| what has no `https://` | the `path` of a file, or for `file:` of a folder too, from the folder that you are in |

- **Open the file in the browser and copy the address.** Where the page is of a tag that is a version, the entry has the `version`. Where it is of a branch, such as `main`, it has the
  `commit` that the branch is at now, and stays there. Any other tag is its commit too.
- **The name is that of the file without its endings**, and of a color theme without `-color-theme`; what cannot be in a name becomes a `-`. You may change it in the manifest: later
  commands know the entry by where it is, and keep your name.
- What is there already gets the state that you ask for: `grammar:klingon 1.3.0 from github.com/ann/klingon-syntax, was 1.2.0`. `extensions` and comments stay.
- **Another thing of the same name is an error**, since it would take the place of the first.
- Of a `url` the file is taken that is at the address now. Where the project or a package has one from that address already, it is that one, and the line says so:
  `added file:stations from data.example.org, the file that the package signs has`. In a manifest with a section `package` the entry gets its `sha256`.
- **A grammar may color parts in other languages by the grammars of these**, as one for web pages does with CSS. What neither texish nor the project nor its packages have of them is named once, when the grammar is
  added: `klingon colors source.css too, where a grammar for that is added`. Those parts are plain until then, and nothing else is amiss.
- Quote an address that has `?` or `&` in it, as the shell wants: `texish add "file:https://data.example.org/stations.csv?year=2026"`.

### remove

A package is named by its name or its address:

```sh
texish remove signs
```

```text
removed signs in ../signs
```

`remove` asks no network, and works also where another package cannot be read. Where a package that you take out is still
needed by another, the command says so, as `theorem 1.0.0 is still fetched, for solutions`. An emptied `packages { }`
stays.

A grammar, a color theme or a file is named with the word before it: `texish remove grammar:klingon`.

### update

```sh
texish update
```

```text
seating 0.4.0 from github.com/someone/seating, was 0.3.0
badges 1.0.0 from github.com/someone/badges is the newest
signs is in ../signs, and stays as it is there
draft at commit 3f9a2c1 from github.com/someone/draft stays there
```

`texish update seating` does the same for one package.

- **Only the first number stays fixed.** `update` takes the newest release with the same first number as the one you have.
  Where there is one with another, it tells you, since its macros may mean something else:

  ```text
  seating 1.0.0 is there too, and is not taken by itself, since its first number is another and its macros may mean something else: texish add github.com/someone/seating@1.0.0
  ```

- A commit and a folder stay as they are.
- **Of a family of [Google Fonts](#google-fonts)** the fonts are taken that are there now: `lora 38 from Google Fonts, was 37`. Only `texish.sum`
  is changed by that.
- **Grammars, color themes and files** go by the same rules: the newest release with the same first number, and a commit and a `path` stay. `texish update grammar:klingon`
  does it for one.
- **A `url` is fetched anew**, and you are told what changed: `stations: 41 kB from data.example.org, was 38 kB`, or `stations is as it was at data.example.org`. The
  checksum in `texish.sum` is changed with it, and a `sha256` in the entry too. All entries of the project with that address get the new file.
- **Where a package names the same address, its `sha256` says which file it is**, and the project gets no other: `stations stays as it was: the package signs says by a checksum which file it is, and at data.example.org is another now`.
  `texish update` takes the packages first, so a release that means the newer file brings it.

### packages

```sh
texish packages
```

```text
exam 1.0.0: named in texish.hocon
solutions 1.1.0: named in texish.hocon
theorem 1.0.0: needed by solutions
signs in ../signs: named in texish.hocon
grammar:klingon 1.2.0 from github.com/ann/klingon-syntax: named in texish.hocon
file:stations from data.example.org: named in texish.hocon
```

Each line has the version that is used and who asks for it. The address follows the version where the package is not one
of texish's own. Where one asks for another version than the one that is used, that version follows in parentheses, as
`named in texish.hocon, needed by exam (1.0.0)`.
Grammars, color themes and files follow after the packages, under the names that `remove` and `update` take, and then those that the manifests of packages name: `grammar:klingon: needed by signs`.
A manifest that names nothing gives `texish.hocon names no packages; those that are part of texish need no entry`.

### vendor

```sh
texish vendor
```

```text
copied seating 0.4.0 to vendor/github.com/someone/seating/@v0.4.0
signs in ../signs is not copied, since it is in a folder of yours
```

`vendor/` then has all that is fetched for the project, and the project needs neither the network nor the cache. Keep it
with the document, for an archive or a publisher.

- Run it again after `add` or `update`. Those two fetch into the cache, and say what `vendor/` has not got:
  `vendor/ has not got seating 0.4.0, and nothing is fetched for a project with that folder: copy it with texish vendor`.
- Grammars, color themes and files are copied too: `copied stations to vendor/data.example.org/@url.…`.
- It copies what is missing or was changed, and removes what is used no more: `removed vendor/github.com/someone/seating/@v0.3.0`.
  Where nothing is to do, it says `vendor/ has all that is fetched for this project`.
- Where nothing is fetched it says `nothing is fetched for this project, so there is nothing to copy`.
- `vendor/` holds such copies and nothing else. With anything else in it the command stops and touches nothing.

## Messages

Each names the manifest and the line, or the document and the line. A message about a
command names no line unless it is about one. Where the working directory is outside the project, a message that tells
you to type a command ends in `, in the folder` and the folder of the project.

| Message | What to do |
|---|---|
| `texish.hocon asks for texish 0.3.0, and this is 0.0.2: brew upgrade texish` | install a newer texish |
| `title is a text, such as "The Harbor Lines", and not a list` | write the value as the example shows |
| `defaults has no 'protrusoin'; did you mean protrusion?` | correct the name |
| `defaults has protrusion, hyphenation, …, and no 'parindent'; write it in the document` | write it in the document, or in a package |
| `defaults has no 'language'; it goes in the section document` | move the field |
| `defaults.protrusion is true or false, and not 'off'` | write one of the two |
| `\geometry: unknown paper size 'a55' (…)`, `\setmainfont: …`, with a line of the manifest | correct the value in `defaults` |
| `main is 'mian.texish', and there is no such file in …` | correct the name |
| `output: '../a.pdf' is outside the project, which is …` | name a file in the project, or use `-o` |
| `\includegraphics: 'plan.png' is in images/ and in data/: write images/plan.png` | write the path |
| `\includegraphics: there is no 'Harbor.jpg'; there is harbor.jpg` | write the name as the file has it |
| `\input: '../../notes.texish' is outside the project, which is …` | move or copy the file into the project |
| `\includegraphics: '/Users/ann/a.png' is an absolute path, …` | write the path from the root |
| `\includegraphics: cannot read file 'plan.png' (looked for …)` | write `./plan.png` for a file beside the chapter |
| `\readdata: files of texish.hocon has no 'statoins'; did you mean stations?` | correct the name, or add an entry to `files` |
| `\readdata: 'files:stations' is a name from texish.hocon, and there is none here; …` | give the folder a manifest with the section `files` |
| `\includegraphics: 'files:maps' is a folder: name a file in it, such as files:maps/harbor.png` | do that |
| `\includegraphics: 'files:logo/a.png': files:logo is a file and no folder, so nothing follows it` | write `files:logo` |
| `\input: files: is for data and pictures; commands from elsewhere are a package, which packages of texish.hocon names` | name the repository in `packages`, and write `\usepackage` |
| `\usepackage: the package 'music' is not in texish.hocon: …` | name it in `packages`, or correct the name |
| `\usepackage: 'theorem' is here only because solutions needs it: …` | name `theorem` in `packages` too |
| `music has no release 1.0.9; the latest is 1.0.3` | name a version that there is |
| `solutions needs theorem 2.0.0 and exam needs 1.4.0: …` | name `theorem` in `packages`, in the version that is to hold |
| `music 1.0.3 is not what texish.sum says: …` | ask its author why. If you trust the new one, remove its line from `texish.sum` |
| `music 1.0.3 was changed on this machine after it was fetched: remove …` | remove the folder that is named; texish fetches it again. To change a package, use a copy in a folder |
| `music 1.0.3 is not on this machine, and github.com cannot be reached` | connect once; from then on it is there |
| `music 1.0.3: there is no repository …` | correct the name or the address. A package that is part of texish is not named with a version |
| `packages.signs: version 0.2.0 is asked for, and the package in ../signs is 0.1.0` | correct the version, or remove it |
| `packages.signs.path: there is no texish.hocon in …, so it is no package, and no .ttf or .otf file, so it is no typeface` | give the folder a manifest with a section `package`, or put the fonts in it |
| `document is what texish.hocon says and cannot be set; \title changes the title` | choose another name for the variable |
| `there is a texish.hocon in … already, and it stays as it is: nothing is made` | the folder is a project: change its manifest, or name another folder after `texish new` |
| `the input ended before the last question: nothing is made` | answer each question, or take the defaults with `texish new --yes` |
| `'novel' is no kind of project: …` | give one of those named |
| `slides have a page of their own, which the package slides sets, and take no --paper` | leave `--paper` out |
| `cannot write harbor-lines/…: …; nothing is made` | correct what it says of the file or the folder |
| `Warning: harbor-lines.pdf is there, and texish will write over it: …` | move the file, or change `output` |
| `--title is for a new project: texish new --title` | the title of a document is in its manifest, or in `\title{…}` |
| `there is no texish.hocon in … or above: texish add makes one` | go to the folder of the project, or add a package |
| `texish add takes the packages to add, such as music, github.com/ann/signs@0.4.0 or ../signs` | say what to add |
| `texish remove takes the names of the packages to take out` | say what to remove |
| `texish vendor is for all packages of the project, and takes no 'music'` | leave the name out; so for `texish packages` |
| `texish add takes no -o` | leave the option out |
| `'https://github.com/ann/signs': write the repository as github.com/ann/signs, without https:// and .git` | write it as the message does |
| `'ann signs' is no package: write its name, such as music, a family of Google Fonts, such as "google:Playfair Display", a repository, such as github.com/ann/signs, or a folder, such as ../signs` | do one of these |
| `'1.0' is no version, such as 1.0.3, and no whole id of a commit, which is 40 digits from 0 to 9 and a to f` | write all three numbers, or all 40 digits |
| `music is asked for twice` | name it once |
| `file:stations is in texish.hocon already, and is another one, in ../a/stations.csv: …` | change its name in the manifest, or take it out |
| `two that are asked for would be file:stations: …` | add one, change its name in the manifest, and add the other |
| `'grammar:https://github.com/…': github.com/ann/klingon-syntax has no branch and no tag 'next'` | copy the address from the browser again |
| `'codetheme:https://github.com/ann/house': this is the page of a whole repository: …` | open the file, and take the address of its page |
| `'grammar:https://github.com/…': 'syntaxes' is a folder, and a grammar is one file` | the same |
| `'file:https://…/export?format=csv': the address does not end in the name of a file: …` | write the entry yourself, with a `name` |
| `'file:http://…': an address begins with https://, and nothing else is fetched` | write `https://`, or download the file and add its path |
| `'files:stations': the word before the colon is file` | `files:` is for the document, and `file:` for the command line |
| `'…': --offline asks github.com for nothing` | leave `--offline` out, or give the page of one commit that is on this machine |
| `signs has no release: name a commit of it, texish add github.com/ann/signs@ and its whole id` | add one commit |
| `signs 1.0.0 has no texish.hocon, so github.com/ann/signs is no package` | the repository is not a package of texish |
| `signs 1.0.0 calls itself 'a b', and the name of a package has letters, digits, - and _` | its author has to correct the name |
| `there is no folder '../sings'` | correct the path |
| `there is no folder 'ann/signs'; a repository is written with its host, such as github.com/ann/signs` | correct the path, or give the whole address |
| `'.' is the folder of the project itself` | name another folder |
| `there is no texish.hocon in …, so it is no package, and no .ttf or .otf file, so it is no typeface` | the same; or name the folder within it that has the fonts |
| `Google Fonts has no family 'playfair': …` | write the name as it is at [fonts.google.com](https://fonts.google.com), with its capitals and spaces |
| `'google:a/b': write the name of the family as Google Fonts has it, …` | give the name, or the address of its page |
| `there is no typeface 'lora'; if it is a family of Google Fonts: texish add google:Lora` | correct the name, or type the command. Whether there is such a family is not known before |
| `lora 37 is not what texish.sum says: its fonts were changed; for the family as it is now: texish update` | update, and look at the pages again |
| `lora 37: Google Fonts has Lora-Bold.ttf no longer; for the family as it is now: texish update` | the same |
| `lora is not on this machine, and cannot be fetched from fonts.google.com: …` | do it again; the reason is that of the connection |
| `lora is not on this machine, and fonts.google.com has no time for it now (its answer is 503): …` | do it again later |
| `lora: Google Fonts does not answer as texish … expects: …` | download the family in the browser and put its folder in `fonts/`; a newer texish may know the answer |
| `lora 37: Google Fonts gives no license of the family, so it is not taken` | the same, if you know that you may use it |
| `--offline asks Google Fonts for nothing` | leave `--offline` out |
| `packages.lora.google stands alone, …` | leave out what stands beside it: `texish.sum` has the version |
| `texish.sum: the lines of fonts.google.com/specimen/Lora do not go together: remove them` | do that; they are written anew |
| `there is no repository github.com/texish/sings, or none that all may read` | correct the name or the address. Of a name alone the message says how to add it if it is a family of Google Fonts |
| `document is part of texish and has no release of its own: \usepackage{document} needs no entry in texish.hocon` | only `\usepackage` it |
| `lmroman is a typeface that is installed: \setmainfont{lmroman} needs no entry in texish.hocon` | only choose it |
| `gentium is a typeface that has no release of its own: brew install edadma/tap/texish-fonts` | install the typefaces |
| `hindi is another name of the typeface devanagari: texish add devanagari, or brew install …` | add it by its own name, or install the typefaces |
| `alegreyasans is a typeface of the package alegreya: texish add alegreya, or brew install …` | do one of the two |
| `there is no typeface 'gentium' here: texish add gentium, or brew install …` | do one of the two |
| `there is no typeface 'harbor' here: the folder fonts/harbor has no .ttf or .otf file in it` | put the fonts in that folder itself, not below it |
| `\usepackage: 'signs' is a typeface, which \setmainfont{signs} chooses: it needs no \usepackage`, or `'harbor' has the typeface signs, …` | leave the `\usepackage` out |
| `the typeface 'signs' is a package here, and the folder fonts/signs too: …` | rename the folder, or take the package out |
| `the typeface 'signssans' is in the packages signs and signssans: take one of the two out` | take the one out of `packages` that you do not need: the second may be an older package of a typeface that the first has now |
| `the typeface 'signssans' is in the packages signs and maps, which other packages use: …` | name in `packages` the one whose typeface is meant |
| `the typeface signs has no license file: its typeface.license names OFL.txt, which is not there` | put the text of the license there, or ask its author |
| `the typeface signs has no font: …` | put the fonts in `fonts/`, or name them in `faces` |
| `the typeface signssans has no faces: write its fonts in typefaces.signssans.faces` | do that: only one that is alone in its package has all fonts in `fonts/` |
| `typeface is for a package with one typeface, and typefaces for one with several, …` | move what `typeface` has into `typefaces`, under its name |
| `typefaces.plans and typefaces.maps are both called 'Maps'` | give one another name or `title` |
| `typeface 'signs' has its sans-serif from another: there is no typeface 'Harbor Sans'` | correct `sans` in the section `typeface`, or name that typeface in `packages` |
| `typeface.faces: there is no 'fonts/signs.otf'; there is fonts/Signs.otf` | write the name as the file has it |
| `'blod' is no style; did you mean bold?` | correct the style |
| `typeface 'signs': fonts/A.otf and fonts/B.otf are both regular: …` | give one its `style`, or each its `sizes`, or take one out of the folder |
| `typeface 'signs': fonts/A.otf and fonts/B.otf are both regular at 9 points: …` | give the two `sizes` that have none in common |
| `--offline asks for no releases of github.com/texish/music` | name a version that is on this machine, or leave `--offline` out |
| `github.com cannot be reached` | connect, and do it again |
| `texish.hocon names no package 'sings'; there is signs` | correct the name |
| `texish.hocon names no package 'klingon'; the grammar of that name is grammar:klingon` | write it so |
| `texish.hocon says of music what texish cannot change without changing more: write it there yourself, music = "1.0.3"` | write the entry yourself |
| `texish.hocon says of music what texish cannot take out without changing more: take it out yourself` | edit the manifest yourself |
| `texish.hocon was changed meanwhile, and is left as it is: do it again` | run the command again |
| `cannot write texish.sum: permission denied` | make the file or folder writable |
| `…/vendor/notes.txt was not fetched, and texish vendor keeps nothing else in vendor/: move it somewhere else` | move the file |
| `…/vendor is a file, and has to be a folder` | rename the file |
| `…/vendor is a link: the packages in it have to be in the project` | remove the link |
| `music 1.0.3 is not in vendor/, and a project that has that folder fetches nothing: add it with texish vendor` | run `texish vendor` |
| `music 1.0.3 in vendor/ is not what texish.sum says: copy it again with texish vendor` | run `texish vendor` |
| `grammars.klingon needs a git with a file, a path or a url: texish has no grammars with releases of their own` | say where it is |
| `grammars.klingon has a git and no file: …` | name the file by its path in the repository |
| `grammars.klingon: github.com/ann/klingon-syntax 1.2.0 has no 'klingon.json'; there is syntaxes/klingon.tmLanguage.json` | correct the path |
| `files.maps.file: 'png' is a folder: write folder = "png"` | do that |
| `files.maps.file: 'png/a.png' is kept outside the repository, in Git LFS, …` | name its address with `url` |
| `files.stations.url begins with https://, and nothing else is fetched` | write the address with `https://`, or download the file and name its `path` |
| `files.stations.url does not end in the name of a file: …` | add `name = "stations.csv"` |
| `files.stations of the package signs has a url and no sha256, …` | add the checksum: `shasum -a 256 stations.csv` says it |
| `files.stations: data.example.org sends a page and no file: …` | the file is gone, or wants a login; find its new address |
| `files.stations: data.example.org has no such file (its answer is 404): …` | the same |
| `files.stations: data.example.org leads on to 'http://…', and only https is asked` | name the address it ends at, if that has `https`, or a `path` |
| `stations is not what texish.sum says: the file at data.example.org was changed; …` | look at what changed, and take the new one if it is right |
| `files.stations.sha256 is not that of the file at data.example.org, which is …` | look at what changed, and run the command that it names if you trust the file. In a package, which the message then names, only its author can correct it |
| `files.data.sha256 is …, and texish.sum has … for the same address, where files.stations in texish.hocon:5 has it from; …` | a package means another file than you have: run the command that it names if the newer one is right for you, and then the one that was stopped. Where you have the newer one already, the author of the package has to correct it |
| `files.data.sha256 is …, and files.stations in texish.hocon:5 has … for the same address, which gives one file only; …` | the same. Without a command in the message the two are of two packages: update these, or ask the authors |
| `stations is not on this machine, and data.example.org sends it too slowly: do it again later` | do that, or download the file and name its `path` |
| `cannot fetch maps 1.0.0 from github.com/ann/harbor-maps: it holds more than 50000 files` | name a smaller `folder` of it |
| `cannot fetch maps 1.0.0 from github.com/ann/harbor-maps: the list of its files has more than 64 megabytes` | the repository is too large for texish: download the file and name its `path` |
| `codethemes.harbor: the file has more than 4 megabytes, which is no color theme` | name another file |
| `codethemes.harbor: the theme builds on './base.json', which does not come with a url: …` | name the repository with `git` |
| `'themes' is no section texish knows; did you mean codethemes?` | correct the name |
| `music 1.0.3 is not on this machine, and --offline fetches nothing` | leave `--offline` out once |

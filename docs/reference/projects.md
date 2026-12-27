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

The manifest is written in [HOCON](https://github.com/lightbend/config/blob/main/HOCON.md). `//` and `#` begin a comment.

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
| `title`, `subtitle`, `author` | stand in the title block of [`document`](packages/document.md#the-title) and `book` until the document gives them itself; the PDF has the title and the author among its properties |
| `date` | the day of the document, `YYYY-MM-DD`. [`\today`](fonts.md#languages) gives it, the title block prints it, and the PDF names it as the day it was made, so that the same source gives the same file on any day |
| `language` | the language the text begins in, as with [`\language`](fonts.md#languages) |
| `keywords` | a list of texts for the properties of the PDF |
| `texish` | the least version of texish that the document needs. An older one stops, and says so |

Both paths stay inside the project.

Any other field is your own. One whose name is nearly that of a field above is warned of, `'tilte' is no field texish knows; did
you mean title?`, unless the manifest has that field too.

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

In a project these rules hold for every command that reads a file: `\include`, `\image`, `\includegraphics`, `\codefile`,
`\verbatimfile`, `\usfm`, `\readdata`, `\readgeojson`, `\readbibtex`, `\loadfont`, `\loadhyphenation` and `\use`.

| Written | Is |
|---|---|
| `images/harbor.jpg` | from the folder of the manifest, the root |
| `./plan.png`, `../plan.png` | from the file that says it |
| `harbor.jpg` | in the root, or in a folder of `assets`, not below them |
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
  first part was written. A path in a data file counts from the root.
- Fonts, grammars, hyphenation patterns and lists of words are found where texish is installed too, as everywhere.
- The files of a book that were set without a manifest may need `./` before some names. The message says where each was looked for.

A document **without** a manifest names what files it likes. `texish --root folder file.texish` sets one that is not your own: what is
outside the folder is not read, but for what comes with texish. Names are looked for as without a project, and a manifest above
the folder does not count.

## Packages in a folder

A package of your own, or one you work on, can be in a folder, in the project or beside it. The folder has a `texish.hocon` with
a section `package`, and each `.texish` file in it is a name for `\use`:

```text
signs/
  texish.hocon        package { name = "signs", version = "0.1.0" }
  signs.texish
  marks/arrow.png
```

```hocon
packages {
  signs { path = "../signs" }
}
```

`\use{signs}` then finds it there, also where texish has a package of that name.

- **It has a root of its own**: `\image{marks/arrow.png}` in `signs.texish` is its own picture, by the same rules and with its own
  `assets`. It cannot name a file of the project. A name that the document gives to one of its macros is the document's.
- `fonts/`, `grammars/`, `hyphenation/` and `words/` in it are looked in as those of the project are.
- It names the packages it needs in `packages` of its own manifest. The document uses only those that its own manifest names, and
  the packages that come with texish. What the manifest of the project says of a name holds for all.
- `texish` in the section `package` is the least version of texish that it needs.

An entry with a version, or with `git`, is checked and no more yet, and texish says so in a warning: `\use` takes the package that
is installed with texish, whatever version the manifest names.

```hocon
packages {
  book = "1.2.0"
  signs { git = "github.com/ann/signs", version = "0.1.0" }
}
```

## Messages

Each names the manifest and the line, or the document and the line.

| Message | What to do |
|---|---|
| `texish.hocon asks for texish 0.3.0, and this is 0.0.2: brew upgrade texish` | install a newer texish |
| `title is a text, such as "The Harbor Lines", and not a list` | write the value as the example shows |
| `main is 'mian.texish', and there is no such file in …` | correct the name |
| `output: '../a.pdf' is outside the project, which is …` | name a file in the project, or use `-o` |
| `\image: 'plan.png' is in images/ and in data/: write images/plan.png` | write the path |
| `\image: there is no 'Harbor.jpg'; there is harbor.jpg` | write the name as the file has it |
| `\include: '../../notes.texish' is outside the project, which is …` | move or copy the file into the project |
| `\image: '/Users/ann/a.png' is an absolute path, …` | write the path from the root |
| `\image: cannot read file 'plan.png' (looked for …)` | write `./plan.png` for a file beside the chapter |
| `\use: 'theorem' is here only because solutions needs it: …` | name `theorem` in `packages` too |
| `packages.signs.path: there is no texish.hocon in …, so it is no package` | give the folder a manifest with a section `package` |
| `document is what texish.hocon says and cannot be set; \title changes the title` | choose another name for the variable |

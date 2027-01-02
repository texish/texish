# Packages

The design of texish's packages: each in a repository of its own, named with its version in a manifest beside the
document, and fetched by the `texish` command. Fetching, the commands and the first package with a repository of its own, `chess`, are
built; the order of work is at the end.

The rules for coordinates, versions, hashes and the cache are those of avin's packages (its spec, "Packages"), so there
is one set of rules to know. Where texish differs, it says so here.

## What a document does

A document with no manifest works as it always has: `\usepackage{music}` finds the package that came with the installation.
Nothing is fetched, and nothing has to be set up.

A document that is to give the same pages in ten years has a manifest, `texish.hocon`, beside it:

```hocon
document {
  texish = "0.1.0"
}

packages {
  book = "1.2.0"
  music = "1.0.3"
  seating { git = "github.com/someone/seating", version = "0.4.0" }
  house { path = "../house-style" }
}
```

- **`texish`** is the least version of the engine it is set with.
- **A name with a version** is one of texish's own packages: `music = "1.0.3"` is `github.com/texish/music` at the tag
  `v1.0.3`. A package of anyone else's gives its coordinate in full.
- **`path`** is a directory, for a package being written beside the document. **`commit`** is a commit by its whole id, avin's `rev`.
- The manifest is the nearest one above the document's own file, so the chapters of a book, set alone, use the book's.

**With a manifest, a package it does not name is not found**, though the installation has it. A document that quietly
took one from the installation would change with the next `brew upgrade`. The message says what to type:

```text
\usepackage: the package 'music' is not in texish.hocon: add it with texish add music
```

A file beside the document, as `\usepackage{mymacros}` finds today, needs no entry, and neither does a package that
[stays with the engine](#what-stays-with-the-engine). Which of the installed packages have to be named is said by the installation, in its
`packages/texish.hocon`: those that are in this list.

## What a package is

A repository whose root holds a `texish.hocon` with a `package` block, and its files:

```hocon
package {
  name = "diagram"
  version = "1.0.0"
  texish = "0.1.0"
  description = "Block diagrams, flowcharts, automata and entity-relationship diagrams"
}
```

A package that uses others names them in `packages`, as a document does.

- **Each `.texish` file at the root is a name for `\usepackage`.** A package `weaving` that holds `weaving.texish` and
  `knitting.texish` lets a document `\usepackage` both. Files in directories are
  the package's own.
- **`fonts/`, `grammars/`, `codethemes/`, `hyphenation/` and `words/`** in it are looked in as those of the installation are, so a package can
  bring a typeface, the colours of a language or a color theme.
- **One name comes from one package.** Two packages in a document that both hold `chart.texish` are refused, naming
  both. A file beside the document that has the name of a package is asked for as `\usepackage{./chart}`, and may itself begin
  with `\usepackage{chart}` to change a part of it.
- **A package finds its own files and those of the packages its manifest names**, and no others, so one that forgot to
  name something fails for its author and not for its users.
- **A name with a capital in it is the package's own**: it begins with the name of the package, or a short form of it, as
  `\bookOpening` does. The others are for documents, to use, to set or to define anew.
- A package is macros. It is read by the engine, and like any document it has no command that runs a program.

## Which version

**The highest that any manifest asks for, and never a newer one that nobody named.** If the document asks for `math`
1.0.0 and `exercises` asks for 1.2.0, both get 1.2.0. There is one copy of a package in a document, because macros share one
set of names. The versions follow from the manifests alone, so a new release changes nobody's pages until they ask.

`texish.sum`, beside the manifest and kept in git with it, has the SHA-256 of each package fetched. One that later comes
out different, because a tag was moved, is refused. It is a check and not a list of choices: the manifest has those.

## Fetching

Setting a document fetches what the cache has not got, says so in one line for each package, and from then on needs no
network. The cache is shared by all documents: `~/Library/Caches/texish/pkg/<coordinate>/@v<version>/`, and
`~/.cache/texish/…` on Linux. A package is cloned with `git` over `https`, put in place whole or not at all.

| Command | |
|---|---|
| `texish add music` | names the newest release of the package in the manifest, which it makes if there is none, and fetches it; `music@1.0.3`, `github.com/someone/seating`, a commit by its whole id and a folder work too |
| `texish remove music` | takes it out, by its name or address |
| `texish update [name...]` | names the newest releases with the same first number, saying from what to what; one with another first number is only told of |
| `texish packages` | what the document uses, at which versions, and who asked for them |
| `texish vendor` | copies the fetched packages into `vendor/` beside the manifest, which is then used and nothing fetched: for an archive, or a publisher. Packages in folders are not copied |

`--offline` refuses to fetch. A file that has the name of a command is set with `texish ./add`.
[The reference](reference/projects.md#the-commands) says what each command prints.

## What stays with the engine

`typefaces`, `base`, `document`, `todonotes` and `drawing`, which the packages that draw share, stay in the engine's repository and always come with it, at its version. They are the
format itself: their macros and the engine's commands change together, and a version of one without the other would not
work. They need no entry in a manifest.

The rest go to repositories of their own:

| Repository | `\usepackage` names |
|---|---|
| one each | `barcode`, `bibliography`, `book`, `box`, `calendar`, `chemistry`, `chess`, `chords`, `circuit`, `diagram`, `exercises`, `glossary`, `letter`, `map`, `math`, `music`, `plot`, `railroad`, `resume`, `slides`, `timing`, `units`, `usfm`, `venn` |

A family is one repository because its members are built on one another and are released together.

**The installation still brings all of them**, at the versions named in the engine's own `packages/texish.hocon` when it
was released. The archives are made from the tags of those versions, so that the installed package is the one that `texish add`
fetches. So `brew install` gives everything and works with no network, and a release of `music` does not wait for
one of the engine.

In the engine's repository `packages/chess.texish` is a link to `../../chess/chess.texish`: the repositories of the packages
lie beside the engine's, and whoever runs the engine from its source has `\usepackage{chess}` as they stand there. A package that is
being worked on is so tried at once by all that the engine has. One that is not there is told of by the tools with the command that clones it.

## The page of a package

It is the `README.md` of its repository, and there is no other: what the package is for, `texish add chess`, and all that it does. So the page of a
version is at `github.com/texish/chess/blob/v1.0.0/README.md`. Its links to pages of the engine are to the version that
the package asks for in `texish`. The files that its examples read are in `examples/`.

The engine's [list of the packages](reference/packages/README.md) leads to all pages, and its
[list of commands](reference/commands.md#commands-of-the-packages) too, at the versions in `packages/texish.hocon`. `tools/docs-commands.zsh --write`
sets the links, and fails without `--write` where one is another, so the pages at a tag of the engine lead to those for that release.

## Typefaces

An installation of texish has few typefaces: Latin Modern with its math, New Computer Modern, JetBrains Mono, Noto Serif and
Noto Sans, Alegreya Sans, the signs and emoji of Noto, and Bravura. These are what a document starts in, what formulas and code are set in,
what stands in for another, and what the packages name. **A package names no other typeface outright**, so that it works in
every installation; one that has a choice, as `music` has with `musicfont`, starts with one of these.

The others are in `texish-fonts`, installed beside it. Those under `separate` in `typefaces/list.hocon` stand in for no other
unless a project names them. Without `texish-fonts`, a document that asks for one is told:

```text
there is no typeface 'gentium' here: brew install edadma/tap/texish-fonts
```

A project can name a family of Google Fonts, `lora { google = "Lora" }`. It is fetched over `https` and made a package in the cache, with a manifest that says
its license and the style of each font, so that all else is as for any package. What Google's answers look like, which is described nowhere, is known in
`texish/project/google.avin` alone. The files are held by `texish.sum`, with their addresses.

In a [project](reference/projects.md#typefaces) a typeface can be a package too, and the message names `texish add gentium` first. A package may have several,
in its section `typefaces`: `lmroman` has the roman, the sans-serif, the monospaced and the math font of Latin Modern, `alegreya` has Alegreya Sans, and `newcm` New
Computer Modern Math. The description of each in `typefaces/` says in `package.name` which package has it. Typefaces of other makers are packages of their own, as `garamondmath` beside `ebgaramond`.

The same is said with the first character of a script that no font here has, where texish knows a typeface for the script.
Which typefaces there are, and for which scripts, is known from the descriptions in `typefaces/`, which are
built into the engine, and not from the fonts. A typeface is whole in one place or the other, so none has only some of its faces.

The files of these typefaces are looked for beside the document, then in the installation of texish, then in `texish-fonts`. Both are found from
where the program is, through any links to it.

## Sorted lists in a package

A package that prints a sorted list takes the order and the headings from the engine, so that they are those of the
document's language, or of the one that `\set sortlanguage` names.

- **A list with pages**, filed with `\addlistentry`, is printed by `\indexlist[group=macro]{list}{format}`. The macro is
  run before each group as `\macro{kind}{heading}`. `index` and `glossary` are made so.
- **Any other list** is given by `\sortedgroups\w{items}{text}`, with the text to sort each item by. It is a sequence of
  maps, one for each group: `\g.kind`, `\g.label` and `\g.items`.

The option `levelsep=macro` of `\indexlist` names what stands between an entry and its subentry in a cross-reference, `continued=macro` is run after an
entry that has subentries, and `ranges=marked` leaves pages one after another apart.

A list with nothing in it sets nothing, not even its heading, and is warned of, as an empty glossary is.

A command that prints a list takes `note`, text to stand between the heading and the list, and gives it to `\documentHeadNote{\note}`
of `document` after the heading, so that the notes of all lists look alike: `\printindex[note=…]`, `\printglossary[note=…]`,
`\printacronyms[note=…]` and `\printbibliography[note=…]` do.

The kind is `letter`, with the heading of the language beside it, or `number`, `symbol` or `other` with none. For these
`\indexgroupname{kind}{heading}` of `document` has the words, which a document may change; so a package uses it and
prints no words of its own.

    \for\g{\sortedgroups\w{\names}{\w}}{
      {\bfseries\indexgroupname{\g.kind}{\g.label}}\par
      \for\w{\g.items}{\w\par}
    }

## Tests

A package's tests go with it. They are avin programs, as now, that set a document and look at its boxes, so a package's
repository has a `tests/` directory that is an avin package depending on texish, by its address and the version that the
package asks for:

```text
chess/chess.texish
chess/texish.hocon
chess/README.md
chess/tests/avin.hocon          texish { git = "github.com/texish/texish", version = "0.0.4" }
chess/tests/chess/boards.avin   module chess
```

`avin test tests`, in the folder of the package, runs them. What they read documents with is the module `texish.testing`,
which the engine's own tests use too and which anyone who writes a package can use. A test finds the package in the folder that it is
run in, and `drawing` and what else is part of texish where `TEXISHHOME` says, or in the installed texish.

| In `texish.testing` | |
|---|---|
| `once`, `using`, `attempt`, `attempted`, `settled`, `stopped`, `failing` | read a document to its end or its mistake, once or until its references settle; `files:` are there only for the test |
| `Run`, `start` | a document that is read a piece at a time, with its boxes, pages, warnings and values |
| `FixedFonts`, `StyledFonts`, `ChosenFonts` | fonts of known measures, which need no file |
| `CatalogueFonts`, `fileOf` | the typefaces that texish knows, as if all were installed: which file a text is set from |
| `texts`, `inside`, `isLine`, `runsIn`, `runWith`, `sheetTexts`, `marksOn` | what is in a box or on a sheet |
| `pagesOf`, `settledPages`, `Pages`, `Word` | the words of a document, each with its place and font |
| `picturesOf`, `opsOf`, `labelsIn`, `stampsIn`, `patchesIn`; `diagram`, `Diagram` | pictures: their steps, texts, signs and rectangles; one with all its transformations carried out |
| `looksIn`, `lookOf`, `penWidths`, `strokeInks` | the typeface, size and ink of texts, and the lines of pictures |
| `assertNear`, `assertHas`, `assertLacks`, `assertInOrder`, `refuses` | checks |

While the engine is worked on, `tools/packages.zsh` tries packages with it as it is: their tests, built with the
working copy in place of the release that they name, and the examples of their pages. The engine's gate has it try every package, at the versions
of the release, so a change in the engine that breaks one is found there and not by a user. Tests that hold several packages
to one rule stay with the engine.

## Order of work

1. The manifest read and checked, `path` packages, and the search they change.
2. Fetching, the cache and `texish.sum`.
3. The commands.
4. `texish.testing`, then one package moved, `chess`, to prove the whole way from its repository to a page. Built.
5. The others moved, by `tools/move-package.zsh`, and the installation built from them.

The moves come after text shaping, which touches the packages and their tests, and before the first release, so no
document has to change where it finds a package.

What it needs is there: HOCON with the place of every value (`avin-lang/hocon`), and in avin's library running `git`,
file locks for the cache, and hashes.

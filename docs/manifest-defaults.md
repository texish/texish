# Defaults in the manifest

A project may say in its manifest what its documents begin with, where that is not what texish begins with:

```hocon
defaults {
  protrusion = false
  hyphenation = false
  paper = "a5"
  mainfont = "EB Garamond"
}
```

It is one place for a book, its cover and a chapter that is set by itself, which each would have to say it otherwise. The names of commands are those of [LaTeX's names](latex-names.md), [typefaces](document-typefaces.md)
and [marks in the margin](protrusion.md).

## 1. The rule

**A default acts as its command does on a line before the first of the document.** All else follows from that:

- **The source holds over it**, for the document or for a group, as a later command holds over an earlier one.
- **It is the document that says it, not a package.** A typeface that a package proposes gives way to it, as it does to `\setmainfont` in the source.
- **A package that sets its own page has it.** `slides` sets the size of a slide, `letter` and `resume` their margins, and a `paper` or `margin` of the manifest gives way there to what they set. `book` leaves both as they are.
- **The paper goes before the option `--paper`**, which is for a document that does not say it.
- **Whatever it can say, a command can say.** A file that leaves the project can say the same by itself.

`language` in `document` works in this way already. It stays there, since it also says what the document is.

## 2. The fields

| Field | Value | The same in the source |
|---|---|---|
| `protrusion` | `true` or `false` | `\microtypesetup{protrusion=false}` |
| `hyphenation` | `true` or `false` | `\hyphenpenalty=10000`, which also keeps `\-` from parting a word; a hyphen that is written may still end a line |
| `paper` | a name or a size, `"a5"`, `"6x9"`, `"148x210mm"` | `\geometry{paper=a5}` |
| `margin` | a length, `"1in"` | `\geometry{margin=1in}` |
| `mainfont` `sansfont` `monofont` `mathfont` | a typeface, a file or a folder, as the command takes it, without options | `\setmainfont{EB Garamond}` and its kin |

`true` for the first two is what texish does by itself. It is there so that a project can say it. For `hyphenation` it runs no command.

`paper` and `margin` are one `\geometry`, for a small paper that has no room between the margins of a large one. A value is characters: a backslash or a comma in it is none of the command's.
A file or a folder is looked for from the folder of the manifest.

**What is left out, and why.** The list is short on purpose: a design in two places is hard to find one's way in.

- **The four margins one by one**, and the size of the text on the page. `margin` is there since many want narrower ones than LaTeX's, which texish begins with; what is finer is the design of a page.
- **The size of the text, the distance of the lines, headings, indents.** They are the design. They belong in the document or in a package, which a project can have in its own folder.
- **Options of fonts**, `Scale=0.9` and the like. With them the choice is a matter of design too.
- **Any setting by its name.** It would be a second language for the same thing, and what is misspelled could not be told from what is unknown.

## 3. Where it holds

- For every document that has the manifest: `texish`, `texish cover.texish`, `texish chapters/lines.texish` and `texish -`.
- **Not in the manifest of a package that a document uses.** There it is for whoever sets a file in the folder of the package, as its `packages` are.
- The document cannot read it as it does `document.title`. What holds is asked as it is without a manifest, by the settings.
- `texish add`, `remove` and `update` leave the section as it is.

## 4. Messages

All are errors with the line of the manifest, but those of a section that is not known.

| Written | Said |
|---|---|
| `protrusoin = false` | `defaults has no 'protrusoin'; did you mean protrusion?` |
| `parindent = "0pt"` | `defaults has protrusion, hyphenation, paper, margin, mainfont, sansfont, monofont and mathfont, and no 'parindent'; write it in the document` |
| `language = "fr"`, and any other field of `document` | `defaults has no 'language'; it goes in the section document` |
| `paper = "a5"` in no section | the warning of today, `it goes in the section defaults` |
| `protrusion = off` | `defaults.protrusion is true or false, and not 'off'` |
| `paper = "a55"` | what `\geometry` says of it |
| `mainfont = "Harbour"` | what `\setmainfont` says of it, with the advice of `texish add` |
| `default { … }` | the warning of today for a section that is not known, `did you mean defaults?` |

A texish before 0.0.5 only warns of the section and sets the document without it. `texish = "0.0.5"` in `document` stops it.

## 5. The work

One piece, after piece 3 of the marks in the margin, which makes `\microtypesetup`: the section in `texish/project/manifest.avin`, each with its place; where the language of the manifest is given to the engine, the defaults are given too, through what the
commands themselves call; the pages `projects.md`, `for-ai-models.md` and `decisions.md`.

To be tested, beside each field and each message: the source holds over each; a group ends what it says; `\usepackage{book}` and a package that proposes a typeface; `slides` with a `paper` and `letter` with a `margin`; a chapter by itself; a package's own manifest; a page of the document with a
default is the same, pixel for pixel, as one with the command on its first line.

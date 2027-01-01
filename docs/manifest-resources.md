# Grammars, color themes and files in the manifest

A manifest names the packages of a project. It names three more things that a document may need from elsewhere: the **grammar** of
a language for its listings, a **color theme** for them, and **files** such as data, a bibliography or pictures.

```hocon
document { main = "main.texish", texish = "0.0.8" }

grammars {
  klingon { git = "github.com/ann/klingon-syntax", version = "1.2.0", file = "syntaxes/klingon.tmLanguage.json" }
}

codethemes {
  harbor { path = "../house/harbor-color-theme.json" }
}

files {
  stations { url = "https://data.example.org/2026/stations.csv" }
  maps { git = "github.com/ann/harbor-maps", commit = "3f9a2c1d5e8b4a6f7c0d1e2f3a4b5c6d7e8f9a0b", folder = "png" }
}
```

```text
\set codetheme {harbor}
\begin{code}[klingon]
…
\end{code}
\codefile{greeting.kli}
\set stations = {readdata("files:stations")}
\includegraphics{files:maps/harbor.png}
```

- **The name on the left is the name in the document**: `klingon` for `\code`, `harbor` for `codetheme`. A file has `files:` before its
  name, so that one sees on the page that it is none of the project's own.
- **All is fetched once, as packages are**, by the manifest and never by a command in the document. `texish.sum` has a checksum of each, `--offline`
  fetches nothing, and `texish vendor` copies what was fetched into the project.
- **What was fetched stays the same.** Where another machine finds something else at the address, texish stops, until `texish update` takes the new one.
- **Without a manifest** a grammar or a theme works too, as a file beside the document. For grammars that is so today.

Three choices were the user's, [at the end](#8-the-choices): the form `files:stations`, where the checksum of a `url` stands, and
how finely a theme colors. What was recommended there was taken. How it is used is in the manual: [projects](reference/projects.md#grammars-color-themes-and-files) and [code](reference/code.md).

## 1. What was so before

Tried with texish 0.0.5 and read in the source of 0.0.6:

- `klingon.tmLanguage.json` beside the document, or in `grammars/` of the project or of one of its packages, is found by `\code[klingon]`. One of a package
  goes before a shipped one: a `python` there colors the document's Python.
- `\codefile{greeting.kli}` does not find that grammar. It is set plain with a warning, though the grammar has `"fileTypes": ["kli"]`. The endings are a list within texish.
- Where two packages have a grammar of one name, the one of the first in the manifest is taken, and nothing is said.
- A grammar that includes another, `source.python`, has nothing from it, and nothing is said.
- A grammar in the older form of XML is an error that speaks of JSON.
- `codetheme` knows its thirteen themes and `print`. A theme is ten colors, one for each kind of token.
- `grammars`, `files` and `codethemes` in a manifest are only warned of, so an older texish sets the document without them. `texish = "0.0.8"` stops it.

## 2. What the three have in common

### Where a thing is

| Fields | Is | In |
|---|---|---|
| `git` with `version`, and `file` | a file of a release of that repository | all three |
| `git` with `commit`, and `file` | a file of one commit, by its whole id | all three |
| `git` with one of these, and `folder` | a folder of it with all that is below; `"."` is the whole | `files` |
| `path` | a file on this machine, from the folder of the manifest; in `files` a folder too | all three |
| `url` | one file at that address | all three |

- **A section of its own for each kind**, and not a `kind` in `packages`: the name on the left is used in another way in each, and `python` may be a grammar and a package.
- **`file` or `folder`, and never both.** `file` with the path of a folder is an error that says to write `folder`. So a repository that turns a file into a
  folder changes nothing in silence.
- **`version` means the tag `v1.2.0`, or `1.2.0` where there is none.** Packages have only the first, but these repositories are not made for texish. What has other tags is named by its commit.
- **The names have the letters of package names**: letters, digits, `-` and `_`.
- **A `path` may lead out of the project**, as that of a package may, since it is the manifest that says it. It is not fetched, has no checksum and is not copied by `texish vendor`.
- **`path` beside `git`** works as in `packages`: the project uses the folder, and who fetches the manifest as that of a package uses the repository.

### Fetching

- **From a repository only what is named is fetched**, not the whole. Grammars and themes are often in large ones. Tried with the repository of VS Code: git asked for the commit without the files
  (`--filter=blob:none`) had 1.1 megabytes in a second, and then one theme of 12 kilobytes. GitHub, GitLab and Codeberg all answer so; a server that cannot sends all, and the result is the same.
- **The license comes with it**: files `LICENSE`, `COPYING` and `NOTICE` in the root of the repository, with whatever ending, are kept beside what was named. Most licenses ask that a copy has them, and `vendor/` is such a copy.
  Whether a thing may be used is the affair of the author of the document. The manual says so, and texish does not judge.
- **A `url` is `https` and nothing else.** `http://`, a password in the address, a port and a number for a host are errors of the manifest. No password is asked for or sent. A query is allowed, since many
  portals of data need one.
- **A redirection is followed, up to five**, each by the same rules. GitHub's own downloads need one. The address in the manifest is the one that counts.
- **A page of HTML in place of a file is an error**, unless the name ends in `.html`, `.htm` or `.xhtml`: it is what a portal sends when the file is gone.
- **Nothing is unpacked.** A `.zip` is a file. A folder comes from a repository or a `path`.
- **An entry has at most 256 megabytes**, as a package has. One number to know, and enough for the pictures of a book. What a hostile server could do beside that has bounds
  that nobody else meets: 50000 files, 64 megabytes for the list of them, 1 gigabyte for what git fetches, 4 megabytes and 16 files for a color theme, and an hour for the whole.
- Links in a repository, and repositories within it, are left out. A `file` that is a link is an error, and so is one that Git LFS keeps elsewhere.

### Checksums, the cache and `vendor/`

- **`texish.sum` has a line for each entry**: the address with the file or folder after `//`, the state, and the checksum of all that was kept for it:

  ```text
  data.example.org/2026/stations.csv url sha256:0b77…
  github.com/ann/harbor-maps//png r3f9a2c1d… sha256:91c4…
  github.com/ann/klingon-syntax//syntaxes/klingon.tmLanguage.json v1.2.0 sha256:6f1b…
  ```

  No address of a package has `//`, so the same repository can be both. A space in a name is written `%20`, and a `%` `%25`. The checksum of a `url` is that of the file itself, as `shasum -a 256` says it.
- **A `url` needs no checksum in the manifest.** The first that is seen is believed and written into `texish.sum`, as with a family of Google Fonts. Whoever has one from the publisher
  can add `sha256 = "…"`, which then holds for the first time too.
- **One address gives one file.** Two entries with another `sha256` for one address are an error that names both, and so is a package's that differs from the line by which an entry of the project is held.
  The lines do not stand side by side, since the address gives only one of the files, and the document would then depend on the cache of the machine.
  The commands go by it: `texish update` changes all entries of the project with the address, and `texish add` takes the file that one of them or a package has from there already. A package, which the project cannot
  change, goes before both, and the command says that it did.
- **In the manifest of a package a `url` must have its `sha256`**, and in that of a project with a section `package` too, which `texish add` writes. Otherwise each user would believe what is there on the day, and the author would never hear that it changed.
- **What is in the cache is used without asking.** So a document does not notice a change at the address on the machine where it was fetched; another machine does, and stops. `texish update` asks.
- **The cache and `vendor/` are those of packages**, with the same rules for one program at a time, for what was changed on the machine, and for what is no copy. An entry is beside the versions
  of its address, with a mark for its file or folder, and never within the folder of a package.

### Packages

**A package may have all three sections in its manifest**, and it is there that they are of most use: a package `klingon` with the grammar, a house style with its theme.

- **Its grammars and themes are for the document too**, as those in its folders are today.
- **Its files are its own.** `files:logo` in a macro of the package is the package's, `files:logo` in the document the document's, by the rule that a name counts from where it was written.
- There is no highest version among them: each manifest has its own entries.

## 3. Grammars

**Which grammar is meant**, the first that there is:

1. for code in a file of a package, that package's own;
2. the project's: a file beside the document, one in `grammars/`, or an entry of the manifest;
3. that of a package;
4. the one that texish brings.

**So the manifest wins over what is shipped.** Who names a grammar wants that one, and pages must not change when a newer texish brings the language. Two of one name within the second step are an error, since
one of them is surely forgotten. Two packages with different grammars of one name are an error too, where the name is used and the project has none: it says which packages, and that an entry of
the project settles it. The same bytes twice are no matter.

**Endings, for `\codefile`.** The project's grammars are asked first, then those of packages, then texish's list. What a grammar says is its `fileTypes`. Grammars made for VS Code often have none, as the five that texish has from there,
so an entry can say it:

```hocon
grammars {
  perl { path = "perl.tmLanguage.json", extensions = ["pl", "pm"] }
}
```

- `extensions` stands in the place of `fileTypes`. Here `.pl` is Perl in this project, and no longer Prolog.
- One ending in two of the project's grammars is an error for a file with it, unless the `\codefile` has a `lang`.
- A grammar in `grammars/` without a manifest has its `fileTypes`, so the example `greeting.kli` works there too.

**Grammars that include others.** An include names a scope, `source.python`, and not a file. It is looked for among all grammars of the document in the order above, whatever they are called. The package
`highlighter` can do that from 0.4 on; the item on languages brings it for the shipped ones, and here the project's join them. An include that nobody has leaves
that part plain. That is usual, a Markdown grammar names dozens, so setting the document says nothing of it. `texish add` says it once: `klingon colors source.css too, where a grammar for that is added`. Several are in
one line, and a grammar that comes in the same command is not among them.

**Forms.** JSON, and the older XML of TextMate, `.tmLanguage`, since many repositories have only that. Which it is, is seen in the file and not by its name. It is read in `highlighter`, where
other programs have it too. Not read are `.sublime-syntax`, another language altogether, and grammars in YAML or CSON, from which their authors make the JSON; the error says so.

**A grammar with a pattern that does not compile** works without that rule, and one warning names the grammar and the pattern, where a listing met it.

## 4. Color themes

**A theme is a file in the form of VS Code**, of which there are thousands. No second form is made: one's own is short in it too.

```json
{
  "colors": { "editor.foreground": "#222222", "editor.background": "#f7f4ec" },
  "tokenColors": [
    { "scope": "comment", "settings": { "foreground": "#777777", "fontStyle": "italic" } },
    { "scope": ["keyword", "storage"], "settings": { "foreground": "#7a1f3d", "fontStyle": "bold" } },
    { "scope": "keyword.operator", "settings": { "foreground": "#222222", "fontStyle": "" } }
  ]
}
```

- **Where it is found**: `harbor-color-theme.json`, the usual name of such a file, beside the document or in `codethemes/` of the project or of a package; or an entry in `codethemes`, where the file may have
  any name. The order is that of grammars, with the built-in themes last.
- **The section is `codethemes`, not `themes`**, after the setting `codetheme`. A theme is something else in texish already: a file of styles that `\usepackage` reads ([styling](styling.md#themes)).
- **Single scopes are kept.** A theme file is applied to the scopes of the grammar, as VS Code does: the innermost scope that a rule speaks of gives the color, the longer selector before the
  shorter, and the later rule before an equal one; color and cut each by themselves. In the theme above `keyword.operator` is not bold. Reduced to ten kinds it would be, and VS Code's Monokai, with more than sixty scopes, would no longer look like itself.
- **The built-in themes stay as they are**, ten colors each, so no page changes.
- **Bold, italic, underline and strikethrough** are set. Without a bold or an italic of the code font its color is left, as with `print` today.
- **`include`**, by which one theme builds on another, is followed from the file, and what it names is fetched with it, within the same repository or folder. A theme from a `url` that has one is an error that advises `git`.
- Comments and a comma after the last item are allowed, as VS Code has them. Colors are `#rgb`, `#rgba`, `#rrggbb` or `#rrggbbaa`.
- The older `.tmTheme` in XML is read too, by the reader that grammars need anyway.
- **The background is not painted by itself**, since the built-in ones do not either: a listing on white paper is the usual thing. **`\set codebackground {theme}`** takes that of the theme. The built-in themes get
  theirs for it, and a dark theme becomes usable with one line. A theme that has none is then an error.
- `semanticTokenColors`, which need a compiler of the language, and the colors of the editor's windows are passed over. The manual says so.

## 5. Files

**`files:`, the name, and for a folder a `/` and the path in it.** `files:stations` is a file, `files:maps/harbor.png` one of a folder.

- **It works in each command that reads data or a picture**: `\includegraphics`, `\readdata`, `\readbibtex`, `\readgeojson`, `\codefile`, `\verbatiminput`, `\usfm` and `\loadhyphenation`, and in expressions, `readdata("files:stations")`.
- **Not in `\input` and `\usepackage`**, which say what to do instead: commands from elsewhere are a package, which has a name, a version and files of its own. Fonts are named in `packages` already.
- **What a file is, its own name says**: `stations.csv` at the end of the `url` is CSV. Where an address does not end in a name, as `…/export?format=csv`, the entry has `name = "stations.csv"`.
- **In a folder the rules of the project hold**: the case of letters must be right, and `..` does not lead out. `assets` has no part in it.
- **A name with `files:` is always from the manifest.** A file of the project that is really called so is written `./files:stations`. Without a manifest `files:` is an error that says there is none; today it is a file's name like any other, which nobody will have used.
- `\readdata{files:maps}` for a folder is an error that names a file in it.

**No `texish.hocon` is wanted in the repository.** That is the difference from a package: any repository will do.

## 6. The commands

`texish add` takes the new kinds with a word before them, as `google:` is one:

```sh
texish add grammar:https://github.com/ann/klingon-syntax/blob/main/syntaxes/klingon.tmLanguage.json
texish add codetheme:../house/harbor-color-theme.json
texish add file:https://data.example.org/2026/stations.csv
```

- **The address is the one in the browser**, that of the page of the file or folder at GitHub, GitLab or Codeberg. Texish makes `git` and `file` of it, or `folder`. A tag that is a version gives `version`, and a branch the commit that it is at now.
  So nobody types forty digits. Any other address is a `url`.
- The name on the left is that of the file without its endings: `klingon`, `harbor`, `stations`. It may be changed in the manifest.
- **`texish remove grammar:klingon`** takes an entry out.
- **`texish update`** goes over these entries too, by the rules of packages: the newest release with the same first number; a commit and a `path` stay. **A `url` is fetched anew**, and what changed is told:
  `stations: 41 kB from data.example.org, was 38 kB`. A `sha256` in the entry is changed with it. `texish update file:stations` does the same for one. The packages are taken first, since one may say which file is meant.
- **`texish packages`** lists them after the packages, and **`texish vendor`** copies them.
- `--offline` and the rule that a command that fails changes nothing hold as they are.

## 7. Messages

All are errors with the line of the manifest or of the document, but for the last.

| Written or met | Said |
|---|---|
| `grammars { klingon = "1.2.0" }` | `grammars.klingon needs a git with a file, a path or a url: texish has no grammars with releases of their own` |
| `git` without `file` | `grammars.klingon has a git and no file: name the grammar in it, such as file = "syntaxes/klingon.tmLanguage.json"` |
| a `file` that is not there | `grammars.klingon: github.com/ann/klingon-syntax 1.2.0 has no 'klingon.json'; there is syntaxes/klingon.tmLanguage.json` |
| `file = "png"` for a folder | `files.maps.file: 'png' is a folder: write folder = "png"` |
| `url = "http://…"` | `files.stations.url begins with https://, and nothing else is fetched` |
| a `url` in a package, without `sha256` | `files.stations of the package signs has a url and no sha256, so that nobody would see a change of it` |
| another file behind the `url` | `stations is not what texish.sum says: the file at data.example.org was changed; for the one that is there now: texish update file:stations` |
| another `sha256` in a package than in `texish.sum` | `files.data.sha256 is …, and texish.sum has … for the same address, where files.stations in texish.hocon:5 has it from; for the file that is there now: texish update file:stations` |
| two of `sha256` for one address | `files.data.sha256 is …, and files.stations in texish.hocon:5 has … for the same address, which gives one file only; to have one for both: texish update file:stations` |
| the same for a version or a commit | the message of packages today |
| HTML from the `url` | `files.stations: data.example.org sends a page and no file: look at the address in a browser` |
| not in the cache, `--offline` | `stations is not on this machine, and --offline fetches nothing` |
| `files:statoins` | `\readdata: files of texish.hocon has no 'statoins'; did you mean stations?` |
| `\input{files:notes}` | `\input: files: is for data and pictures; commands from elsewhere are a package, which packages of texish.hocon names` |
| `klingon` in an entry and in `grammars/` | `the grammar 'klingon' is in texish.hocon, and grammars/klingon.tmLanguage.json too: take one of them out` |
| `klingon` in two packages | `the grammar 'klingon' is in the package kl and in the package kk, and they differ: name the one you want in grammars of texish.hocon` |
| `\set codetheme {harbour}` | the message of today, with the project's themes in the list |
| `codethemes { harbor … }` that is no theme | `the code theme harbor: ../house/harbor.json has no tokenColors, so it is no color theme` |
| `themes { … }` | the warning of today for an unknown section, `did you mean codethemes?` |

## 8. The choices

In each the one that is recommended was taken. These three show in every document, or are a matter of taste.

1. **How a document names a file of the manifest.**
   - **`files:stations`**, recommended. One word is reserved, it is that of the section, and a reader who does not know the manifest sees where to look.
   - `stations:` alone, and `maps:harbor.png` for a folder. It is shorter, but a single file ends in a bare colon, and each new entry is one more prefix.
   - `stations`, as if it were in the project. Then nobody sees that it is not, and a file of that name in the project is in its way.
2. **Where the checksum of a `url` stands.**
   - **In `texish.sum`, and in the manifest only by choice**, recommended. Nobody has to reckon one, and Google Fonts work like that. The first download is believed.
   - Always in the manifest. Then the first download is checked too, but only against what the author reckoned from the same address a minute before.
3. **How finely a theme file colors.**
   - **By single scopes, as in VS Code**, recommended. A theme looks as one knows it. The thirteen built-in ones stay coarser than their namesakes, and their files can be named in `codethemes` by whoever wants the finer ones.
   - By texish's ten kinds. That is less work, and every theme is then as plain as the built-in ones; much of what its author chose is lost.

## 9. The work

All of it is done. It came after the item on languages, which brought `highlighter` 0.4 and includes among grammars. Each piece can be landed by itself:

1. **Grammars and themes without the manifest**: endings from `fileTypes`, the error for two packages, the folder `codethemes/`, themes by scopes, `codebackground {theme}`. The reader of the XML forms goes into
   `highlighter`, on the package `xml` of sysl.
2. **The manifest and fetching**: the three sections, one kind of entry for all; part of a repository, for which git must not be asked for the sizes of all files, since it then fetches each; `url`; `texish.sum`, the cache, `vendor/`.
3. **`files:`** in the search for files, for the project and for packages.
4. **The commands.**

With each piece go the pages `projects.md`, `code.md`, `for-ai-models.md` and `decisions.md`. To be tested, beside each field and each message: the same document from the network, from the cache, with `--offline` and from `vendor/`; a file that changes at
its address, before and after `texish update`; a redirection to `http`; a package with each of the three; the built-in themes, pixel for pixel as before; and a theme of VS Code against what VS Code shows for the same code.

**Left out on purpose**: templates and programs from elsewhere, since a document runs none; sections for hyphenation patterns and lists of words, which a package can bring; styles for citations, which are a project of their own.

# Code

Programs, and what they print, set exactly as they are written. A piece in a line is `\verb|x_1|`, with
[the text](text.md#text-as-it-is-typed).

```texish
\begin{code}[python, numbers=inside, mark=2]
def ring(beats):
    for beat in range(beats):  # four, always
        strike()
\end{code}

\begin{verbatim}
$ ring 4
clear
\end{verbatim}
```

| Command | What it does |
|---|---|
| `\begin{code}[python]…\end{code}` | a listing in the colors of a language |
| `\code[python]{…}` | the same as a command, for a line or two |
| `\codefile{bell.py}` | a listing of a file; its ending says the language. `files:bell` is one that [the manifest names](projects.md#files-in-the-document), as in `\verbatiminput` too |
| `\codefile[lines=3-9]{bell.py}` | some of its lines |
| `\codefile[region=loop]{bell.py}` | the part between the comments `tag::loop[]` and `end::loop[]` in it, `# tag::loop[]` in Python |
| `\begin{verbatim}…\end{verbatim}` | text as it is, without colors, as what a program prints |
| `\verbatiminput{log.txt}` | the same from a file; it takes `lines` and `region` too |

The options stand in brackets after the name, on the line of the `\begin`. All of these commands take them, `\begin{verbatim}` and
`\verbatiminput` too, but for `lang`, which is for code:

| Option | What it is | Default |
|---|---|---|
| `lang=python` | the language; as the first of the options it needs no name, `[python]` | that of the file, or `codelang` |
| `numbers` | the numbers of the lines: `none`, `inside` or `outside` the listing | `none` |
| `first` | the number of the first line, or `file` for those the lines have in their file, with `\codefile` and `\verbatiminput` | 1 |
| `step` | only every so many numbers are printed | 1 |
| `mark={3, 5-7}` | lines that are set apart by a color, by the numbers they have; `5-` is all from there on, and a line that is not there is warned of | |
| `notes` | what is done with `mark::[]` and `label::name[]` in a comment at the end of a line: `read`, so that the line is marked or can be referred to with `\ref`, or `shown` as text | `read` for code, `shown` for `verbatim` |

The numbers of the lines are drawn, and are no text of the PDF: who copies the listing has the code alone.

`# mark::[]` and `# label::name[]` at the end of a line are not printed. To show how they are written, put a backslash before the
first of them in the comment, and it is printed without the backslash; or have a whole listing show its marks with `notes=shown`. A
backslash works before the `tag::loop[]` of a file too.

In a `verbatim` or `\verbatiminput` they are text, since output is shown as it came, until `notes=read` or `\set verbatimnotes {read}`
says that they are to be read.

```texish
\begin{verbatim}[numbers=inside, first=7, mark=8]
$ ring 4
four bells
\end{verbatim}
\begin{verbatim}[notes=read]
$ ring 5
no such bell  # mark::[]
\end{verbatim}
```

```texish
\begin{code}[python]
strike()  # mark::[]
clear()   # \mark::[]
\end{code}
\begin{code}[python, notes=shown]
strike()  # mark::[]
\end{code}
```

Words of a script that the font of the code has not, as Arabic, Hindi or Amharic, have the size of the code and their own width, and
what follows comes right after them. What has two spaces or more before it in the source, as a column of comments, stays in its column if
the words leave it room. Chinese and Japanese characters take two columns each.

## Languages

The languages are `algol`, `assembly`, `avin`, `b`, `bash`, `batch`, `bib`, `bnf`, `c`, `clojure`, `cpp`, `csharp`, `css`,
`dart`, `diff`, `dockerfile`, `elixir`, `emit`, `erlang`, `fish`, `fortran`, `fsharp`, `go`, `graphql`, `groovy`, `haskell`,
`hocon`, `html`, `ini`, `java`, `javascript`, `json`, `jsonc`, `julia`, `kotlin`, `latex`, `less`, `lisp`, `lua`, `make`,
`markdown`, `matlab`, `objective-c`, `ocaml`, `pascal`, `perl`, `php`, `powershell`, `prolog`, `python`, `r`, `ruby`, `rust`,
`scala`, `scheme`, `scss`, `simula`, `smalltalk`, `sml`, `sql`, `swift`, `sysl`, `terraform`, `tex`, `texish`, `toml`, `tsx`,
`typescript`, `usfm`, `vb`, `xml`, `yaml` and `zig`.

Most have a short name too, which may be written instead, and letters of either case do for all of them:

| Language | Also |
|---|---|
| `assembly` | `asm`, `nasm`, `gas` |
| `bash` | `sh`, `shell`, `zsh`, `console` |
| `batch` | `bat`, `cmd` |
| `bib` | `bibtex` |
| `c` | `h` |
| `clojure` | `clj` |
| `cpp` | `c++`, `cc`, `cxx`, `hpp` |
| `csharp` | `c#`, `cs` |
| `diff` | `patch` |
| `dockerfile` | `docker`, `containerfile` |
| `elixir` | `ex`, `exs` |
| `erlang` | `erl` |
| `fortran` | `f77`, `f90` |
| `fsharp` | `f#`, `fs` |
| `go` | `golang` |
| `graphql` | `gql` |
| `groovy` | `gradle` |
| `haskell` | `hs` |
| `html` | `htm`, `xhtml` |
| `ini` | `cfg` |
| `javascript` | `js`, `jsx`, `mjs`, `cjs` |
| `jsonc` | `json5` |
| `julia` | `jl` |
| `kotlin` | `kt`, `kts` |
| `lisp` | `common-lisp` |
| `make` | `makefile`, `mk` |
| `markdown` | `md` |
| `matlab` | `octave` |
| `objective-c` | `objc`, `obj-c`, `objectivec` |
| `ocaml` | `ml` |
| `pascal` | `delphi` |
| `powershell` | `ps1`, `pwsh` |
| `python` | `py` |
| `ruby` | `rb` |
| `rust` | `rs` |
| `sql` | `postgresql`, `mysql`, `sqlite` |
| `terraform` | `tf`, `hcl` |
| `typescript` | `ts` |
| `vb` | `visualbasic`, `vbnet`, `vb.net` |
| `xml` | `svg`, `xsl`, `xslt` |
| `yaml` | `yml` |

`\codefile` knows the language by the ending of the file, `shop.rb`, which may be that of [a grammar of your own](#a-grammar-of-your-own), or by the name of a `Makefile`, `Dockerfile`, `Gemfile`, `Rakefile` or `Jenkinsfile`; `lang`
says it for others. Two endings are shared, and there what the file holds decides: `.pl` is Perl or Prolog, and `.m` is Matlab or Objective-C.

What stands in one language within another has its own colors: the CSS and JavaScript in a page of HTML, HTML around PHP, the code between
the fences of Markdown, the assembly in C.

```texish
\begin{code}[html]
<style>p { color: #336699; }</style>
<p onclick="ring(4)">Four bells</p>
\end{code}
\begin{code}[C++]
auto beats = std::vector<int>{1, 2, 3};
\end{code}
```

### A grammar of your own

A grammar for another language, `klingon.tmLanguage.json`, may stand beside the document or in the folder `grammars/` there, and so may a
better one for a language of the list. It is a TextMate grammar, as most editors have them, in JSON or in the older XML, `klingon.tmLanguage`;
which it is, is seen in the file. YAML and CSON, from which some authors make the JSON, are not read. The name of the file is the name of
the language: `\begin{code}[klingon]`.

- **`\codefile` goes by the `fileTypes` that a grammar says**: with `"fileTypes": ["kli"]` in it, `\codefile{greeting.kli}` has its colors. The
  grammars of the document are asked before the endings that texish knows. Where two have the same ending, `\codefile` is an error until `lang` says
  which is meant.
- **A grammar may ask for the rules of others** by their scope names, `source.python`, whatever their files are called. What nobody has a grammar
  for is plain.
- **Which grammar is meant**, in a [project](projects.md): for code in a file of a package that package's own; then the project's, beside the document, in
  `grammars/` or in its manifest; then that of a package, in its `grammars/`; and last the one that texish brings. Two of one name in the project, or in two
  packages, are an error where they differ. Without a project it is the nearest.
- **A pattern that does not compile** is left out, and the rest of the grammar works. A warning names both at the listing that meets it.

A listing with a number and a caption is `\begin{listing}` of [the package `document`](packages/document.md).

## Color themes

`\set codetheme {dracula}` chooses the colors. Texish has thirteen themes for a screen or a color printer, `onelight`, `onedark`, `monokai`, `dracula`,
`solarized-light`, `solarized-dark`, `github-light`, `github-dark`, `gruvbox-light`, `gruvbox-dark`, `nord`, `tokyo-night` and
`catppuccin-mocha`, and `print` for black ink. The background of a theme is not painted by itself; `codebackground` takes it, and a dark
theme needs that:

```texish
\set codetheme {dracula}
\set codebackground {theme}
\begin{code}[python, numbers=inside, mark=2]
def ring(beats):
    return beats * 2  # twice
\end{code}
```

Code without a language, the numbers inside the listing and the tint of a marked line then go by the theme too, unless a setting says otherwise.

**A theme of your own** is a file in the form of Visual Studio Code, of which there are thousands: `harbor-color-theme.json`, beside the document or in the
folder `codethemes/`, or in `codethemes/` of a package. They are looked for in the order that holds for grammars, those of texish last.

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

- **The scopes are those that the grammar gives**, and the rules hold as in the editor. The innermost scope of a token that a rule speaks of gives its color; of the
  rules for it the one with the longest name goes first, `keyword.operator` before `keyword`, and of two for the same name the later. `string constant.character` is
  such a scope within a string. Color and `fontStyle` count each by itself.
- `fontStyle` has any of `bold`, `italic`, `underline` and `strikethrough`; an empty one turns them off. Where the font of the code has no bold or italic, the color is left.
- Colors are `#rgb`, `#rgba`, `#rrggbb` or `#rrggbbaa`. Another one is passed over with a warning.
- `"include": "./base.json"` builds on another theme, whose rules come first. Comments and a comma after the last item are allowed.
- Without `editor.foreground` plain code has the color that VS Code gives for the `type` of the theme, `dark` or `light`, and black without that.
- The older `.tmTheme` of TextMate, `harbor.tmTheme`, is read too.
- `semanticTokenColors`, which need a compiler of the language, and the colors of the editor's windows are passed over.

## Settings

Those of `\code` and `\codefile` begin with `code`, and those of `\verbatim` and `\verbatiminput` with `verbatim`; the two are set by
themselves.

| Setting | | What it is | Default |
|---|---|---|---|
| `codetheme` | | the [colors](#color-themes): a theme of texish, or one in a file | `onelight` |
| `codelang` | | the language where a `code` names none | |
| `codesize` | `verbatimsize` | the size | that of the text |
| `codeleading` | `verbatimleading` | from line to line | 1.2 times the size |
| `codeabove` | `verbatimabove` | the space above, which may stretch | 0pt; 8pt plus 2pt minus 4pt in `base` and `document` |
| `codebelow` | `verbatimbelow` | the space below | the same |
| `codebackground` | `verbatimbackground` | the color behind it; `codebackground` may be `theme`, for that of the theme | none |
| `codeframe` | `verbatimframe` | the color of a frame | none |
| `codeframewidth` | `verbatimframewidth` | how thick that is | 0.4pt |
| `codebar` | `verbatimbar` | the color of a bar at the left | none |
| `codebarwidth` | `verbatimbarwidth` | how thick that is | 2pt |
| `codepadding` | `verbatimpadding` | the room inside, where there is a color, a frame or a bar | 4pt |
| `codemarkfill` | `verbatimmarkfill` | the color behind a marked line | `#fff3c4`; on the background of a theme a tint of that |
| `codenumbers` | `verbatimnumbers` | as the option `numbers` | `none` |
| `codenumberfirst` | `verbatimnumberfirst` | as `first`; with `file`, a listing that is of no file begins with 1 | 1 |
| `codenumberstep` | `verbatimnumberstep` | as `step` | 1 |
| `codenumbersep` | `verbatimnumbersep` | from the numbers to the code | 8pt |
| `codenumberstyle` | `verbatimnumberstyle` | a macro with the look of the numbers | in `base`: small and gray |
| `codenotes` | `verbatimnotes` | as `notes` | `read` for code, `shown` for `verbatim` |
| `codeminlines` | `verbatimminlines` | the fewest lines that the end of a page leaves on either side | 1 |
| `codekeeplines` | `verbatimkeeplines` | a listing of so many lines or fewer is on one page | 0 |
| `codelinepenalty` | `verbatimlinepenalty` | against ending a page between two lines | 0 |
| `codeblankpenalty` | `verbatimblankpenalty` | the same after an empty line | 0 |

```texish
\set codebackground {whitesmoke}
\set codebar {steelblue}
\set codesize {8pt}
\begin{code}[c]
int beats = 4;
\end{code}
```

**The typeface** is the monospaced one of the document, that of `\setmonofont`, and Latin Modern Mono where nothing is said. A document may choose it for each of the two alone, with
[the options of a font](fonts.md#files-and-features):

```texish
\setfontfamily\codefont{JetBrains Mono}[Scale=0.9, Ligatures=CommonOff]
\setfontfamily\verbatimfont{Latin Modern Mono}
\begin{code}[python]
strike(4) != None
\end{code}
\begin{verbatim}
$ ring 4
\end{verbatim}
```

## A listing and what it gives

`codekeeplines` keeps a short listing on one page. To keep a listing with something else, put both into a group that is [kept together](pages.md#ending-a-page): it goes to the
next page if it does not fit, and breaks only where it is longer than a page. So an environment can list its text and set it:

```texish
\usepackage{document}
\usepackage{box}
\newrawenvironment{example}{
  \par
  \keeptogether{
    \scantokens{\chr{92}begin\chr{123}code\chr{125}\rawbody\chr{92}end\chr{123}code\chr{125}}
    \begin{framed}\scantokens{\rawbody}\end{framed}
  }
}
\begin{example}
An \textit{idea}.
\end{example}
```

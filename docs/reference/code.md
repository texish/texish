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
| `\codefile{bell.py}` | a listing of a file; its ending says the language |
| `\codefile[lines=3-9]{bell.py}` | some of its lines |
| `\codefile[region=loop]{bell.py}` | the part between the comments `tag::loop[]` and `end::loop[]` in it, `# tag::loop[]` in Python |
| `\begin{verbatim}…\end{verbatim}` | text as it is, without colors, as what a program prints |
| `\verbatiminput{log.txt}` | the same from a file; it takes `lines` and `region` too |

The options stand in brackets after the name, on the line of the `\begin`:

| Option | What it is | Default |
|---|---|---|
| `lang=python` | the language; as the first of the options it needs no name, `[python]` | that of the file, or `codelang` |
| `numbers` | the numbers of the lines: `none`, `inside` or `outside` the listing | `none` |
| `first` | the number of the first line, or `file` for those the lines have in their file | 1 |
| `step` | only every so many numbers are printed | 1 |
| `mark={3, 5-7}` | lines that are set apart by a color, by their numbers | |
| `notes` | what is done with `mark::[]` and `label::name[]` in a comment at the end of a line: `read`, so that the line is marked or can be referred to with `\ref`, or `shown` as text | `read` for code; for `\verbatiminput` where it is given |

The numbers of the lines are drawn, and are no text of the PDF: who copies the listing has the code alone.

`# mark::[]` and `# label::name[]` at the end of a line are not printed. To show how they are written, put a backslash before the
first of them in the comment, and it is printed without the backslash; or have a whole listing show its marks with `notes=shown`. A
backslash works before the `tag::loop[]` of a file too.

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

The languages are `algol`, `avin`, `b`, `bash`, `bib`, `bnf`, `c`, `clojure`, `emit`, `erlang`, `fortran`, `go`, `haskell`, `java`, `json`,
`lisp`, `prolog`, `python`, `rust`, `scala`, `scheme`, `simula`, `smalltalk`, `sml`, `sql`, `sysl`, `texish` and `usfm`. A grammar for another,
`klingon.tmLanguage.json`, may stand beside the document.

A listing with a number and a caption is `\begin{listing}` of [the package `document`](packages/document.md).

## Settings

Those of `\code` and `\codefile` begin with `code`, and those of `\verbatim` and `\verbatiminput` with `verbatim`; the two are set by
themselves.

| Setting | | What it is | Default |
|---|---|---|---|
| `codetheme` | | the colors: `onelight`, `onedark`, `monokai`, `dracula`, `solarized-light`, `solarized-dark`, `github-light`, `github-dark`, `gruvbox-light`, `gruvbox-dark`, `nord`, `tokyo-night`, `catppuccin-mocha`, or `print` for black ink | `onelight` |
| `codelang` | | the language where a `code` names none | |
| `codesize` | `verbatimsize` | the size | that of the text |
| `codeleading` | `verbatimleading` | from line to line | 1.2 times the size |
| `codeabove` | `verbatimabove` | the space above, which may stretch | 0pt; 8pt plus 2pt minus 4pt in `base` and `document` |
| `codebelow` | `verbatimbelow` | the space below | the same |
| `codebackground` | `verbatimbackground` | the color behind it | none |
| `codeframe` | `verbatimframe` | the color of a frame | none |
| `codeframewidth` | `verbatimframewidth` | how thick that is | 0.4pt |
| `codebar` | `verbatimbar` | the color of a bar at the left | none |
| `codebarwidth` | `verbatimbarwidth` | how thick that is | 2pt |
| `codepadding` | `verbatimpadding` | the room inside, where there is a color, a frame or a bar | 4pt |
| `codemarkfill` | `verbatimmarkfill` | the color behind a marked line | `#fff3c4` |
| `codenumbers` | `verbatimnumbers` | as the option `numbers` | `none` |
| `codenumberfirst` | `verbatimnumberfirst` | as `first` | 1 |
| `codenumberstep` | `verbatimnumberstep` | as `step` | 1 |
| `codenumbersep` | `verbatimnumbersep` | from the numbers to the code | 8pt |
| `codenumberstyle` | `verbatimnumberstyle` | a macro with the look of the numbers | in `base`: small and gray |
| `codenotes` | `verbatimnotes` | as `notes` | `read`; `shown` for a whole file or text in `verbatim` |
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

# Bundled TextMate grammars

Every `<language>.tmLanguage.json` here is installed with texish, and is what `\code[<language>]` finds when the
document brings no grammar file of that name. Adding a language is adding its file, and there is no list
of them to update; its short names and the endings of its files are in `texish/code/language.avin`.

## Third-party grammars

Each is the work of another project, under a licence that lets it be used, changed and passed on. Most were taken from
[`sysl-lang/highlighter`](https://github.com/sysl-lang/highlighter) 0.4.2 (*H*), which carries them for its own users, or from Visual
Studio Code 1.151.1 (*V*), which converts them from the projects named here; its files say so in their
`information_for_contributors` and `version`. The commit is the upstream project's.

| File | Upstream | Commit | By | Licence, copyright |
|---|---|---|---|---|
| `bash` | jeff-hykin/better-shell-syntax | `35020b0` | H | MIT, (c) 2019 Jeff Hykin |
| `c` | jeff-hykin/better-c-syntax | `34712a6` | H | MIT, (c) 2019 Jeff Hykin |
| `cpp` | jeff-hykin/better-cpp-syntax | `f1d127a` | H | MIT, (c) 2019 Jeff Hykin |
| `csharp` | dotnet/csharp-tmLanguage | `61acf50` | V | MIT, (c) 2016 .NET Foundation |
| `css` | microsoft/vscode-css, from textmate/css.tmbundle | `9a07d76` | H | MIT, (c) Microsoft Corporation; TextMate |
| `html`, `html-derivative` | textmate/html.tmbundle | `0c3d5ee`, `390c887` | H | TextMate |
| `java` | redhat-developer/vscode-java, from atom/language-java and textmate/java.tmbundle | `28e5962` | V | MIT, (c) 2014 GitHub Inc.; TextMate |
| `javascript`, `typescript`, `tsx` | microsoft/TypeScript-TmLanguage | `48f6086` | H | MIT, (c) Microsoft Corporation |
| `json` | microsoft/vscode-JSON.tmLanguage | `9bd83f1` | H | MIT, (c) 2015 simonzack, zertosh, benvie |
| `kotlin` | fwcd/vscode-kotlin | its default branch | H | MIT, (c) 2016 George Fraser, 2018 fwcd |
| `markdown` | microsoft/vscode-markdown-tm-grammar | `0812fc4` | H | MIT, (c) Microsoft 2018 |
| `php` | KapitanOczywisty/language-php, `grammars/html.cson` | `ff64523` | V | MIT, (c) 2014 GitHub Inc.; TextMate |
| `php-source` | KapitanOczywisty/language-php, from textmate/php.tmbundle | `cd607a5` | H | MIT, (c) 2014 GitHub Inc.; TextMate |
| `python` | MagicStack/MagicPython | `7d0f2b2` | V | MIT, (c) 2015-present MagicStack Inc. |
| `ruby` | Shopify/ruby-lsp | `ba41f8b` | H | MIT, (c) 2022-present Shopify Inc. |
| `swift` | jtbandes/swift-tmlanguage | `3fca2fa` | H | MIT, (c) 2023 Jacob Bandes-Storch |
| `toml` | tamasfe/taplo | its default branch | H | MIT, (c) 2020 Ferenc Tamás |
| `xml` | atom/language-xml, from textmate/xml.tmbundle | `7bc75df` | H | MIT, (c) 2014 GitHub Inc.; TextMate |
| `yaml` | textmate/yaml.tmbundle | `e54ceae` | H | TextMate |

Some are changed. `bash`, `c`, `cpp`, `kotlin` and `swift` asked for rules that they do not have, which `highlighter` mended or took out, so that in
`bash` a `$((1 + 2))` is arithmetic; there a number in the list of a `for` loop is a number too. `markdown` has fences for more languages, those
that `highlighter` and texish have grammars for. `php` takes a text that does not begin with a tag for PHP alone, as an excerpt from a program is.

A grammar asks for the rules of another by its scope name: `html` for those of `css` and `javascript`, `php` for `html`, `markdown` for that of
each fence, `c` for that of the assembly in it. It is found by the `scopeName` in its file, whatever that is called; `html-derivative` and
`php-source` are there for such use alone. What nobody has a grammar for is plain.

The MIT licence, under which the copyright holders above grant these files:

> Permission is hereby granted, free of charge, to any person obtaining a copy of this software
> and associated documentation files (the "Software"), to deal in the Software without
> restriction, including without limitation the rights to use, copy, modify, merge, publish,
> distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the
> Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or
> substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING
> BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
> NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
> DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

The licence called TextMate, of the bundles of the editor of that name; they name no holder of the copyright:

> Permission to copy, use, modify, sell and distribute this software is granted. This software is provided "as is" without
> express or implied warranty, and with no claim as to its suitability for any purpose.

## Written for texish

`algol`, `avin`, `b`, `bib`, `bnf`, `clojure`, `emit`, `erlang`, `fortran`, `go`, `haskell`, `lisp`, `prolog`, `rust`, `scala`, `scheme`, `simula`, `smalltalk`, `sml`, `sql`, `sysl`, `texish` and `usfm` were written here. `scheme` follows R7RS with SICP's
forms and `lisp` is Common Lisp after the HyperSpec; in both a special form is a keyword only where it
opens a list. `fortran` takes both the fixed form (FORTRAN II to 77: comment letters, labels, Hollerith
constants) and the free form, and `haskell` follows the Haskell 2010 Report. `sml` follows the Definition of
Standard ML (Revised); `smalltalk` is Smalltalk-80 as the Blue Book writes it; `simula` is Simula 67 in any
letter case, with all three comment forms (the words after `END` among them); `algol` is the ALGOL 60
Revised Report, its reserved words plain or stropped in quotes and its symbols in Unicode or ASCII; and `bnf`
is the report's own `<name> ::= …` notation. `bib` is a BibTeX database as BibTeX itself reads it. `go` follows the Go specification and `rust` the Rust Reference
(lifetimes, raw strings, nested block comments and macro calls included); `erlang` follows the Erlang
Reference Manual and `prolog` ISO Prolog with the common Edinburgh built-ins, both colouring the name a
clause defines; `clojure` colours a special form or core function only where it opens a list, as `lisp`
does; and `sql` is ISO SQL with the common PostgreSQL, MySQL and SQLite additions, its keywords in any
letter case. `avin` began as a copy of the avin
repository's own `editors/vscode/syntaxes/avin.tmLanguage.json`; it adds the contract words (`require`,
`ensure`, `old(…)`, `invariant`, `within`, `where`, `distinct type`, `opaque type`), the words
of actors and machines, `derive` and `select`, and colours a plain name
in a `${…}` hole as plain. `emit` is EMIT's intermediate representation; the original is
`editors/emit.tmLanguage.json` of [emitcode/emit](https://github.com/emitcode/emit), where corrections go. `usfm` colours the markers of Scripture by their kinds and leaves the text plain.
`b` is Thompson and Ritchie's B,
after Ken Thompson's *Users' Reference to B* (1972) and Brian Kernighan's *A Tutorial
Introduction to the Language B*: its character constants hold up to four characters in single
quotes, and both they and strings take B's `*` escapes (`*n *t *0 *e *( *) ** *' *"`).

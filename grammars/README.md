# Bundled TextMate grammars

Every `<language>.tmLanguage.json` here is installed with texish, and is what `\code[<language>]` finds when the
document brings no grammar file of that name. Adding a language is adding its file, and there is no list
of them to update; its short names and the endings of its files are in `texish/code/language.avin`.

## Third-party grammars

Each is the work of another project, under a licence that lets it be used, changed and passed on. Most were taken from
[`sysl-lang/highlighter`](https://github.com/sysl-lang/highlighter) 0.4.2 (*H*), which carries them for its own users, or from Visual
Studio Code 1.151.1 (*V*), which converts them from the projects named here; its files say so in their
`information_for_contributors` and `version`. Where neither is named the file is the project's own; those of `matlab`, `pascal`, `terraform` and `vb` were made JSON. The commit is the upstream project's.

| File | Upstream | Commit | By | Licence, copyright |
|---|---|---|---|---|
| `bash` | jeff-hykin/better-shell-syntax | `35020b0` | H | MIT, (c) 2019 Jeff Hykin |
| `batch` | mmims/language-batchfile | `6154ae2` | V | MIT, (c) 2021 Michael Mims |
| `c` | jeff-hykin/better-c-syntax | `34712a6` | H | MIT, (c) 2019 Jeff Hykin |
| `cpp` | jeff-hykin/better-cpp-syntax | `f1d127a` | H | MIT, (c) 2019 Jeff Hykin |
| `csharp` | dotnet/csharp-tmLanguage | `61acf50` | V | MIT, (c) 2016 .NET Foundation |
| `css` | microsoft/vscode-css, from textmate/css.tmbundle | `9a07d76` | H | MIT, (c) Microsoft Corporation; TextMate |
| `dart` | dart-lang/dart-syntax-highlight | `122ddbf` | V | BSD (3 clauses), (c) 2020 the Dart project authors |
| `diff` | textmate/diff.tmbundle | `0593bb7` | H | TextMate |
| `dockerfile` | moby/moby | `c2029cb` | H | Apache 2.0, (c) 2012-2017 Docker, Inc. |
| `elixir` | elixir-lsp/vscode-elixir-ls, from elixir-editors/elixir-tmbundle | `e359049` | | MIT, (c) 2017-2022 The Elixir community; Apache 2.0, (c) 2012 Plataformatec |
| `fish` | bmalehorn/vscode-fish | its default branch | H | MIT, (c) 2019 Brian Malehorn, 2018 Aaron Sky, 2017 Sebastian Wiesner |
| `fsharp` | ionide/ionide-fsgrammar | `0cb968a` | V | MIT, (c) 2015 Krzysztof Cieslak |
| `graphql` | graphql/graphiql | its default branch | H | MIT, (c) GraphQL Contributors |
| `groovy` | textmate/groovy.tmbundle | `85d8f7c` | V | TextMate |
| `html`, `html-derivative` | textmate/html.tmbundle | `0c3d5ee`, `390c887` | H | TextMate |
| `ini` | textmate/ini.tmbundle | `2af0cbb` | V | TextMate |
| `java` | redhat-developer/vscode-java, from atom/language-java and textmate/java.tmbundle | `28e5962` | V | MIT, (c) 2014 GitHub Inc.; TextMate |
| `javascript`, `typescript`, `tsx` | microsoft/TypeScript-TmLanguage | `48f6086` | H | MIT, (c) Microsoft Corporation |
| `json` | microsoft/vscode-JSON.tmLanguage | `9bd83f1` | H | MIT, (c) 2015 simonzack, zertosh, benvie |
| `jsonc` | as `json` | | H | |
| `julia` | JuliaEditorSupport/atom-language-julia | `dbaa993` | V | MIT, (c) 2015 |
| `kotlin` | fwcd/vscode-kotlin | its default branch | H | MIT, (c) 2016 George Fraser, 2018 fwcd |
| `latex`, `tex` | jlelong/vscode-latex-basics | `0837e7a` | V | MIT, (c) vscode-latex-basics authors |
| `less` | radium-v/Better-Less | `63c0cba` | H | MIT, (c) 2017 John Kreitlow |
| `lua` | sumneko/lua.tmbundle | `b295d83` | V | MIT, (c) 2022 最萌小汐 |
| `make` | fadeevab/make.tmbundle | `1d4c0b5` | H | MIT, (c) Microsoft; TextMate |
| `markdown` | microsoft/vscode-markdown-tm-grammar | `0812fc4` | H | MIT, (c) Microsoft 2018 |
| `matlab` | mathworks/MATLAB-Language-grammar | `98fcc83` | | BSD (2 clauses), (c) 2018 The MathWorks, Inc. |
| `objective-c` | jeff-hykin/better-objc-syntax | `119b75f` | V | MIT, (c) 2019 Jeff Hykin |
| `ocaml`, `ocaml-interface` | ocamllabs/vscode-ocaml-platform | `e197638` | | ISC, (c) 2019 OCaml Labs |
| `pascal` | alefragnani/vscode-language-pascal | `a1f5f94` | | MIT, (c) 2015 Alessandro Fragnani |
| `perl` | textmate/perl.tmbundle | `a85927a` | V | TextMate |
| `php` | KapitanOczywisty/language-php, `grammars/html.cson` | `ff64523` | V | MIT, (c) 2014 GitHub Inc.; TextMate |
| `php-source` | KapitanOczywisty/language-php, from textmate/php.tmbundle | `cd607a5` | H | MIT, (c) 2014 GitHub Inc.; TextMate |
| `powershell` | PowerShell/EditorSyntax | `742f0b5` | H | MIT, (c) Microsoft Corporation |
| `python` | MagicStack/MagicPython | `7d0f2b2` | V | MIT, (c) 2015-present MagicStack Inc. |
| `r` | REditorSupport/vscode-R-syntax | `b199996` | V | MIT, (c) 2025 REditorSupport |
| `ruby` | Shopify/ruby-lsp | `ba41f8b` | H | MIT, (c) 2022-present Shopify Inc. |
| `scss` | atom/language-sass, from alexsancho/Sass.tmbundle | `f52ab12` | H | MIT, (c) 2014 GitHub Inc., 2012 Alex Sancho |
| `swift` | jtbandes/swift-tmlanguage | `3fca2fa` | H | MIT, (c) 2023 Jacob Bandes-Storch |
| `terraform` | SublimeText/Terraform, `Terraform.tmLanguage` | `e33855a` | | MIT, (c) 2016 Alex Louden |
| `toml` | tamasfe/taplo | its default branch | H | MIT, (c) 2020 Ferenc Tamás |
| `vb` | peters-ben-0007/VBDotNetSyntax | `efaa418` | | Apache 2.0, (c) 2012-2014 Ben Peters |
| `xml` | atom/language-xml, from textmate/xml.tmbundle | `7bc75df` | H | MIT, (c) 2014 GitHub Inc.; TextMate |
| `yaml` | textmate/yaml.tmbundle | `e54ceae` | H | TextMate |
| `zig` | ziglang/vscode-zig | `38309f0` | | MIT, (c) 2017 Marc Tiehuis |

Some are changed. `bash`, `c`, `cpp`, `graphql`, `kotlin`, `less` and `swift` asked for rules that they do not have, which `highlighter` mended or took out, so that in
`bash` a `$((1 + 2))` is arithmetic; there a number in the list of a `for` loop is a number too. `markdown` has fences for more languages, those
that `highlighter` and texish have grammars for. `php` takes a text that does not begin with a tag for PHP alone, as an excerpt from a program is. `julia`, `matlab` and `objective-c` asked for rules that are not there too, and are
mended here, and `perl` has numbers. In `vb` a number is a number and a name is plain, and the constants, the names that a declaration gives,
the types after `As` and `Of` and the strings with `{…}` in them are added.

A grammar asks for the rules of another by its scope name: `html` for those of `css` and `javascript`, `php` for `html`, `markdown` for that of
each fence, `c` for that of the assembly in it. It is found by the `scopeName` in its file, whatever that is called; `html-derivative`,
`php-source` and `ocaml-interface` are there for such use alone. What nobody has a grammar for is plain.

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

The two licences called BSD, of `dart` and `matlab`:

> Copyright 2020, the Dart project authors.
>
> Redistribution and use in source and binary forms, with or without
> modification, are permitted provided that the following conditions are
> met:
>
>     * Redistributions of source code must retain the above copyright
>     notice, this list of conditions and the following disclaimer.
>     * Redistributions in binary form must reproduce the above
>     copyright notice, this list of conditions and the following
>     disclaimer in the documentation and/or other materials provided
>     with the distribution.
>     * Neither the name of Google LLC nor the names of its
>     contributors may be used to endorse or promote products derived
>     from this software without specific prior written permission.
>
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
> "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
> LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
> A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
> OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
> SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
> LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
> DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
> THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
> (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
> OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

> Copyright 2018 The MathWorks, Inc.
>
> Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:
>
> 1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.
>
> 2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.
>
> THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

The licence called ISC, of `ocaml`:

> ISC License
>
> Copyright (c) 2019 OCaml Labs
>
> Permission to use, copy, modify, and/or distribute this software for any
> purpose with or without fee is hereby granted, provided that the above
> copyright notice and this permission notice appear in all copies.
>
> THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
> WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
> MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
> ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
> WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
> ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
> OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

The licence Apache 2.0, of `dockerfile`, of `vb` and of what `elixir` was made from, is in `LICENSE-APACHE.txt`, with the notice of Docker before it.

## Written for texish

`algol`, `assembly`, `avin`, `b`, `bib`, `bnf`, `clojure`, `emit`, `erlang`, `fortran`, `go`, `haskell`, `hocon`, `lisp`, `prolog`, `rust`, `scala`, `scheme`, `simula`, `smalltalk`, `sml`, `sql`, `sysl`, `texish` and `usfm` were written here. `scheme` follows R7RS with SICP's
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
`assembly` takes that of x86 as Intel and AT&T write it, of ARM and of RISC-V, for GNU as and for NASM: the first word of a statement is
its instruction, whatever the processor. `hocon` is that of `highlighter`, from the specification of HOCON.

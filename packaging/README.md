# Making a release

`archives.py` makes the two archives of a release and the two formulas, and `smoke-test.zsh` tries them.

| Archive | Holds |
|---|---|
| `texish-<version>-macos-arm64.tar.xz` | a prefix: `bin/texish`, and `share/texish` with `packages`, `hyphenation`, `grammars`, `words`, `fonts` and the licenses |
| `texish-fonts-<version>.tar.xz` | `texish-fonts/fonts`, with the other typefaces |

| File | |
|---|---|
| `fonts.tsv` | which typefaces go in which archive, with the license and the files of each |
| `fonts/` | font files that are taken in place of those in the folder of fonts |
| `licenses/` | license texts and notes that the folder of fonts has not |
| `homebrew/` | the formulas, with no version and no checksum |
| `smoke/` | the pages that `smoke-test.zsh` sets |

A font goes in only with the text of its license beside it, and never one under the GPL: `archives.py` stops and names it.

## The steps

1. Set the version in `avin.hocon` and in `texish/cli/arguments.avin`.
2. `avin build . -O2 -o <file>`
3. `packaging/archives.py --engine <file> --fonts <folder of the typefaces> --out <directory>`
4. `packaging/smoke-test.zsh <directory>/texish-*-macos-arm64.tar.xz <directory>/texish-fonts-*.tar.xz <folder of the typefaces>`
5. Tag the commit `v<version>`, and make the release at GitHub with both archives.
6. Copy `<directory>/texish.rb` and `texish-fonts.rb` to `Formula/` in the tap, `edadma/homebrew-tap`, and push it.
7. `brew update`, `brew upgrade texish`, `brew install edadma/tap/texish-fonts`, and `brew test` of both.

A release that changes no typeface needs no new `texish-fonts`: its formula stays as it is.

## Installing without Homebrew

Unpack the first archive anywhere, and run the `bin/texish` in it, or link to that. It needs the libraries Cairo, FreeType,
libpng and Oniguruma where Homebrew has them. Unpack `texish-fonts` beside it.

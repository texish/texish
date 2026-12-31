# Making a release

`archives.py` makes the two archives of a release and the two formulas, and `smoke-test.zsh` tries them.

| Archive | Holds |
|---|---|
| `texish-<version>-macos-arm64.tar.xz` | a prefix: `bin/texish`, and `share/texish` with `packages`, `hyphenation`, `grammars`, `words`, `fonts` and the licenses |
| `texish-fonts-<version>.tar.xz` | `texish-fonts/fonts`, with the other typefaces |

| File | |
|---|---|
| `fonts/` | signs that few typefaces have, ticks, stars and chessmen: the typeface `chess`, the one that has no repository, since no project adds it |
| `fonts.tsv` | which typefaces go in which archive, with the license, the files and the repository of each |
| `link-fonts.zsh` | makes a `fonts` folder for a development copy, of links into the repositories of the typefaces |
| `LICENSE-UNICODE` | the license of the data of Unicode in the program |
| `homebrew/` | the formulas, with no version and no checksum |
| `smoke/` | the pages that `smoke-test.zsh` sets |

## The typefaces

Each typeface has a repository of its own at [github.com/texish](https://github.com/texish), under the name that a document
calls it by, `alegreya` and so on: the package that `texish add alegreya` fetches, with the folders that texish knows in its
`fonts/` and the license. One that goes with another and is of the same makers is in the repository of that, as Alegreya Sans in `alegreya`, New Computer Modern
Math in `newcm`, and the sans-serif, the monospaced and the math font of Latin Modern in `lmroman`; the two archives may then share a repository. The scripts here take the directory that holds them all side by side. The four typefaces for Chinese,
Japanese and Korean are one folder in the archive, `NotoSerifCJK`, of which each repository has a part.

A new typeface is a repository, or a part of one, a row in `fonts.tsv` for each of its folders, and a description in `typefaces/`, which `list.hocon` there names. The description has
the name of the package that has it, `package.name`, its full name, `title`, and one design alone: a sans-serif that goes with it is a typeface too, which `sans` names. One that
is not to stand in for the letters of other typefaces is named there under `separate` too.

Latin Modern has 32 files for its sizes other than 10 points, which need the repository `lmroman`: 3.0 MB installed, and about 1.0 MB of the archive, which had 21.9 MB in version 0.0.4. The files of Latin Modern Roman are
of version 2.007, but for the small capitals: `https://www.gust.org.pl/projects/e-foundry/latin-modern/download/Latin_Modern-otf-2_007-31_03_2026.zip`, SHA-256
`2d8e05083e211ac838a9e306fb5e4856ed37ec15130e185a971e2683a7c5d1a1`. The small capitals, the sans-serif and the monospaced are of 2.004, as at CTAN.

Garamond-Math is version 2022-01-03, from its release at CTAN, `https://mirrors.ctan.org/fonts/garamond-math.zip`; its repository `YuanshengZhao/Garamond-Math` has no
releases, and an older font. SHA-256 of `Garamond-Math.otf`: `c6161377e97084152b948f62abe874cbe27405938956346b54a4c6488a5009f1`.

A font goes in only with the text of its license beside it, and never one under the GPL: `archives.py` stops and names it.

## The packages

`packages/` here has those that are part of texish. The others, `chess` and all that `packages/texish.hocon` names, have a
repository each at [github.com/texish](https://github.com/texish), and a link in `packages/` leads to the one beside this
repository. `archives.py` takes the directory that holds them, and packs each as it is at the tag of the version named, so that what is
installed is what `texish add` fetches. Its `.texish` files go into `packages`, and what it has in `fonts`, `grammars`, `hyphenation` and `words` into the
folders of these names. A new release of a package comes into the installation by its number in `packages/texish.hocon`.

## The steps

1. Set the version in `avin.hocon` and in `texish/version.avin`.
2. `MACOSX_DEPLOYMENT_TARGET=15.0 avin build . -O2 -o <file>`. Without the variable the program runs only on the macOS of the SDK
   that it was built with. 15.0 is the oldest that Homebrew supports; `archives.py` has it as `LEAST_MACOS`, stops where
   `vtool -show-build <file>` says another, and the formula must name the same.
3. `tools/packages.zsh --engine <file> <directory of the packages>`, which tries each package with this engine. Each has to be tagged with
   the version that `packages/texish.hocon` names.
4. `packaging/archives.py --engine <file> --fonts <directory of the typefaces> --packages <directory of the packages> --out <directory>`
5. `packaging/smoke-test.zsh <directory>/texish-*-macos-arm64.tar.xz <directory>/texish-fonts-*.tar.xz <directory of the typefaces> <directory of the packages>`
6. Tag the commit `v<version>`, and make the release at GitHub with both archives.
7. Copy `<directory>/texish.rb` and `texish-fonts.rb` to `Formula/` in the tap, `edadma/homebrew-tap`, and push it.
8. `brew update`, `brew upgrade texish`, `brew install edadma/tap/texish-fonts`, and `brew test` of both.

A release that changes no typeface needs no new `texish-fonts`: its formula stays as it is.

## A development copy

A program that is tried from its build needs the typefaces too, in the `fonts` of an installed tree.

    packaging/link-fonts.zsh <directory of the repositories> <directory>/fonts

makes such a folder, of links. Beside it go links to `packages`, `hyphenation`, `grammars` and `words` of the working copy.
The packages with repositories of their own are links there, so clone these beside texish's. `TEXISHHOME=<directory>` names the whole to texish.

The tests that read real fonts look for them in `../font-tree/fonts`, which `link-fonts.zsh` makes, and pass without them, saying so. Make it anew when `fonts.tsv` changes.

## Installing without Homebrew

Unpack the first archive anywhere, and run the `bin/texish` in it, or link to that. It needs the libraries Cairo, FreeType,
libpng and Oniguruma where Homebrew has them. Unpack `texish-fonts` beside it.

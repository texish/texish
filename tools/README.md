# Tools

## Try the examples of the documentation

```
tools/docs-examples.zsh <engine> [<file>...]
```

Sets each block of the pages in `docs/reference`, and of `docs/styling.md` and `docs/for-ai-models.md`, that is marked
`texish`, and says which give an error or a warning. A block marked `texish error` has to give one, the one that is printed
in the `text` block after it. `--out DIR` keeps the pages as images. The head of the script has the rules.

## Find what the documentation leaves out

```
tools/docs-commands.zsh [--write] <engine>
```

Asks the engine for its commands, and prints each that is on no page of `docs/reference`, and each setting. `--write` makes
`docs/reference/commands.md` anew, the list of all of them; run it after a command was added or a page was changed.

It also sets the links to the pages of the packages, those in repositories of their own at the versions in
`packages/texish.hocon`, and says where one is stale.

## Try the packages that have repositories of their own

```
tools/packages.zsh [--engine <program>] [--part <n>/<count>] <directory>...
```

Runs the tests of a package, or of all in a directory, with this working copy of texish, and with `--engine` the examples of its page.

```
tools/packages.zsh --engine <engine> ../chess
tools/packages.zsh --engine <engine> --part 1/4 ..
```

The first run compiles the engine, for some minutes; later ones take seconds, and a change of a `.texish` file compiles nothing.

## Move a package to a repository of its own

```
tools/move-package.zsh [--dry-run] <name> <directory> [<file>=<new name>...]
```

Makes the repository with the history of the package, its page and its tests, and links it into `packages/`. It needs
`git filter-repo`.

## Give sources LaTeX's names

```
tools/convert-names.py --dry <file>…
tools/convert-names.py <file>…
tools/convert-names-test.py
```

Writes texish sources, the sources in avin's tests and those in Markdown with the names, options and definitions of
[LaTeX's names](../docs/latex-names.md). A document and the files that it reads are given together. What it cannot decide
it lists on stderr; keep the list of the first run, since a second one lists less. The packages come first, as the
documents are read by what these define. Set the pages before and after, and compare them.

# Judging pages against the reference engine

The corpus is `scripts/*.script`, with `packages/` and `grammars/`. The two that render and
compare are zsh scripts.

## Render the reference

```
tools/render-reference.zsh
```

Renders every script with the `texish` on PATH at 144 dpi into
`~/Library/Caches/texish-reference/<version>`, one `<script>-<page>.png` per page. Each script's
output is in `logs/`, and the scripts that failed are listed in `failures.txt`. It refuses to write
inside the repository and stops if the set passes 3 GB.

`--engine PATH`, `--out DIR` and `--dpi N` render a candidate the same way; the engine must take
`-t png -r DPI -o BASE FILE` and write `BASE.png`, or `BASE_1.png`, `BASE_2.png`, and so on. Naming
scripts (`tools/render-reference.zsh theorem-demo`) renders only those. A run of all scripts first
removes the pages, logs and failure list already in the output directory.

A script needs the font families it names to be installed with the engine; no fonts are kept here.

## Compare

```
tools/compare-pages.zsh <reference-dir> <candidate-dir>
```

Lists missing, extra, differently sized and differing pages; for each differing page, the share of
pixels that differ and the box around them as `WxH+X+Y`. For the worst pages it writes an image of
the reference, the candidate, and the differences in red, side by side.

A pixel differs when a channel is off by more than `--fuzz` (5%), seen over white or over black. A
page agrees when at most `--max-share` (0.001%, about 19 pixels of a letter page) differs. One
changed digit is about 0.004%. `--worst N` (5) and `--out DIR` control the images.

Exit status: 0 everything agrees, 1 something differs, 2 nothing could be compared.

Needs ImageMagick 7. Identical files take no time; a differing page takes about a second.

## Compare without shaping

```
tools/strip-shaping.py <fonts> <out>
```

Copies the fonts without their kerning, shaping and MATH tables, so that pages of two engines can be
compared for everything else. The reference engine uses the fonts beside its own program before those of
`TEXISHHOME`, so its program has to be copied into the tree with the stripped fonts.

## Compare formulas with TeX

`tools/math-shakedown/compare.py` sets 1268 formulas with texish and with LuaLaTeX and reports where glyphs and rules
stand differently, to 0.01pt; see its [README](math-shakedown/README.md).

## Compare the shaping of scripts with HarfBuzz

`tools/shaping-shakedown/compare.py` sets a chapter or a page of each of ten scripts with texish and with `hb-shape` and
reports every glyph that is another or stands elsewhere; see its [README](shaping-shakedown/README.md).

## Line breaks

`tools/line-shakedown/compare.py` compares the words on each line with LuaLaTeX; its README says how.

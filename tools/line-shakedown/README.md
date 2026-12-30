# Comparing line breaks with LuaTeX

```
python3 tools/line-shakedown/compare.py --engine texish --home DIR --font lmroman10-regular.otf [--show]
```

Sets the paragraphs of `corpus.txt` with texish and with LuaLaTeX, in the same font with the same hyphenation patterns, at
nine measures from 1.2 to 5 inches, and says how many have the same words on every line. Each is set five ways: as usual,
with no word hyphenated, with a tolerance of 9999, without the first pass, and ragged right, which in LaTeX is the package
ragged2e. `--show` prints the lines of those that differ, side by side.

`--home` is the directory that has texish's `packages` and `hyphenation`. `--font` is the font file, the same for both.

`--protrusion` has the marks at the ends of lines hang in the margins in both ([the design](../../docs/protrusion.md)), LuaTeX
with `\protrudechars=2` and the amounts of texish for this font: those of letters are in `letter-amounts.tex`, and
`protrusion.lua` finds those of marks where they stand. `--corpus tools/line-shakedown/corpus-marks.txt` has paragraphs with
many quotation marks. They end without a full stop, since LuaTeX does not count what the last mark of a paragraph hangs by.

It needs LuaLaTeX on the path. `tests/layout/tex_breaks.avin` has paragraphs of plain blocks with the lines TeX gives them,
which need nothing.

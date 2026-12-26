# shaping-shakedown

Compares how texish sets texts of many scripts with how HarfBuzz does, glyph by glyph.

    python3 tools/shaping-shakedown/compare.py --engine PATH --home DIR
    python3 tools/shaping-shakedown/compare.py ... --only 'hebrew.*ezra' --show
    python3 tools/shaping-shakedown/compare.py ... --face ezra --rtl --word 'אָֽ'
    python3 tools/shaping-shakedown/compare.py ... --self-test --only gujarati

`PATH` is a built texish and `DIR` its `TEXISHHOME`, whose fonts both use. `--help` lists the rest. All of it takes
about ten seconds. It needs a Mac with Homebrew's cairo and harfbuzz and Apple's command line tools, and Python 3 with
nothing added.

## What is measured

Each different word of a text is set by itself at 100pt, between two bars, and drawn by a copy of the engine that writes
down what it hands to cairo (`../math-shakedown/tracer.py`). `hb-shape` sets the same words from the same font file. A
glyph differs when it is another, is missing or is one too many, or stands more than 0.6 units of the font from where
HarfBuzz has it; so does the width of the word. Numbers in the table count every occurrence of a word. Glyphs that draw
nothing, those of spaces, joiners and marks of direction, are left out, as one engine may drop what the other keeps.

Words are compared and not lines, because texish sets words one by one: a rule that looks across a space is not used.
HarfBuzz is told no language, and the direction of the text.

`--self-test` moves one glyph by one unit and changes another, which are both to be found.

## The texts

| File | What it is | From |
|---|---|---|
| `hebrew-genesis-1` | Genesis 1 with vowels and accents | the Westminster Leningrad Codex, in the public domain |
| `arabic-genesis-1` | Genesis 1 with all its vowels | Smith and Van Dyck, 1865, in the public domain |
| `greek-genesis-1` | Genesis 1, each accent and breathing a character of its own | Brenton's Septuagint, 1851, in the public domain |
| the scripts of India | the first 600 words or so | the Universal Declaration of Human Rights, free to copy |

## Where HarfBuzz is not the measure

- **The apostrophe U+02BC in Noto Serif**, five words of the Greek chapter. The font calls the glyph a mark, and HarfBuzz
  takes the advance of every mark away, so the next letter would be set over it. texish keeps the advance, since the
  character is a letter.

In Amiri two spaces of the Arabic chapter are narrower in HarfBuzz when it sets whole lines: the font kerns across a space.

# One style for all packages

A proposal, for decision. Nothing here is built. It rests on what four chapters of the book found, on the 31 packages as
they are, and on [styling.md](styling.md). Old forms go; none is kept beside the new. What the macro language or the engine
lacks is marked **new**. The shapes that carry the rest were tried in small documents, with a rough sketch of `\flowchart`:
words inside a drawing only, places left out, chains, labels, `scale:`, centering, a body run twice, named lists.

## The five rules

1. **`\command option:value … [words to print] {…}{…}`.** Brackets hold words for the page and nothing else. Every number,
   side, shape or color has a name. Yes and no are `on` and `off`.
2. **What holds text is an environment; what holds a drawing, notes or data is a command with braces.**
3. **A thing is `{name}{words}`, and what joins things is `[words]{names}`,** in every drawing.
4. **Sides are `above below left right`,** for placing, for labels, for loops and for points on a border.
5. **Names are whole words.** A setting begins with its package's word and ends with the word for what it is.

```texish
\use{diagram}
\begin{figure}[h]
  \centering
  \flowchart gap:18 {
    \start{pass}{The train passes}
    \decision{lamp}{Tail lamp?}
    \process{close}{Close the line}
    \process right:lamp gap:60 {warn}{Ring 4-5 to Ash}
    \arrow{pass lamp}
    \arrow[yes]{lamp close}
    \arrow[no]{lamp warn}
    \arrow route:vh {warn close}
  }
  \caption{What Birch does.}
\end{figure}
```

## 1. Opening a drawing

| Today | Proposed |
|---|---|
| `\picture{\node…}`, `\picture{\start…}`, `\picture{\resistor…}`, `\picture{\atom…}` | `\diagram{…}`, `\flowchart{…}`, `\automaton{…}`, `\entitydiagram{…}`, `\circuit{…}`, `\molecule{…}` |

- **Each kind has its own command, as `\plot`, `\timing`, `\railroad` and `\score` have, and its words exist only inside it.**
  So `\start` and `\state` take no names from the document. `\picture` stays for drawing by hand.
- **Braces and not `\begin{flowchart}`**, as `\picture`, `\plot` and `\score` have them. An environment cannot hand its body
  to a picture; by `\newrawenvironment` it can, but without options, and its errors name the wrong line. If you prefer
  environments, that is one **new** thing in the engine.
- **Every drawing takes `scale:0.8`**, type and all. Those with a size of their own (`plot`, `timing`, `score`) take `width:`,
  which is the width of the whole; `plot` takes `height:` too. The others are as large as what is in them.
- **A drawing is centered by what is around it**, `\centering` or `center`, in a figure or a box as on the page. The opening
  command puts the picture in an `\mbox`, which does this today. One that is wider than the line warns.

## 2. Things and their places

| Today | Proposed |
|---|---|
| `\node[diamond]{b}{right a 40}{Birch}` | `\node shape:diamond right:a gap:40 {b}{Birch}` |
| `\opamp[plus]{K}{(190,60)}{}`, `\andgate[3]{G}{(60,40)}` | `\comparator top:plus at:(190,60) {K}{}`, `\andgate inputs:3 at:(60,40) {G}{}` |
| `\place[east]{35.23}{31.78}{Jerusalem}`, `\annotate{20}{30}{alarm}` | `\place side:left {35.23 31.78}{Jerusalem}`, `\annotate above:(20,30) {alarm}` |
| `(a.south 24)`, `anchor:north-east` | `(a.below 24)`, `anchor:above-right` (**new**: names in the engine) |

- **`above: below: left: right:` take what the thing stands beside**, a name or a point; `gap:` is the distance between the
  borders, as in TikZ. `at:` puts its middle on a point. A name is one word.
- **A thing without a place follows the one before it**, at the usual gap: down in `\flowchart`, to the right in the others,
  or as the drawing's `direction:` says. So a chain of steps has no places at all, as in Mermaid.
- Everything placed takes `shape: width: height: fill: color: rule: line:` (`solid`, `dashed`, `dotted`) and `double:on`. A label
  takes `\\`, its lines are centered, and labels in a row stand on one baseline.
- **One vocabulary for sides.** The compass leaves the engine as well: `(a.right)` is guessed, `(a.east)` is learned. It
  remains in `map`, where it is the subject.

## 3. Joining things

| Today | Proposed |
|---|---|
| `\edge[x]{a}{b}`, `\flow`, `\trans` | `\arrow[x]{a b}` |
| `\link{a}{b}`, `\connect`, `\edge arrow:both` | `\link{a b}`, `\arrow heads:both {a b}` |
| `\branch`, `\rejoin`, `\wirehv`, `\wirevh` | `route:hv`, `route:vh` on `\arrow`, `\link`, `\wire` |
| `\flow{a}{b}\flow{b}{c}\flow{c}{d}` | `\arrow{a b c d}` |
| `\resistor[below]{(0,50)}{(0,0)}{$R_T$}` | `\resistor side:below [$R_T$]{(0,50) (0,0)}` |
| `\timearrow[2][5]{CLK 1}{AS 1.25}{$t$}` | `\arrow row:2 shift:5 [$t$]{clock@1 strobe@1.25}` |

- **Two words for all kinds: `\arrow` has a head, `\link` has none.** `\wire`, `\bond` and the parts of a circuit are links that
  look like something, and are written as links are. Inside a drawing `\arrow` replaces the engine's command of that name,
  and still takes points.
- **The last argument is a list of ends**, one for what has one pin: a name, a point on its border `a.right`, a pin `K.plus`, or a point
  `(0,50)`. Farther out from a border it needs braces, `{(a.right 24)}`. In `timing` an end is a row and a time, `clock@1.25`.
- Labels stand in brackets, with `at:` (part of the way) and `side:`. A label on a chain of three or more is an error. Bends
  are those of the engine: `bend:20 shift:4 loop:right`.

```texish
\use{circuit}
\circuit {
  \coordinate{top}{(0,100)}  \coordinate{tap}{(0,50)}  \coordinate{bottom}{(0,0)}
  \supply [4.5 V]{top}       \ground{bottom}
  \resistor [$R_1$ 30 kΩ]{top tap}
  \thermistor [$R_T$]{tap bottom}
  \comparator top:plus at:(110,45) {K}{}
  \wire route:hv {tap K.plus}  \junction{tap}
  \terminal side:right [cold]{K.out}
}
```

## 4. Data

Today every series of a plot repeats its numbers, and `calendar` takes one day, in a setting. **Proposed: a list is what
`\seq` reads, everywhere**: items parted by spaces, one of several words in braces. Points are their numbers in turn. A
list is named with `\set`, which works today.

```texish
\use{plot}
\set resistance {-20 96.36  -10 55.05  0 32.55  10 19.87  20 12.49  30 8.06}
\plot width:260 height:150 {
  \xaxis from:-20 to:40 step:20 {temperature (°C)}
  \yaxis from:0 to:100 step:50 {resistance (kΩ)}
  \function color:gray {10*exp(3827*(1/(x + 273.15) - 1/298.15))}
  \points color:black [measured]{\resistance}
  \trend name:fit line:dashed {\resistance}
  \reference y:30 [the alarm]
}
```

- **Axes are in the plot and not before it.** `\plot` runs its body twice, as `timing` does, and so finds the range of all its
  series where none is given. `scale:log`, `ticks:{…}`, `categories:{…}`, `before:` and `after:` belong to the axis. Ticks are
  counted from zero, and all of an axis have the same decimals. Points on the edge are drawn whole, curves are clipped.
- **A file** is read by `\set resistance = {readtable("thermistor.csv")}` (**new**), a sequence of maps, one a row. A series then
  names its columns, `\points x:temperature y:kiloohms {\resistance}`. `\datarows{temperature kiloohms}{-20 96.36 …}` makes the
  same in the document, without anything new.
- `\trend name:fit` leaves its results in a map: `\the{round(fit.slope, 2)}` in the text or the caption.
- `\bus{dial}{Dial}{=.=.}{closed {line clear}}`; `\calendar mark:{4 17 23} {2027}{6}`; `\chord barre:{1 1 6} {F}{1 3 3 2 1 1}`.

## 5. Settings

The words of styling.md hold. The packages of drawings, whose measures were left out of it, get the same last words:

| Last word | Is | Today, for example |
|---|---|---|
| `…color`, `…fill` | ink; an area | `rrlinecolor`, `timingcolor`; `dgfill`, `timingbusfill` |
| `…rule`, `…rulecolor` | the thickness of a line; its own ink | `dglinewidth`, `timinglinewidth`; `chessbordercolor` |
| `…width`, `…height`, `…size` | how large a part is, never its type | `dgminw`, `calch`, `ckdot` |
| `…gap`, `…sep` | from thing to thing; from a piece to what it belongs to | `dggap`, `timingrowgap`; `cklabelsep` |
| `…pad`, `…radius`; `\…style` | room inside a border, its corners; type and ink of words | `rrpadx`, `dgcorner`; `\ckpinstyle` |

- **One root for all drawings**, in a small package `drawing` that the others load: `drawingcolor`, `drawingfill`, `drawingrule`,
  `drawinggap`, `drawingpad`, `\drawingstyle`, `\drawinglabelstyle`. Each package follows it until it is set itself, in
  the manner of styling.md: `\def circuitcolor {\drawingcolor}`. So `\set drawingfill {#f3efe6}` does what takes three lines
  today.
- **A drawing looks like a part of its page.** `\drawingstyle` is empty: the typeface, size and color of the text around it, not
  `\docfont` in 11 points as now. Labels are `\fontsize{0.85em}`. Gaps, pads and sizes are in `em`. `auto` is the color of the text,
  or a tint of the page, in every package, so none is black on a dark page. Titles take `\headingfont`.
- Prefixes are whole: `dg` and `auto`, `er` → `diagram`, `state`, `entity`; `rr` → `railroad`; `ck`, `lg` → `circuit`, `gate`; `cal` →
  `calendar`; `qr`, `dm` → `qrcode`, `datamatrix`; `gls` → `glossary`; `bib` → `bibliography`; `toc`, `lof`, `lot`, `lol` → `contents`,
  `figurelist`, `tablelist`, `listinglist`. Markers of USFM are names already and stay.
- A name inside a package has a capital, `plotOriginX`; a setting has none. So the two can be told apart until names can be private.

## 6. Errors and warnings

**An error** where it cannot be drawn, **a warning** where it can and is probably wrong. Each begins with the command as it was
written, names the thing, and lists what is possible: `\node: 'ahs' names nothing; there are ash, birch, cedar`. The place is that
of the command in the document, which the engine gives already.

| Package | Must say itself |
|---|---|
| every drawing | wider than the line, with both widths; unknown shape, side, kind or `on`/`off`; a name twice, or of two words |
| `diagram`, `circuit` | an end that names nothing; a label wider than its arrow (there now); warn: things that overlap; a wire that ends on another without a `\junction`; two ends at one point; a pin that the part does not have |
| `plot` | numbers left over; no range; warn: points outside the range, how many |
| `timing` | an unknown letter (there now); values and `=` signs that differ in number; rows of different lengths |
| `railroad`, `chemistry` | no `::=`, a bracket or quotation mark not closed, with the rule's name; a charge that cannot be read; warn: an equation whose atoms or charges do not balance |
| `score` | beams over quarter notes; warn: a bar too long or too short, with its number |
| `chess`, `calendar`, `chord` | an impossible move, with the position (there now; also one's own man taken); no such day; not six strings |
| barcodes | wrong check digit, too much data (both there); warn: too little contrast, or a quiet zone cut |
| `usfm` | unknown markers, once each; marks not closed, with the verse |

## 7. Names of the packages

- **`flowchart`, `automaton` and `er` become parts of `diagram`.** The reason to keep them apart was the names they take, and with
  words that end with the drawing there is none. So `er` needs no new name, but for its command, `\entitydiagram`.
- **`logic` becomes a part of `circuit`; `qrcode`, `datamatrix` and `isbn` of `barcode`**, where a reader looks for them.
- **`theorem` becomes a part of `math`**: theorems, proofs, and `\truthtable`. `math` also has `theorem`, `lemma`, `corollary`,
  `definition` and `remark` ready, so that a first proof needs no `\newtheorem`.
- **`float` goes into `document`**, which has the other figures. `solutions` becomes `exercises`, with an `exercise` ready.

## 8. New packages

**`letter`.** Sender, address, date, subject, greeting and closing, placed for a window envelope (DIN or American, by the paper);
later pages with name and number. First version: one letter in a file.

```texish
\use{letter}
\sender{Ann Lee \\ 4 Harbor Street \\ Portland}
\begin{letter} to:{The Harbor Office \\ Quay 2} date:{May 4, 2027} subject:{Berth 12} greeting:{Dear Mr. Hale,} closing:{Yours,}
The gate at berth 12 does not close.
\end{letter}
```

**`slides`.** Pages of 16:9 in large type, with a theme file as in styling.md. First version: `slide`, `\titleslide`, `\section`,
columns, and `\notes`, printed apart. Showing a slide step by step sets it several times, which is **new**, and waits.

```texish
\use{slides}
\title{When Lines Are Clear} \author{Ann Lee} \titleslide
\begin{slide}[Four beats ask]
Ash rings, and Birch answers. \notes{Ring the bell here.}
\end{slide}
```

**`resume`.** One column that a program can read in order, dates at one side, one page unless it cannot be. First version: a head,
sections, and entries with place, dates and text.

```texish
\use{resume}
\name{Ann Lee} \contact{Portland, Maine} \contact{ann@example.org}
\section{Work}
\begin{entry} place:{Harbor Office} dates:{2021–2027} [Signal engineer]
Rebuilt the bells of nine stations.
\end{entry}
```

**`units`.** `\quantity{4.5}{V}`, `\quantity{10..20}{°C}`, `\unit{m/s^2}`, `\number{12345.6}`: siunitx's idea without its macros for
units. A real minus, a thin space that does not break, digits in groups, the same in text and in formulas.

**`chemistry`** gets one command in place of three: `\chemical{Zn + 2 OH^- -> ZnO + H2O + 2 e^-}`, in text and in formulas; `->[heat]`
labels an arrow, as in chemformula. Aligned, it is `\chemical{Zn} &\chemical{-> Zn^2+}`, since `&` cannot stand in the braces.
`\structure{CH3-CH2-CH3}` draws a chain; `=` and `#` are double and triple bonds.

## Every command

"Stays" is for the name; options in brackets become names everywhere.

| Package | Today | Becomes |
|---|---|---|
| `diagram` | `\node`; `\edge`, `\link` | stays; `\arrow`, `\link`; in `\diagram` |
| `flowchart` | `\start`, `\process`, `\decision`, `\subroutine`; `\stop`, `\io`; `\flow`, `\branch`, `\rejoin` | stay; `\finish`, `\inputoutput`; `\arrow` |
| `automaton` | `\state`; `\accepting{q}…`, `\initial{q}`; `\trans` | stays, all as large as the largest; `\state accepting:on`, `\state start:left`; `\arrow` |
| `er` | `\entity`, `\relationship`, `\attribute`; `\weakentity`, `\weakrelationship`; `\keyattribute`, `\multivalued`, `\derived`; `\connect`, `\connecttotal` | stay; `weak:on`; `\attribute kind:key`, `multivalued`, `derived`; `\link`, `\link total:on` |
| `circuit` | `\wire`, `\wires`, `\wirehv`, `\wirevh`; `\junction`, `\terminal`, `\ground`, `\supply` | `\wire`; stay |
| | `\resistor`, `\varresistor`; `\capacitor`, `\ecapacitor`; `\potentiometer`, `\inductor`, `\fuse`, `\lamp`, `\switch`, `\battery` | `\resistor kind:variable`; `\capacitor kind:polarized`; stay |
| | `\vsource`, `\isource`, `\acsource`; `\ammeter`, `\voltmeter`, `\ohmmeter`; `\diode`, `\zener`, `\led`, `\photodiode` | `\source kind:voltage`, `current`, `alternating`; stay; `\diode kind:zener`, `light`, `photo` |
| | `\npn`, `\pnp`, `\nmos`, `\pmos`; `\opamp`; `\ic{U}{p}{label}{left}{right}` | `\transistor kind:npn …`; `\amplifier`, `\comparator`; `\chip leftpins:{…} rightpins:{…} {U}{label}` |
| | new signs | `\thermistor`, `\photoresistor`, `\loudspeaker`, `\pushbutton` |
| `logic` | `\andgate`, `or`, `xor`, `nand`, `nor`, `xnor`, `not`, `buffer` | stay, in `\circuit` |
| `chemistry` | `\ce`, `\dn`, `\up`; `\atom`, `\bond`; `\dbond`, `\tbond` | `\chemical`; stay, in `\molecule`; `\bond kind:double`, `triple` |
| `plot` | `\plot`; `\xrange`, `\xstep`, `\xlabel`, `\xtickformat`, `\xcategories` and those of y; `\autorange`, `\histrange` | stays; `\xaxis`, `\yaxis`; nothing |
| | `\lineplot`, `\scatter`, `\fnplot`, `\stepplot`, `\areaplot`, `\bandplot`, `\bubble` | `\curve`, `\points`, `\function`, `\steps`, `\area`, `\band`, `\bubbles` |
| | `\bars`, `\errorbars`, `\histogram`, `\annotate`, `\legend[ne]`; `\trendline`; `\xline`, `\yline`; `\plottitle` | stay, `\legend at:above-right`; `\trend`; `\reference x:`, `y:`; `\plot title:{…}` |
| `timing` | `\timing`, `\signal`, `\clock`, `\bus`, `\guides`; `\states`; `\timearrow` | stay; `\periods`; `\arrow` |
| | `\timingparam`, `\tname`, `\tval`, `\tparam` | `\timingparameter`, `\timingname`, `\timingvalue`, `\timingboth` |
| `railroad`, `calendar` | `\railroad`, `\calendar` | stay, the second with `mark: weekstart: weekend:`; new `\yearcalendar` |
| `chess` | `\newgame`; `\fenboard`, `\chessfen`; `\showboard`, `\fendiagram` | stays; `\position`, `\positiontext`; `\board`, `\board position:{…}` |
| | `\mainline`, `\hidemoves`, `\showmoves` | `\moves`, `\moves show:off`, `\variation` |
| `chords` | `\chord[barre]{name}{frets}{fingers}` | `\chord barre:{…} fingers:{…} {name}{frets}` |
| `music` | `\score`; `\lyrics`; `musickey`, `musictimenum`, `musictimeden`, `musicclef` | stays; `\score lyrics:{…} key:F time:4/4 clef:bass {…}` |
| `map` | `\mapbounds` | `\drawmap west: east: south: north: {…}` |
| | `\drawmap`, `\place`, `\marker`, `\route`, `\region`, `\graticule`, `\scalebar`, `\northarrow`, `\neatline`, `\maplabel`, `\mapwater`, `\basemap`; `\mapx`, `\mapy` | stay; new `\land{cape.geojson}` (**new**: a reader) |
| `barcode` and its three | `\qrcode[ecc:h dark:navy]`, `\datamatrix`, `\isbn`, `\ean` | stay: `\qrcode correction:high color:navy fill:white {…}` |
| `theorem` | `\newtheorem{lemma}[theorem]{Lemma}[section]`; `proof`, `\qed`, `\qedhere` | `\newtheorem shares:theorem {lemma}{Lemma}`, `within:section`; stay |
| `box` | `framed[settings][title]`; `\newboxkind{rule}{Rule}{list}[chapter]{…}` | `framed settings:{…} [title]`; `\newboxkind list:rules within:chapter {rule}{Rule}{…}` |
| `glossary` | `\glossaryentry`, `\printglossary`, `\printacronyms`; `\gls`, `\glspl`, `\Gls`, `\Glspl` | stay; `\term`, `\terms`, `\Term`, `\Terms` |
| | `\newacronym`; `\acrshort`, `\acrlong`, `\acrfull` and `…pl`; `\glsresetall` | stays; `\term form:short`, `long`, `full`, and `\terms`; `\resetterms` |
| `float`; `solutions` | `wrapfigure`, `wraptable`; `solution`, `\printsolutions` | stay: `\begin{wrapfigure} side:right width:1.8in` |
| `bibliography` | `\bibliographydata`, `\citationscheme`, `\cite` and its kin, `\nocite`, `\printbibliography` | stay, the names of LaTeX and natbib; its `\bib…` layouts are `\bibliography…` |
| `book`, `document`, `base`, `currentlabel`, `typefaces` | all commands | stay, most being LaTeX's; only settings change (section 5) |
| `usfm` | all | stay; new settings `usfmnotes`, `usfmverses`, `usfmragged` |

## The order of work

A day each for one person, after the packages have been converted to expressions, so that no file is converted twice.

1. The engine's part: unknown options of a macro, sides as names of anchors, options that do not hide commands. `drawing`.
2. `diagram` with its three kinds; same sizes, baselines, `\\` in labels.
3. `circuit`: joins and places. 4. `circuit`: gates, chip, new signs, warnings.
5. `plot`: axes, two runs, settings. 6. `plot`: series, named data, trend, logarithmic axes. 7. `readtable`, `\datarows`.
8. `timing` and `railroad`. 9. `chemistry`. 10. `units`. 11. `calendar`, `chords`, `chess`. 12. `music` and `map`.
13. `barcode`. 14. `math`, `exercises`, `box`, `float`. 15. `glossary`, `bibliography`, names of the lists.
16. `letter` and `resume`. 17. `slides`. 18. Demos, styling.md, packages.md, a page for AI models with one example a package.

**The book.** In "Diagrams" and "Science" every example changes, and the sections on settings and on charges shrink. "Music,
Chess, and Other Pleasures" changes its options and settings, "Scripture" a few settings. Small changes: theorems in
"Mathematics", `wrapfigure` and the tide curve in "Tables and Figures", the glossary in "Finding Things", the barcode in "Front
to Back". Each chapter is best done the day after its package.

## What the language lacks

1. **A misspelt option of a macro is not noticed**: `\arrow bnd:20 {a b}` takes `bnd:20` for the list of ends. The engine's own
   commands refuse one. Without this the whole style is unsafe, so it comes first.
2. **An option hides the command of its name in the body**: with `[at:]`, `\at` is the option. `\let\drawingAt\at` gets around it.
3. A reader of tables, later of GeoJSON. 4. A place inside text read as written, for a grammar or a score. 5. An environment
that hands its body to a macro, for `slides`. 6. `\keep\def`, planned with the scopes, for the words of a drawing.

## For you to decide

| Question | I recommend |
|---|---|
| Braces or environments for drawings; does the compass leave the engine | braces; yes (sections 1 and 2) |
| `\chemical` or `\ce` | `\chemical`, though `\ce` is what chemists type |
| Do LaTeX's names (`\cite`, `\ref`) stay | yes, they are known; `\gls` is known to few, and goes |
| Diagrams in the text's typeface | yes, though every drawing in the book changes its look |

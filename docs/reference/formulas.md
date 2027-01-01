# Formulas

Formulas are part of the engine and need no package. The commands are the ones that LaTeX and its package amsmath have made
usual. Theorems, proofs and truth tables are in [the package `math`](https://github.com/texish/math/blob/v1.1.1/README.md); quantities with units in
[`units`](https://github.com/texish/units/blob/v1.1.0/README.md); the signs are listed on [a page of their own](symbols.md).

| Written | What it is |
|---|---|
| `$…$` | a formula in the line |
| `$$…$$` | one on a line of its own, in the middle |
| `\begin{equation}…\end{equation}` | the same, with a number |

```texish
A right triangle has $a^2 + b^2 = c^2$, and the solutions of $ax^2 + bx + c = 0$ are
$$x_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.$$
```

Letters are variables, and set in italics. Spaces mean nothing, and a blank line in a formula is an error. A dollar sign in the
text is `\$`.

## Building a formula

| Command | What it does |
|---|---|
| `x^2` `x_i` `x_{i,j}^{2n}` | raised and lowered; more than one sign stands in braces |
| `f'` `f''` | primes |
| `\frac{a}{b}` | a fraction; `\dfrac` and `\tfrac` are as large as in a display, or as small as in a line |
| `\frac[left={(}, right={)}, rule=0pt]{a}{b}` | one with fences, or a line of another thickness, which LaTeX has in `\genfrac`; `style` is `display`, `text`, `script` or `scriptscript` |
| `\cfrac{1}{2 + \cfrac{1}{3}}` | a continued fraction; `[l]` or `[r]` puts the numerator to a side |
| `\binom{n}{k}` | a binomial; `\dbinom` and `\tbinom` as above |
| `\sqrt{x}` `\sqrt[3]{x}` | roots |
| `\text{…}` | words, with their spaces; outside a formula it is `\mbox` |
| `\textbf{nil}` `\textsc{max}` | the same in another [font of the text](fonts.md#shapes), and so with `\emph` and the others. In it `$x$` is a formula |
| `\operatorname{rank}` | a word that is an operator, as `\sin` is; `\operatorname*{argmax}` has its limits below |
| `\overbrace{…}^{…}` `\underbrace{…}_{…}` | a brace with a label |
| `\overset{a}{=}` `\underset{a}{=}` `\overunderset{a}{b}{=}` | something small over a sign, under it, or both. `\stackrel{a}{=}` makes it a relation |
| `\boxed{…}` | a frame |
| `\cancel{…}` `\cancelto{0}{…}` | struck out, and with an arrow to what is left |
| `\not=` | the sign after it, struck through |
| `\pmod{n}` `\mod{n}` `\pod{n}` | (mod *n*), mod *n*, (*n*) |
| `a \over b` `a \atop b` | all that is before them in the group over all that is after, with a line and without, as large as the parts of a `\frac` |

`\limits` after an operator puts its scripts above and below, and `\nolimits` beside it. `\sideset{_a^b}{_c^d}\prod` sets signs at the
corners of one. `\varinjlim`, `\varprojlim`, `\varlimsup` and `\varliminf` are limits with an arrow or a line, and `\idotsint` an integral
over any number of variables.

## Fences

| Command | What it does |
|---|---|
| `\left( … \right)` | fences as high as what is between them; `.` is none, and `\\|` a double bar |
| `\middle\|` | one between them, as high |
| `\big(` `\Big(` `\bigg(` `\Bigg(` | larger by steps. They open with an `l`, `\bigl(`, `\Bigl(`, `\biggl(`, `\Biggl(`, close with an `r`, `\bigr)`, `\Bigr)`, `\biggr)`, `\Biggr)`, and stand between with an `m`, `\bigm`, `\Bigm`, `\biggm`, `\Biggm` |
| `\fence[size=2, class=open]{(}` | the same by a number, from 1 to 4, and more for larger ones; the class, which gives it its space, is `open`, `close`, `rel` for a relation or `ord` for a letter, and without it that of the sign |

Every sign under [Fences](symbols.md#fences) may stand wherever one is asked for, in the options `left` and `right` of `\frac` too, and so may `(`, `)`,
`[`, `]`, a brace after its backslash, `|`, `/`, `<`, `>`, which are ⟨ and ⟩, `\backslash`, `\vert`, `\Vert`, `\arrowvert`, `\bracevert` and the arrows that point up
or down. All grow with what is between them but the corners, `\ulcorner` and the like: no typeface has larger ones.

## Marks and arrows over letters

`\hat` `\check` `\tilde` `\acute` `\grave` `\dot` `\ddot` `\dddot` `\ddddot` `\breve` `\bar` `\vec` `\mathring` stand over one letter: `\vec{x}`.

`\widehat`, `\widetilde`, `\overline`, `\underline`, `\overrightarrow`, `\overleftarrow`, `\overleftrightarrow`, `\underrightarrow`, `\underleftarrow`
and `\underleftrightarrow` are as wide as what they stand over.

These arrows are as long as the words over them, and under them in brackets, `\xrightarrow[below]{above}`: `\xrightarrow`, `\xleftarrow`,
`\xleftrightarrow`, `\xRightarrow`, `\xLeftarrow`, `\xLeftrightarrow`, `\xmapsto`, `\xrightleftharpoons`, `\xleftrightharpoons`.

## Letters

| Command | What it gives |
|---|---|
| `\mathbb{R}` `\mathcal{L}` `\mathfrak{g}` | double, script and Fraktur letters, capital and small |
| `\mathscr{L}` | script letters of another hand, rounder than those of `\mathcal` |
| `\mathbf{x}` `\boldsymbol{\alpha}` | bold upright, and bold as the letter is. No math font here has bold signs: `+` or `\to` in a `\boldsymbol` stays as it is, with a warning |
| `\mathrm{d}` `\mathit{ab}` `\mathsf{A}` `\mathtt{A}` | upright, italic as a word, sans-serif, monospaced |

Each takes one sign, as `\hat` does, or what stands in braces: in `\mathbf ab` the a is bold.

Latin Modern Math has one script alphabet only, and the letters of `\mathscr` are from New Computer Modern Math; where that is not
installed, `\mathscr` gives those of `\mathcal`. In a text that is copied the two are the same letters.

## The math font

A formula is in the math font that was drawn for the main typeface of the document: beside New Computer Modern in New Computer Modern Math, beside EB Garamond in
Garamond-Math, and beside any other in Latin Modern Math. In a passage in another typeface, `\fontspec{Cinzel}` or `\sffamily`, it stays so. `\setmathfont` chooses one, which
holds to the end of the group whatever the main typeface is, and what the document says over what a package says:

```texish
\setmathfont{New Computer Modern Math}
$\int_0^1 f(x)\,dx$

{\setmathfont{Latin Modern Math}[Scale=0.95] $x^2$} and $x^2$
```

It is a [typeface](fonts.md#the-typefaces) by any of its names, or a font file, `\setmathfont{XITSMath-Regular.otf}`, as in
[the commands for the text](fonts.md#files-and-features). `texish add "google:STIX Two Math"` adds the math font of STIX to a project. The font needs a table `MATH`, which fonts for formulas have:

```texish error
\setmathfont{Noto Serif}
```

```text
\setmathfont: 'Noto Serif' is no font for formulas: it has no table MATH (line 1, column 13):
\setmathfont{Noto Serif}
```

The options are in brackets, after the font or before it:

| Option | What it is |
|---|---|
| `Scale=0.95` | its size, as a part of the size that the text asks for. The font that goes with the main typeface has the scale of that |
| `Scale=MatchLowercase` | the size at which an x is as high as in the main typeface; `MatchUppercase` does so with an H |
| `mathcal=ss03` `mathscr=ss01` | the feature of the font that has the letters of `\mathcal`, or of `\mathscr`; `none` where the font has them not, and they are to come from New Computer Modern Math |

The two script alphabets need no option in the fonts that texish brings, nor where the font has the letters of `\mathscr` in the way of Unicode, by variation selectors. A font that says nothing
has one alphabet for both commands. In STIX Two Math `\mathscr` is `mathscr=ss01`, and in XITS Math it is `mathcal=ss01`.

Signs that the font lacks are set in New Computer Modern Math, at the size at which both have their axis at the same height.

## Space

`\,` `\:` `\;` (also `\thinspace`, `\medspace`, `\thickspace`), `\!` (also `\negthinspace`), `\negmedspace`, `\negthickspace`, `\quad`, `\qquad`
and `\ ` as in the text, but not `\space`, which is nothing here, as a typed space is; `\mspace{18mu}` is so many eighteenths of the size. `\phantom` and `\smash` are with [the boxes](boxes.md#moving-a-box).
`\mathstrut` has the height of a parenthesis and is not seen.

`\displaystyle`, `\textstyle`, `\scriptstyle` and `\scriptscriptstyle` choose the size of what comes after them, to the end of the group,
of the cell, or of the part of a fraction at an `\over`; what stands before them stays as it is. `\mathord`, `\mathop`,
`\mathbin`, `\mathrel`, `\mathopen`, `\mathclose`, `\mathpunct` and `\mathinner`, each with an argument in braces, say what a sign counts as
for the space around it.

## Matrices and cases

| Written | What it is |
|---|---|
| `\begin{pmatrix} a & b \\ c & d \end{pmatrix}` | a matrix in parentheses; also `\pmatrix{a & b \\ c & d}` |
| `matrix` `bmatrix` `Bmatrix` `vmatrix` `Vmatrix` | with no fence, with brackets, braces, bars, double bars; as commands `\matrix`, `\bmatrix`, `\Bmatrix`, `\vmatrix`, `\Vmatrix` |
| `smallmatrix` | one for a line of text |
| `\begin{array}{c\|c}` | with its columns said, `\hline` between rows, or `\hline[2pt]`; `\begin{array}[t]{c}` stands on the line of its first row, and `[b]` on that of its last |
| `\begin{cases} 1 & \text{if } n > 0 \\ 0 & \text{else} \end{cases}` | a brace over cases |
| `\cases{1 & if $n > 0$ \\ 0 & else}` | the same, with words in the second place |
| `\hdotsfor{3}` | dots over three columns |
| `\substack{i < n \\ j < m}` | several lines under an operator; `\begin{subarray}{l}` has them flush left |

A loop may make the rows: see [the language](language.md#rows-of-a-table-from-a-loop).

```texish
$$A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}, \qquad
|x| = \begin{cases} x & \text{if } x \ge 0 \\ -x & \text{if } x < 0 \end{cases}$$
```

## Displays with numbers and several lines

| Environment | What it is |
|---|---|
| `equation` | one formula with a number |
| `align` | several, lined up at the `&`; a second `&` begins another pair on the line |
| `gather` | several, each in the middle |
| `multline` | one that is too long for a line: the first part at the left, the last at the right |
| `flalign` `alignat` | as `align`, from margin to margin, or `\begin{alignat}{2}` with no space between the pairs |
| `split` `aligned` `alignedat` `gathered` | lines inside a display, with one number for all; `\begin{aligned}[t]` puts the first line on that of the formula around, `[b]` the last. `split` does not take this |

With a star, `align*`, there are no numbers. `\label{…}` in a row names its number, `\eqref{…}` prints that in parentheses.

```texish
\begin{align}
f(x) &= (x + 1)^2 \label{f} \\
     &= x^2 + 2x + 1 \notag
\end{align}
By \eqref{f} it is never less than 0.
```

| Command | What it does |
|---|---|
| `\notag` `\nonumber` | no number on this row |
| `\tag{*}` | this in place of the number; `\tag*{*}` without parentheses |
| `\intertext{…}` `\shortintertext{…}` | a line of words between two rows |
| `\shoveleft{…}` `\shoveright{…}` | a line of a `multline` at a side |
| `\displaybreak` | ends the page after this row, the last one too; from `\displaybreak[0]`, where a page may end, to `[3]` it is asked for more and more |
| `\allowdisplaybreaks` | pages may end between rows, from here on. `\allowdisplaybreaks[1]` allows it less readily, from 0, never, to 4, which it is without a number |
| `\eqno (7)` `\leqno (7)` | in a `$$…$$`: a number at the right, or at the left. In an `equation` it stands for the number, which is not counted. A `\label` takes it, without the parentheses |
| `\besidelast{…}{otherwise}` | sets the first at the end of the display or the line before it, if there is room, as the sign at the end of a proof; under the number of a display that has one there |
| `\displaysign{…}` | in a display: this where its number is, or under that of an `equation`, as `\qedhere` of [`math`](https://github.com/texish/math/blob/v1.1.1/README.md) does |

| Setting | What it is | Default |
|---|---|---|
| `abovedisplayskip` `belowdisplayskip` | the space around a display; may stretch | 10pt plus 2pt minus 5pt, both |
| `abovedisplayshortskip` `belowdisplayshortskip` | the same where the formula begins more than two ems past the end of the line above it, or no line of text is above. A display of several lines never has them | 0pt plus 3pt, 6pt plus 3pt minus 3pt |
| `interdisplaylinepenalty` | against ending a page between two rows | 10000 |
| `mathsurround` | room at each side of a formula in a line | 0pt |
| `scriptscale` `scriptscriptscale` | the size of scripts, and of the scripts of scripts, as parts of that of the text; at most 1, and the second no more than the first. For the formulas that begin after it is set | 0: what the font says, 0.7 and 0.5 |
| `relpenalty` `binoppenalty` | against ending a line after a relation, and after an operator | 500, 700 |

`\theequation` is the macro that prints the number, `\renewcommand{\theequation}{\value{section}.\value{equation}}` for instance, and
`\equationname` the word that `\autoref` puts before it. Inside another command, `\ifmath{yes}{no}` asks whether this is a formula.

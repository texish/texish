# Values: what a variable holds

A variable, an item of a sequence, an entry of a map and the value of a macro's `name=` parameter all hold a `Value`
(`texish/lang/value.avin`). Most are data: a number, a length, a glue, a point, a sequence, a map, a box. Two are what a
document writes:

- **`Text`** is characters and nothing more. A `$` in one is a dollar sign.
- **`Material`** is what a document wrote that is more than characters: a formula, a command, a box. It has a `text`, for
  whatever reads text, and a `content`, which is what is set.

## How a value comes about

An argument that is a value, as that of `\set`, an item of `\seq` or the entry of a `\map`, is evaluated by
`Processor.evalTokensExpr`. A lone variable gives its own value, whole. An argument that is only characters is read as a
number, a length or a glue where it is written as one, and is else a `Text`.

An argument with commands or a formula in it is run, once, by `evalBodyExpr`. While it runs, a `Collector`
(`texish/lang/collector.avin`) takes what it writes in place of the page. So an assignment in it is made once, and a random
number is drawn once. What is collected is a `Text` where only characters were written, and else a `Material`. An argument
that is read for its text alone, as a condition is, keeps no more than that.

A list written out may be set to a variable, `\set pairs {{1 2} {3 4}}`. It is the text `1 2 3 4` for whatever reads or sets
text, and is kept as a `Material` whose parts are only `Words` and `Group`, a group for each item in braces that has
white space in it or nothing. `\seq`, `\for` and the like make the same items of it as of the list where it is written.
Braces around the whole, or inside a word, mean nothing and are not kept.

A formula is known by where it came from: the handler gives it to the collector when it meets the `$` or the
`\begin{equation}` of one. No text is searched for dollar signs, so `\cat{\chr{36}}{x\chr{36}}` is the text `$x$` and is
printed so.

## What a material is made of

`content` is a list of nodes of the type `Content`:

| Node | Holds | Is set as |
|---|---|---|
| `Words` | characters | a text value is: word by word, so that lines break between the words |
| `Formula` | its tokens, its form (`$…$`, `$$…$$` or the environment it is), its source, where it was written | the same formula typed there |
| `Recorded` | a command that is a part of a line, its arguments settled, and what a reader sees of it | the same command written there |
| `Group` | nodes, a change of the font or the colour the first of them; or an item in braces of a list | they are, in a group, with which the change ends |
| `Symbol` | the name of a symbol, `\alpha` or `\sum`, in a value written in a formula, `$\set k {\alpha}…$`, and its character | the symbol, and outside a formula a formula with it |
| `AsSource` | a text that is source, which `\indexterm` gives | its characters |
| `Held` | an object of the host's, a box | that box, as it is |

The `text` of a material is that of its nodes, one after another: a formula's is its source with the signs around it,
`$n=2$`, and a command's or a box's what is read in it.

A formula in a material that is used inside a formula becomes a part of that one, without its signs.

## Which names are looked up when

**Everything with a meaning of its own in the language is settled where the material is written**, in a formula as in the
words around it:

- a variable, a field of a map, and a command that gives a value, as `\the{…}`, `\nth`, `\value` or `\randomint`, are
  replaced by the value they have then;
- a macro is replaced by its body, with its arguments;
- `\if` leaves the branch it chooses, and `\for` and `\while` the bodies they ran;
- an assignment, `\set`, `\newcommand` or a step of a counter, is made then. In a formula one that is not global ends with the
  formula, or with the braces it is in.

So `$n=\n$` stored in a loop keeps the number of its step, and a later `\newcommand` or `\set` changes nothing in what is stored.

**What sets something is settled where the material is used**: a symbol, `\frac`, `\sqrt`, `\mathbf`, `\color`, `\text`,
`\label` or a matrix in a formula. The fonts, the size and the colour are those in force there, so a stored formula is
large in a heading and small in a footnote.

**A built-in command that is left in a value stays that command.** A later `\newcommand` or `\set` of its name does not reach
it, and neither does the value's own: `\set alpha {$\alpha + 1$}` is the letter and 1, and `\renewcommand{\fbox}[a]{…}` leaves a badge
made with `\fbox` as it is. It is the same for a title in the contents, the running heads, an index and references. Where the
value is set, `Processor.processSettled` reads those names past the document's variables and macros
(`Handler.builtInNames`). A name that meant nothing where it was written is looked up where the value is used.

**A command that is a part of a line is recorded**, outside a formula too, and carried out where the material is used:
changes of the font, its features, the size and the colour; `\hbox`, `\mbox`, `\makebox`, `\raise`, `\lower`, `\phantom`
and `\smash`; the language of the text, `\foreignlanguage` and `\breakanywhere`; places to break; the frames, lines, turns and
scalings of `framing.avin`; the strokes of `cancel.avin`; spaces and kerns, `\vrule`, leaders of dots and
rules; links. So `\set badge {\fbox{\bfseries New}}` is large in a large title and small in the contents. Its arguments
are settled where it is written, and its content is a material itself. What depends on the font, as a kern of `.5em`, is measured where it
is used. A change is carried out where it is written as well, for what is held as a box after it, and ends with the value.
A setting that such commands go by, as `fboxsep` or `cancelcolor`, is recorded where it is set in a value. The space after a change is
dropped in a value as it is in the text, so `\set new {\bfseries New}` begins with its N.

**A drawing is recorded with what its names mean** (`Rooted`, `texish/lang/rooted.avin`): the body of a `\picture` is kept as
it is written, with the values that the variables, the macros and the counters it can reach have there, and is carried out as
a whole where the material is used, in the font, the size and the colour there. So `\set w {2em}` in it is two of that font's
ems, and the box around a word is as wide as the word is there. What it sets for the document is done once, where it is
written, and what it drew at random it draws again. `\whereused{…}` makes any content such a one, for what measures
the font it is in: the `\LaTeX` and `\TeXish` logos are in one. A name that the body makes up while it runs, as `\value{\cat{a}{b}}`
does, is looked up where the material is used, but for a counter's.

`\includegraphics`, `\includegraphics` and `\usebitmap` are recorded with their image, which is found where they are written.

**Another thing with a layout of its own is made where it is written** and held as its box: a `\vbox`, a table, a bar code. So is what any other command adds.

A command says which kind it is where it is bound: `registerValue` for one that gives a value, `registerAction` for one that
acts on the document's names and what is read next, `registerInLine` and `registerChange` for one that is recorded
(`texish/lang/recording.avin`), with what its arguments are, and `register` for one that sets something. In a formula a value stands
as one token that carries the value (`Held`), so `x^\n` with 12 for `\n` has the
superscript 12.

## What passes a material on, and what reads its text

Passed on whole: `\set`, `\let`, `\the`, `\seq`, `\map`, `\mapset`, `m[key]` and `\m.key`, `\nth`, `\head`, `\last`,
`\slice`, `\append`, `\prepend`, `\put`, `\concat`, `\reverse`, `\sort`, `\filter`, `\transform`, `\for` over a sequence, a
`name=` parameter, a macro's argument. An argument that is content, as that of `\section`, `\caption` or a picture's `\at`,
sets it like anything else written there.

These read its `text`, as they would a `Text` with the same characters:

- comparison: `=`, `<`, `>` and `in` in an expression, `\ifx`, `\contains`, `\indexof`, and the order of `\sort`;
- the string functions, `\cat`, `\join`, `\size`, and a loop, `\nth` or `\slice` over the material itself, which go by its
  characters;
- keys of maps, names of labels, files and fonts, `\typeout`, `\warning` and `\error`.

A material is a number, or true, where its text is.

## Titles

A title is run for what names it elsewhere with every variable and counter put back, since it acts where its heading is
set. `currentlabelname` holds it as a value like any other. The contents, the page marks and the names of labels are read in
another pass over the document or from its pages, so they have it as source, which `Processor.sourceOf` writes: a formula
with its signs, a recorded command with its settled arguments, and every character that is syntax escaped, so that no text
is read back as a formula. A coloured word is so coloured in the contents and the running heads too. What has no source, a drawing, an image, or a box with a rule or a
frame in it, is kept beside the table of references, and its source is `\keptpart{key}{text}`, which sets what was kept. The
key is made of all that the drawing depends on, so it is the same in the next pass if the drawing is, and a title whose
drawing has changed is another title. In a document that has not kept it, which reads the labels of this one, it is its text.
Any other box that is held is its text there. The outline of a PDF has plain text: of a formula its characters, and of a command what is
read in it.

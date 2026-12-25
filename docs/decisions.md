# Decisions for review

Choices made while building, on the best judgement available, each open to change. Newest last.
"Differs" means a page or message may not match the earlier engine, 0.34.

| Date | Decision | Why | Differs |
|---|---|---|---|
| 2026-12-22 | Errors in a document are `Result` values with a source position | a trap then always means a bug in texish | no |
| 2026-12-22 | Boxes are a closed sum type that stores its size | the compiler names every place a new kind must be handled; measuring costs nothing | no |
| 2026-12-22 | Pictures live in `texish.layout`, not a module of their own | a picture holds boxes and a box holds a picture | no |
| 2026-12-22 | Canvas operations take colour and pen as arguments | no drawing state can leak from one box to the next | no |
| 2026-12-22 | A character is a code point everywhere | letters beyond the BMP work in names, columns and accents | yes, where a surrogate pair was split |
| 2026-12-22 | `NaN`, `5d`, `0x1p3` and `1e999` are not numbers | only decimal notation is texish's | yes |
| 2026-12-22 | Of equally good paragraph breakings, the one with fuller earlier lines wins | the earlier choice followed hash order: an empty box before the text could change its breaks | line breaks, where all lines stretch without limit |
| 2026-12-22 | A mark straight after `«` keeps its full fine space of 3pt | it was halved twice | yes |
| 2026-12-22 | A picture `\group` also restores the line width | the group restored it in the drawing but not in what a later command read | yes |
| 2026-12-22 | A USFM `\fig` inside a span, heading, note or cell is set after what holds it | a block image cannot stand inside those arguments | yes |
| 2026-12-22 | A BibTeX name made only of commas is left out | it crashed | yes |
| 2026-12-22 | A cross-reference table that never settles reports `settled = false` | a caller can then warn; nothing was said before | not yet |
| 2026-12-22 | Tables can be set to a stated width, the space between columns taking up the difference | only natural widths existed | new |
| 2026-12-22 | A table cell whose glue cannot stretch still takes its column's full width | it stayed narrow and pushed later columns out of line | yes |
| 2026-12-22 | A column of negative width stays negative in a table with a `\noalign` | the `\noalign` alone changed it to 0 | yes |
| 2026-12-22 | Code is highlighted by a binding to sysl's `highlighter` package, in `texish.highlight` | it runs the TextMate grammars unchanged on the regex engine they were written for; a port on avin's own regexes lacks matching from a position and would differ silently in POSIX classes. Cost: the Oniguruma library | no |
| 2026-12-22 | An accent over a single letter sits at the attachment point its font gives | the font's designer placed it; the earlier engine centred on half the width by accident of a wrapping box | yes, slightly |
| 2026-12-22 | A formula sets each size from its own font (text, script, scriptscript) | sizes are chosen once, not rescaled at every use | no |
| 2026-12-22 | A symbol keeps the colour in force where it was entered | a colour change later in the formula recoloured some large operators | yes |
| 2026-12-22 | A runaway document stops with an error: 5 million expansions from one call, a million stacked sources, 500 nested evaluations | it ran out of memory or stack instead | only for runaways |
| 2026-12-22 | A braced argument that is never closed is an error at its opening brace | the place to look is where it opened | message |
| 2026-12-22 | `\parskip` goes directly above its paragraph and is dropped at the head of a page, as in TeX | it could land above an earlier rule, or above the topskip | yes, where parskip is not 0 |
| 2026-12-22 | The engine's modes are an open trait, not a sum type | tables, math and pictures live in modules the engine does not depend on | no |
| 2026-12-22 | A cutout is an item of the vertical list | it ships with its page and needs no list kept beside it | no |
| 2026-12-22 | A value of the wrong kind for a parameter is refused at `\set` | the mistake is reported where it is made, not where it is first used | place of the message |
| 2026-12-22 | Marks and floats inside columns go to the page | marks stayed in the column and floats were lost | yes |
| 2026-12-22 | Output files are written only after every page has drawn | a failure leaves an existing file untouched | yes |
| 2026-12-22 | A PDF of no pages is an error | there is nothing to write | to check |
| 2026-12-22 | The mapping from grammar scopes to colour categories is texish's own | the `highlighter` package's mapping has no operator colour for escapes and placeholders | no |
| 2026-12-22 | A C escape such as `\0` or `\x7f` is coloured whole | the grammar says so; the earlier engine misread `{,2}` in its pattern | yes, in C listings |
| 2026-12-22 | Every grammar error names its file | the message was bare for a bundled grammar | message |
| 2026-12-22 | `\range` over 10 million numbers and `\repeat` over 10 million bytes are errors | they had no limit, and exhausted memory | only for runaways |
| 2026-12-22 | `\sort` orders words by code point | it is the order of the text itself, not of its UTF-16 form | only between rare characters |
| 2026-12-22 | `\oklchof` is bound by the typesetting processor, `\oklch` by the language | reading a colour name needs `texish.layout`, which the language does not depend on | plain templates lack `\oklchof` |
| 2026-12-22 | `\message`, `\warning` and `\error` read their text even while a package loads | the message of a loading package was empty | messages |
| 2026-12-22 | Counters stop at the limits of a whole number | they wrapped round to negative numbers | only for runaways |
| 2026-12-22 | Every file a document names comes through one `AssetSource` that the caller passes | search order lives in one place, and a host can keep a document off the disk | no |
| 2026-12-22 | A file name is evaluated, so `\include{ch/\n}` works | commands in it were dropped silently | yes |
| 2026-12-22 | 500 nested files or 10,000 nested environments are an error, and hooks count as expansions | runaways ended in a crash | only for runaways |
| 2026-12-22 | A `.bib` file that is not UTF-8 is an error | its letters would come out wrong | only for such files |
| 2026-12-22 | `\parskip` takes the value in force where the paragraph ends | kept from the earlier engine; TeX takes the value where the paragraph starts | no |
| 2026-12-22 | A `\vskip` written at the head of a page stays; only `\parskip` is dropped there | kept from the earlier engine: a space asked for by hand is meant | no |
| 2026-12-22 | `\wrappenalty` also holds between paragraphs beside a figure | a page could break there and leave the figure alone | yes |
| 2026-12-22 | Space at the ends of a `\keeptogether` group stays outside it | a page break drops it, as it drops other space | yes |
| 2026-12-22 | The cells of `aligned`, `align*`, `split` and `gathered` are set in display style, those of matrices and `cases` in text style | as amsmath does; asked for by the course book | yes |
| 2026-12-22 | A matrix in a script keeps text-size cells; `smallmatrix` is for small ones | as amsmath does; the cells used to shrink | yes |
| 2026-12-22 | `\cfrac` sets its numerator and denominator in text style at display size, as amsmath does, with no space added outside | nested fractions stay the same size | new |
| 2026-12-22 | `\limsup` and `\liminf` print as "lim sup" and "lim inf" | as in LaTeX | yes |
| 2026-12-22 | `\vdots` is an ordinary symbol | as in LaTeX; it had the spacing of an inner formula | yes, slightly |
| 2026-12-22 | A symbol with no Unicode character of its own takes the nearest one, or stays undefined where there is none near | a wrong sign is worse than an error | new |
| 2026-12-23 | Text in several fonts is one run that keeps the font asked for | line breaking and hyphenation see the word whole where a character came from a fallback font | yes, where fallback fonts are used |
| 2026-12-23 | `\serif` after `\mono` returns to the family the text was in | it went to Latin Modern where the family has no typewriter face | yes |
| 2026-12-23 | Font families are data, opened when first used | nothing is loaded that a document does not use | no |
| 2026-12-23 | Emoji are recognised by Unicode's own property | it was a list of ranges and a guess by width | only for rare characters |
| 2026-12-23 | Footnotes set inside a group go on counting after it | their numbers were set back at the end of the group, and repeated | yes |
| 2026-12-23 | `\columns` ends the paragraph inside a box too | the text before it ran into the columns | yes |
| 2026-12-23 | `\newpage` on an empty page ships a blank page | kept from the earlier engine | no |
| 2026-12-23 | The boxes of a listing are made before any goes on a page | the head and foot of a page that ended inside a listing came out in the code face | yes |
| 2026-12-23 | A cell may span columns, by TeX's rules | tables without it are poor | new |
| 2026-12-23 | `\cline` takes no room | as in LaTeX | yes |
| 2026-12-23 | `\tabular` leaves the line spacing inside its cells alone | a paragraph box in a cell had its lines run together | yes |
| 2026-12-23 | A typed space at the end of a `\tabular` cell sets nothing; in `\halign` it counts | as LaTeX and TeX have it; it pushed centred cells to the left | yes, slightly |
| 2026-12-23 | A document whose references never settle gets a warning | its page numbers may be wrong, and nothing said so | message |
| 2026-12-23 | `\message` prints from the last pass only | each pass repeated it | messages |
| 2026-12-23 | A contents title breaks between its words | a long title could not break; one inside a link is still one box | yes, for long titles |
| 2026-12-23 | A numbered display is centred on the whole line, as TeX does, or in the space left where that is tight | it was always centred in the space left beside the number | yes, for numbered displays |
| 2026-12-23 | An equation number that does not fit beside its display goes on a line of its own | it ran into the formula | yes |
| 2026-12-23 | `equation`, `align` and `gather` number their rows, unless the document defines them itself | asked for by the course book; older documents keep their own | new |
| 2026-12-23 | `\text` in a script is as small as the script | as amsmath does | yes |
| 2026-12-23 | `\mono`, `\sans` and `\serif` in a script are as small as the script | as `\text` is; they were set at full text size | yes |
| 2026-12-23 | A `$` that is never closed is an error where it was opened | the message pointed at the end of the document | message |
| 2026-12-23 | A word wider than the line is hyphenated where it can be | it stood out into the margin whole, when no good breaks existed | yes |
| 2026-12-23 | A document without the fonts it starts in stops, naming the file that is missing | the core families were compiled into the program | installation |
| 2026-12-23 | An error in an included file or a package names that file | it named the main document | message |
| 2026-12-23 | A document of no pages is an error | a PDF of one point square, or no PNG at all | yes |
| 2026-12-23 | The program looks in every installation tree it finds, in order | only in the first | installation |
| 2026-12-23 | A link to a place the document has not got is no link | the same, but Cairo would send it to the top of a page | no |
| 2026-12-23 | A warning about a font names the line of the source | it named no line | message |
| 2026-12-23 | The spaces in `\textsup` and `\textsub` are of the script's size | of the size of the text around it | yes |
| 2026-12-23 | A parameter that nothing has set reads as undefined | reading it stopped the document | no |
| 2026-12-23 | An image is opened once for all the passes of a document | each pass read and decoded it again | no |
| 2026-12-23 | A slanted symbol in a formula is followed by its italic correction, by TeX's rules: none before a script, inside a word as in `\mathit{diff}`, or where the symbol is a whole script, radicand or part of a fraction | asked for by the course book: the P of `$P(k)$` leaned into the parenthesis | yes, in most formulas |
| 2026-12-23 | A heading goes to the next page with a `\keeptogether` or `\columns` below it that does not fit; a group too tall for a page with its heading is set loose | the heading was left alone at the foot of the page | yes |
| 2026-12-23 | `\ldots` draws the font's own dots | it set three full stops | yes, slightly |
| 2026-12-23 | A point worked out by `\padd`, `\point` and the like leaves the current point alone | it moved the point, against its own description | yes |
| 2026-12-23 | `\arrow heads:` with a value it does not know is an error | the arrow had no head, and nothing said so | message |
| 2026-12-23 | `\glyph` and `\fontglyph` refuse a number that is no character | nothing was drawn | message |
| 2026-12-23 | After a line break in a table cell, only material brings the space back, not glue or a kern | the space came at the start of the new line | yes, slightly |
| 2026-12-23 | `\centerline` gives a warning for what is wider than the measure, by `\hbox within:` | asked for by a book: a word stood out over both edges of the paper, and nothing said so | message |
| 2026-12-23 | A mistake a bundled package finds (an unknown citation or glossary entry, a chess move it cannot read, data too long for a symbol) is a warning | it was an ordinary message, with no line and lost among the document's own | message |
| 2026-12-23 | A line that no breaking keeps within the tolerance may end after a slash of an address | the address went whole to the next line and left the one before it stretched | line breaks |
| 2026-12-23 | A warning about something in an argument names the line it is written on, and a paragraph there its own lines | it named the line the argument ends on, far from the cause in a long picture, table or box | message |
| 2026-12-23 | A line break after nothing but endless glue in a box sets nothing, as straight after its brace | what `\centerline{` centres stood half a space to the right where its text began on the next line | yes, for text there |
| 2026-12-23 | A line break before a `\picture` in a line of text is a space | the space was lost, or came after the picture | yes, slightly |
| 2026-12-23 | A typed space between two boxes is set though a paragraph has ended since the last text | the line break of the ended paragraph swallowed it | yes, by a space |
| 2026-12-23 | In a picture as large as its ink, a letter of a formula counts for what is drawn of it, as text does | it counted for its advance, so the picture was off centre by part of a point | yes, slightly |
| 2026-12-23 | Glyphs are measured alike for PNG and PDF | on an image, glyphs of the CJK fonts came out a thousandth of the size higher and deeper than in a PDF | yes, in PNG, by 0.01pt |
| 2026-12-23 | Text is drawn just where it was set | its place was rounded to 1/256 of a pixel, which can move a letter by a quarter of a pixel | yes, in PNG, single letters |
| 2026-12-23 | The packages take the typeface of what they set besides the text from `\docfont`, and of headings and titles from `\headingfont`, which follows it; each piece has a style macro over them (`\sectionstyle`, `\headlinestyle`, `\caltitlestyle`) | each macro named Latin Modern, so a document in another typeface had to redefine it whole | no |
| 2026-12-23 | A digit under a barcode is centred by its width | it was taken to be half an em wide, as those of Latin Modern Sans are | no |
| 2026-12-24 | A printed solution gives the page its exercise begins on, by a label the `theorem` package puts on the first line of every theorem (`\thmlabel`) | it gave the page where the solution was written, which is where the exercise ends; found in the course book | yes, where an exercise crosses a page |
| 2026-12-24 | The contents of a book set chapters at the margin, and each level below 18pt further in | chapters stood 18pt left of the margin, and sections at it; found in the course book | yes, in every book's contents |
| 2026-12-24 | In the list of works no full stop follows a field that ends in one, or `n.d.` | two were set, "n.d.."; found in the course book | yes, in such entries |
| 2026-12-24 | A box that starts on the next page takes the heading above it along, or whatever no page may end after; `\nextpage` does so for any document | the heading stayed alone at the foot of the page; found in The Texish Book | yes, there |
| 2026-12-24 | Packages get repositories of their own and are fetched by the versions a document's `texish.hocon` names; the design is [packages.md](packages.md). `typefaces`, `base` and `document` stay with the engine, a document without a manifest uses the installed ones, and the installation still brings them all | the user's decision; the details are the design's | no |
| 2026-12-24 | `\textpath anchor:… {point}{text}` draws the outline of text as a shape of a picture, placed as `\at` places the text, and `\textoutline` gives the steps of that outline as maps of `kind`, `from`, `controls` and `to`, the points being values `\line` and `\circle` take | the cover of The Texish Book had to have its letter read out of the font by a script | new |
| 2026-12-24 | The curves of a font with a `glyf` table are given with their one control point, though Cairo hands them over with two; any other font's keep two | the points are then those its designer placed. Cairo leaves out a point in the middle of a straight line, and does not say which points on a curve the font leaves to be understood | new |
| 2026-12-24 | The outline of a face made bold is that of the heavier glyph, its points moved outward; a glyph that is an image, as an emoji is, has none and is an error in both commands | a clip or a stroke must follow the letter that `\at` shows, and nothing drawn would hide the mistake | new |
| 2026-12-24 | `\boxparts name` gives how a kept box was set, as maps a document can loop over. Places are from the reference point of the named box, `y` upward as in a picture, for parts at any depth | a picture can draw a paragraph as texish set it with no sums of its own | new |
| 2026-12-24 | Set space keeps the glue it was and the parameter it came from, and a box that was stretched or shrunk keeps its glue ratio and what did not fit | they were lost when a list was set, and cannot be worked out afterwards; the boxes of TeX keep the glue and its ratio too | no |
| 2026-12-24 | Each time `--view` typesets the document it does so in a thread of its own, which owns the fonts and Cairo's objects and draws the pages; only finished images go to the window | the window never waits, a save while typesetting ends that one, and nothing of Cairo's is shared between threads | no |
| 2026-12-24 | `--view` reads the size, time and identity of the files a document used every 100 ms, and a change counts after two equal readings, in place of `fs.watch` | `fs.watch` needs files that exist, and takes its first reading late, so that a save soon after is missed; and a file is not read half written | no |
| 2026-12-24 | A mistake is told below the page and takes its room from it, never more than half; what does not fit is cut off with `…` | the page stays in sight, not covered | no |
| 2026-12-24 | An image of a page has at most 40 million pixels, which holds back the largest sizes, and 256 MB of images are kept; pages near the one read are drawn ahead only where they fit in that | a page so large takes 160 MB; turning to the next page and back is then at once | no |
| 2026-12-24 | `--view` refuses `-r`, `--write-labels`, `-o`, `-t` and standard input | it writes nothing, draws at the screen's density, and must be able to read the document again | no |
| 2026-12-24 | The window shows each pixel of a page's image on one of the screen's. Until a page is drawn at a new size its last image stands for it, stretched where all of the page is seen and otherwise as it is, about the same middle; after a save it is the page as it was | text is sharp at every density, and nothing flickers | no |
| 2026-12-24 | The wheel turns one page a flick: after it has turned a page, or come to the end of one, it turns none until it stops for 150 ms, goes the other way, or speeds up after 250 ms | a trackpad glides on for a second after the fingers have left it | no |
| 2026-12-24 | The page lies on a mid grey, without a frame | white paper stands out from it in a light theme and in a dark one, and no pixel of the page is covered | no |
| 2026-12-24 | A tap on a link in the document goes to its place; one that leads out of it does nothing | the places are had from the drawn boxes, as for a PDF; opening a browser is a step of its own | no |
| 2026-12-24 | A clear or half-clear page is shown on white paper | as other readers show such a PDF | no |
| 2026-12-24 | The opacity of `\color[…]` and its like, and the second factor of `\scalebox`, may be worked out by a command or a variable | only a number written out was heard, and anything else passed over in silence; found in the cover of The Texish Book | yes, where such a value stood |
| 2026-12-24 | Kerning is settled pair by pair: a combining mark, a letter written from right to left and one of an Indic script are not kerned with their neighbours, and the rest of the word is | one accent could turn off the kerning of a whole word | yes, for such words |
| 2026-12-24 | A malformed `GPOS` table counts as none, so that the kerning of a `kern` table is used where there is one | a fault in one table is no reason to lose what another says | only with broken fonts |
| 2026-12-24 | Two characters that both come from one fallback font are kerned across a place to hyphenate too | they are where the word has no such place | slightly |
| 2026-12-24 | An item of `\seq` or `\map` is evaluated as an argument is: `\seq{1 \calc{2 + 3} 3}` holds 5. A command in an item has its braces straight after it, as white space parts the items, and a conditional is one item up to its `\fi` | commands were left out and their arguments kept as text, in silence; `\append`, `\put` and `\mapset` did evaluate theirs | yes, where an item is a command |
| 2026-12-24 | Whatever reads a number or a length takes a text that writes one, with blanks around it or not, so a macro and a conditional work wherever a variable does. The value itself stays the text it was | a conditional gives the text of its branch, `0.55pt`, which was read as 0: the line vanished. `\set v {\a}` keeps being a text, as the earlier tests have it | yes, where it was 0 or an error |
| 2026-12-24 | An argument or an option that has to be a number, a length or a point and is none is an error that names the command and the text: `\linewidth expects a dimension, not 'wide'` | it was 0 or was passed over, with nothing said | yes |
| 2026-12-24 | The numbers of a shape may come several at a time, from a macro or a conditional that writes them, `\polyline{\pts}`, or from a sequence of two numbers, which is a point as its name in parentheses is | such text was read as one 0 | yes, where it was 0 |
| 2026-12-24 | `\connecttotal` of the package `er` draws its two lines `erdoublesep` from the axis | the package named the variable without its backslash, which was read as 0, so the two lines were one | yes |
| 2026-12-24 | `\addvspace` counts the space already above it, so where two blocks meet the larger of their spaces is left, as with LaTeX's; it was added to that space | a quotation, a list and the end of an item each bring their space, and two of them together left a hole | yes, where two such spaces meet: after a list inside a list, 4pt between items for 8pt |
| 2026-12-24 | `quote` and `quotation` have 8pt above and below (`quotetopsep`), nine tenths of the size and leading of the text (`\quotestyle`), margins of 20 and 40pt (`quoteindent`, `quotationindent`) added to those around them, a flush first paragraph and later ones indented as the text's are; a list in a quotation is set in from its margin | a quotation on the page ran into the text; found in a book. A part of the size suits a document that is not of 10pt, where `\small` would not | yes |
| 2026-12-24 | The list of works of `bibliography` is set ragged right, its annotations too; `\set bibjustified {1}` has it justified | an address has few places to break, and the line before it was stretched wide | yes |
| 2026-12-24 | Text in another face in a field of a BibTeX entry keeps it (`\emph`, `\textbf`, `{\em …}` and the rest of LaTeX's, and texish's own), between marks as a formula is; names stay plain, for sorting and for "et al.". `\emshape` is new: italic, or upright in sloped text | such commands were dropped, and an emphasized word in an annotation was upright | yes, where a field has such a command |
| 2026-12-24 | A parameter declared `name=`, or `[name=default]` in place of `[name:default]`, takes the value of its argument, evaluated once at the call as `\set` would; the others stand for the argument as written, as before. The `=` was only ever part of a name that no body could use | a macro that changes a variable its argument names saw the change, and could not call itself with values worked out; a colon gives text and an equals sign a value | new |
| 2026-12-24 | Such a value is a variable of the call's own, in no group, kept until the pass over the document ends | a macro that the body defines may name the parameter after the call, and every command that takes a variable takes it | new |
| 2026-12-24 | The default of an optional parameter keeps its spaces, commands and groups | only its words were kept, run together, and commands in it were dropped in silence | yes, for such defaults |
| 2026-12-24 | The width of a box or an image may be any variable that is a length, or a part of it, `0.5\w` | only `\linewidth` and `\textwidth` were known | message |
| 2026-12-24 | Random numbers come from one generator that begins at the seed 0 in every pass, and again at `\randomseed{n}`: `\randomint{low}{high}` with both ends, `\randomreal{low}{high}` without the upper, `\randomitem{items}` and `\shuffle{items}`. It is avin's `Random`, whose numbers its specification fixes for a seed | a document must come out the same on every machine and in every pass; both numbers take their range, so they stand in `\calc` as they are | new |
| 2026-12-24 | `\rgb{red}{green}{blue}` takes channels from 0 to 1, held to that range | as the lightness of `\oklch` and the opacity of `\color` are | new |
| 2026-12-24 | `\mixcolor{first}{second}{share}` gives the colour that has so much of the second, from 0 to 1, going through Oklab and counting each colour by its opacity | equal steps look equal, and on the way to `transparent` a colour only fades. Halfway from black to white is therefore #636363 and not #808080 | new |
| 2026-12-24 | `\newenvironment` and `\newrawenvironment` are an error where the environment exists, and `\renewenvironment` and `\renewrawenvironment` replace one, and are an error where there is none. The same definition again is allowed | one was replaced in silence; a package may be read twice | yes: a document that replaced an environment says `\renewenvironment` |
| 2026-12-24 | To define an environment that is built in and cannot give way (`tabular`, `code`, `verbatim`, `align*`) is an error. `equation`, `align`, `gather` and those of formulas may still be defined, by either command | the definition had no effect, and nothing said so | message |
| 2026-12-24 | In a `\path` every shape is a part of the path, as in a `\clip`, and is painted with it. An `\arc`, an `\arcn` and an open `\spline` go on from an open subpath by a straight line, as in PostScript; any other shape is a subpath of its own, and so is an arc after `\close` or after such a shape. In a bare `\clip` an arc that follows no segment is still a shape, so two of them are not joined | a shape in a path began a new one, and the segments before it were lost with nothing said. Asked for by a mathematics book | yes, where a path has a shape in it: it was painted by itself |
| 2026-12-24 | `\arrow`, `\arrowhead` and `\path arrow:` are errors in a `\path`, and `\clip` in a `\path` or another `\clip` | each needs a path of its own, and the one being built was dropped in silence | message |
| 2026-12-24 | `\rmoveto`, `\rlineto`, `\rcurveto` and `\rquadto` are measured from the end of the path in the coordinates in force, every point of a curve from its beginning. A path cannot begin with one. A `++` in their offsets counts from the end of the path too | PostScript's rules and its names, which stand beside `\lineto` | new |
| 2026-12-24 | In a path the current point, which `++` is measured from, stays where the path is when the coordinates change, after a `\group`, and after `\close` | `\lineto{++(5,0)}` and `\rlineto{5 0}` are then the same | yes, for a `++` there |
| 2026-12-24 | The head of a path takes its direction from where the path is, not from the last point that was read; an arrow and a head leave the current point at the end of the line | with points in parentheses a straight path had no head and a curve's head could point wrong, and a `++` after an arrow counted from a corner of its head | yes, there |
| 2026-12-24 | `\quadto` and `\rquadto` are drawn as the cubic curve that is the same | Cairo and PDF have no other | new |
| 2026-12-24 | `\rect radius:` takes one radius, or four in braces from the top left clockwise, each held to half the shorter side | the order of CSS; a radius too large gives a capsule and not an error | new |
| 2026-12-24 | `\spline` is a centripetal Catmull-Rom curve that does not bend at its ends. `tension:` goes from 0, round, to 1, straight lines | compared with uniform and chordal Catmull-Rom and with Hobby's method on nine sets of points: with uneven spacing the uniform one makes cusps and Hobby's swings out far, by 21 where data jump by 45 and by 102 past one pair of close points, against 5 for this one. Hobby's is rounder through the corners of a square, which is what `\circle` and `\arc` are for | new |
| 2026-12-24 | `\spline monotone:true` keeps the curve between each two points, across and up | any curve that is smooth and free swings out at a jump, by about a tenth of it here. It is not the usual setting, since it flattens a curve at its highest sample and depends on how a figure is turned | new |
| 2026-12-24 | A sequence among the numbers a shape takes stands for all the points and numbers in it | it counted as one 0; points that a document works out can then be drawn by `\polyline`, `\polygon` and `\spline` | yes, there |
| 2026-12-24 | No package defines a command by the name of a built-in one. The `map` package draws its map with `\drawmap{…}` and an area name with `\maplabel`, which were `\map` and `\label`; `automaton` bends a transition with `\curvedtrans`, which was `\arc`; the reference lines of `plot` are `\yline{y}` and `\xline{x}`, which were `\hline` and `\vline` | after such a package keyed maps, labels, arcs or the rules of tables were gone from the whole document, and packages that use them failed | yes: such a document takes the new names |
| 2026-12-24 | `\hatch{lines}`, `\hatch{cross}` and `\hatch{dots}` set the fill of the shapes after them, as `\fill` does, with `angle:`, `spacing:`, `width:`, `color:` and `background:`. With no options they are at 45 degrees, 4 apart and 0.4 wide, dots 1 across, in the colour of the text on a clear background | a command of its own leaves `\fill{…}` one colour, and the usual settings print well in black | new |
| 2026-12-24 | A hatching is drawn as lines clipped to the shape, and dots as dashes of no length with round ends, not as a tile that is repeated | tiles show seams at any angle but a few, and some printers draw them as images | new |
| 2026-12-24 | The marks of a hatching are measured from the origin of the coordinates in force, and turn and grow with them | shapes side by side in the same coordinates then have marks that meet; after a `\translate` between them they need not | new |
| 2026-12-24 | `\opacity` holds for a hatching as a whole, marks and background taken together | otherwise the background would show through the marks | new |
| 2026-12-24 | Marks closer together than a tenth of a point in a PDF, or a pixel on an image, are an even tint that covers as much; lines as wide as their spacing are their colour throughout | no printer or screen shows them apart, and a small enough spacing would take for ever | new |
| 2026-12-24 | `spacing:` and `width:` of zero or less, and an option that is misspelt, are errors of `\hatch` | they would mean nothing, and nothing would say so | new |
| 2026-12-24 | `\lineargradient from:… to:… {…}` and `\radialgradient center:… radius:… focus:… {…}` are in the coordinates in force and not fitted to each shape | the engine could draw them and no command reached them; one gradient can go across several shapes | new |
| 2026-12-24 | The colours of a gradient are parted by spaces, each with its place from 0 to 1 after it or not: `{navy skyblue 0.7 white}`. A code of six digits is a colour | those with none are spread evenly, as in CSS | new |
| 2026-12-24 | A gradient to `transparent` fades the colour next to it | `transparent` is a clear black, and a PDF would go through grey on the way | new |

# railroad

The package `railroad` draws railroad diagrams, also called syntax diagrams, from a grammar.

```text
\use{railroad}
```

## Example

```texish
\use{railroad}

\railroad {
  statement ::= "if" "(" condition ")" statement ("else" statement)?
              | "{" statement* "}"
  arguments ::= expression ("," expression)*
}
```

Two diagrams stand one under the other, each below the name of its rule. Whoever follows the rails from left to right reads
one sentence of the rule. A way that goes off below is another choice. A rail that goes back above lets a thing come again,
with what it has on it in between: here the comma between two expressions.

## \railroad

```text
\railroad width:0 scale:1 links:off {grammar}
```

Draws a diagram for each rule of the grammar. It ends the paragraph before it, and sets its diagrams with space above and
below.

| Option | What it is | Default |
|---|---|---|
| `width:` | the width that rules are broken for, in points | the width of the line |
| `scale:` | the size of the whole, type and all | `1` |
| `links:` | `on` makes each name a link to the diagram of its rule, in this `\railroad` or in any other with `links:on` | `off` |

With `links:on`, `\hyperlink{railroad.statement}{…}` in the text leads to the diagram of `statement`.

### The grammar

It is written as the World Wide Web Consortium writes the grammars of its standards. It is read as it stands: `$`, `%`, `#`
and `\` are characters like any others.

| Written | What it is |
|---|---|
| `name ::= …` | a rule; a name has letters, digits, `_`, `-` and `.` |
| `a b` | one after the other |
| `a \| b` | one of them |
| `( … )` | a group |
| `a?` | a, or nothing |
| `a*` | any number of a, or none |
| `a+` | one a or more |
| `"if"`, `'"'` | the text itself, a terminal, on one line |
| `#x7B` | a character by its number |
| `[a-z]`, `[^"]` | one character of a class, or one that is not in it |
| `a - b` | what a is and b is not |
| `/* … */` | a comment |

A brace in quotation marks has to have its partner in the grammar, since braces end the argument of `\railroad`. Where they
are not in pairs, write `#x7B` for `{` and `#x7D` for `}`.

```texish
\railroad {
  number     ::= "-"? digit+ ("." digit+)?
  digit      ::= [0-9]
  string     ::= '"' [^"]* '"'
  list       ::= "[" (value ("," value)*)? "]"
}
```

Names are in the typeface of the text, terminals in a bold typewriter, and classes of characters in a plain one.

In `expression ("," expression)*` the diagram has `expression` once, with the comma on the rail that goes back. It is the same
for `a a*`. A choice of more than ten boxes is set in columns.

### Long rules and tall diagrams

A rule too long for its line is broken into rows of like widths. It is not broken before a closing bracket, a comma or a
semicolon, nor after an opening bracket, if there is another way. A tall diagram may go on in the next page, where only
rails are cut.

## Settings

Set a number or a color with `\set`, a length in `em` or a style with `\def`, after `\use{railroad}`.

| Name | What it is | Default |
|---|---|---|
| `railroadcolor` | the ink of rails and borders | `drawingcolor` |
| `railroadrule` | the thickness of their lines | `drawingrule` |
| `railroadfill` | the area of a name | `drawingfill` |
| `railroadterminalfill` | the area of a terminal; `auto` is `railroadfill`, nearer to the ink | `auto` |
| `railroadclassfill` | the area of a class of characters; `auto` is nearer still | `auto` |
| `railroadnamestyle` | style of the names in the boxes | `drawinglabelstyle` |
| `railroadterminalstyle` | style of the terminals | `drawinglabelstyle`, bold typewriter |
| `railroadclassstyle` | style of the classes of characters | `drawinglabelstyle`, typewriter |
| `railroadtitlestyle` | style of the name of a rule over its diagram | the typeface of headings, bold |
| `railroadboxheight` | how high a box is | `1.9em` |
| `railroadpad` | from the words to the left and right ends of their box | `0.7em` |
| `railroadgap` | the rail from one thing to the next | `1em` |
| `railroadrowgap` | between things one under another | `0.7em` |
| `railroadradius` | the radius of the bends of the rails | `0.6em` |
| `railroadcolumn` | a choice of more boxes than this is set in columns | `10` |
| `railroadheadsize` | the size of the arrowheads where a rule begins and ends | `0.6em` |
| `railroadtitlesep` | from the name of a rule to its diagram | `0.4em` |
| `railroadabove`, `railroadbelow` | the space above and below all diagrams of a `\railroad` | `8pt plus 2pt minus 2pt` |
| `railroadbetween` | the space between the diagrams of two rules | `1.6em plus 0.3em minus 0.2em` |

## Messages

A message about the grammar gives the line and the column of the mistake in it.

A group that is not closed:

```texish error
\railroad {
  call ::= name "(" (name ("," name)* ")"
}
```

```text
\railroad: in the rule 'call', the parenthesis that opens here is not closed (line 2, column 21):
```

A sign that means nothing in a grammar, most often a terminal without its quotation marks:

```texish error
\railroad {
  line ::= statement ;
}
```

```text
\railroad: in the rule 'line', ';' has no meaning in a grammar; what stands in the text itself is written in quotation marks (line 2, column 22):
```

A box that is wider than the line cannot be broken. Use `scale:`, or shorten its text:

```texish error
\railroad width:80 {
  greeting ::= "good morning to everybody"
}
```

```text
\railroad: the diagram of 'greeting' is 158pt wide, wider than the line of 80pt, and has nothing in it that can be broken (line 1, column 1):
```

## What it does not do

It does not check the grammar: a name for which there is no rule is drawn like any other, and nothing is said of a rule that
no other uses. It reads no other notation, such as `=` or `:` in place of `::=`, or `[ … ]` for what may be left out.

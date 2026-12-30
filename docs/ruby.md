# Readings over characters

`\ruby{characters}{reading}` sets small type over characters of the text: the furigana of Japanese, the pinyin of Chinese,
or a gloss over a word of any script.

| Written | Set |
|---|---|
| `\ruby{漢}{かん}` | a reading over one character |
| `\ruby{今日}{きょう}` | one reading over several characters, spread over them. No line ends inside |
| `\ruby{漢字}{かん\|じ}` | a reading for each character, parted by bars. A line may end between two characters |
| `\ruby{東京\|都}{とうきょう\|と}` | the same, for parts that the bars in the characters make |
| `\ruby{食べ物}{た\|\|もの}` | an empty part: nothing is read for `べ`, which is text like that around it |
| `\ruby{中国}{Zhōngguó}`, `\ruby{中国}{zhōng\|guó}` | pinyin by the word or by the character |

`\rubystyle` is how the reading looks, over the type of the characters. It is `\fontsize{0.5em}`, half their size.
`\addto\rubystyle{\color{gray}}` adds to it, and `\renewcommand{\rubystyle}{\fontsize{0.33em}}` makes it a third.

If the parts are not as many as the characters there is a warning, and the whole reading is set over all of them.

## How it is set

The rules are those of W3C's *Requirements for Japanese Text Layout* 3.3 and *Simple Ruby*, which follow JIS X 4051, and for
letters those of *Requirements for Chinese Text Layout*.

- The square of the reading stands on that of the character, as the fonts give them, so all readings of a line are level.
  Words of letters stand a little higher, clear of the characters by the tail of a `g`.
- A shorter reading is spread over several characters, with half as much space at its ends as between its letters, and at
  the ends no more than one letter of it. Over one character it is in the middle. Letters of Latin are not spread.
- Characters are spread in the same way under a longer reading.
- Of a word with a reading for each character, each is over its own while all are short enough. If one is not, the word is
  set as if it had one reading. Where a line ends inside, each part is set by itself.
- A reading longer than its characters hangs over the kana beside it by one letter of it at most, and over the empty half of a
  mark; never over an ideograph, nor over the end of a line. Two of them over one kana keep a letter apart.
- Readings in letters stay at least a space between words apart.
- The reading is a part of its line's height. Where the distance between lines has room for it (from about 1.5 times the
  size of the type), it changes nothing. Else the lines are parted as they are for anything tall. The first line of a page or a
  box is as high as its reading.
- The text of a ruby is its characters. They are what is found in and copied from a PDF, what a value or a title holds, and
  what goes to the outline.

There is no vertical text and no bopomofo beside its characters.

In Scripture `\rb 哀|あい\rb*` and `\rb 話賄|gloss="はな:はなし"\rb*` are set by `\ruby`, the colons as bars.

# barcode

The package `barcode` makes codes for scanners and cameras: the bar code of a book, QR codes and Data Matrix codes.

```text
\use{barcode}
```

## Example

```texish
\use{barcode}

\isbn addon:90000 {978-1-4028-9462-6}
\qquad
\qrcode width:1in correction:high {https://example.com}
\qquad
\datamatrix {PARCEL-4471}
```

The first is the bar code for the back of a book, with its number over the bars, thirteen digits under them, and a small
code for the price at the right. The second is a QR code one inch wide that opens an address. The third is a small square
code with the text PARCEL-4471. All are black on white and stand in the line as words do.

## \isbn, \ean

```text
\isbn options {978-1-4028-9462-6}
\ean  options {4006381333931}
```

`\isbn` takes the number of a book as it is to be printed, with its hyphens, and sets it over the bars. The number begins
with 978 or 979. `\ean` makes the same code for any EAN-13 number, with no line over it.

The last digit is a check digit, worked out from the other twelve. Give only twelve, and it is added. If it is wrong there is
a warning, and the space stays empty, since a wrong code looks as good as a right one.

| Option | What it is | Default |
|---|---|---|
| `scale:` | the size; the standard has 0.8 to 2, and at 1 the bars are 31.4 mm wide | `isbnscale` |
| `height:` | the length of the bars alone, as `height:20mm` | that of the scale, 22.85 mm at 1 |
| `addon:` | five digits for the small code at the right, the price in the book trade: `90000` for none, `51995` for $19.95 | `isbnaddon` |
| `color:` | the bars and the digits | `isbncolor` |
| `fill:` | the ground; `none` for that of the page | `isbnfill` |

On a back cover the code is placed as any other box:

```text
\at anchor:below-right {(coverwidth - 36, 36)}{\isbn{978-1-4028-9462-6}}
```

## \qrcode, \datamatrix

```text
\qrcode     options {data}
\datamatrix options {data}
```

The data is read as it is written: an address may have `//` in it, and `%`, `~` and `#` stand for themselves. Only a command in it
is carried out, so `https://example.com/\folder` has what `\folder` gives. A backslash is written `\textbackslash{}`. Every code
is as small as its data allows. A Data Matrix takes less room than a QR code, and is what parcels and parts are marked
with.

| Option | What it is | Default |
|---|---|---|
| `correction:` | of `\qrcode` only: `low`, `medium`, `quartile` or `high`, for about 7, 15, 25 or 30 parts in 100 that may be dirty or torn | `qrcodecorrection` |
| `cell:` | the side of one of the little squares | `3pt` |
| `width:` | the width of the whole, with its margin, in place of `cell:` | |
| `quiet:` | the margin, in squares; a scanner needs 4 around a QR code and 1 around a Data Matrix | `4`, `1` |
| `color:` | the dark squares | `black` |
| `fill:` | the ground; `none` for that of the page | `white` |

```texish
\qrcode cell:2pt correction:low {WIFI:S=Station;T=WPA;P=signal-box;;}
\quad
\datamatrix cell:2pt color:navy {A-17/42}
```

## Colors

The codes are black on white whatever the color of the text. Scanners see in red light, and a camera sees lightness, so a
code needs a dark ink without red on a light ground. There is a warning for colors, sizes and margins that may not be read.

## Settings

Set them with `\set` after `\use{barcode}`, and the styles with `\def`.

| Name | What it is | Default |
|---|---|---|
| `isbnscale` | the `scale:` of `\isbn` and `\ean` | `1` |
| `isbnheight` | the length of the bars; `auto` is that of the scale | `auto` |
| `isbnaddon` | the `addon:` | empty |
| `isbncolor`, `isbnfill` | the bars, and the ground | `black`, `white` |
| `isbndigitstyle` | style of the digits | Noto Sans |
| `isbnlinestyle` | style of the line over the bars | `isbndigitstyle` |
| `qrcodecorrection` | the `correction:` of `\qrcode` | `quartile` |
| `qrcodecell`, `datamatrixcell` | the side of a square | `3pt` |
| `qrcodequiet` | the margin of a QR code, in squares | `4` |
| `datamatrixquiet` | the margin of a Data Matrix | `1` |
| `qrcodecolor`, `datamatrixcolor` | the dark squares | `black` |
| `qrcodefill`, `datamatrixfill` | the ground | `white` |

## Messages

A digit of the number is wrong. This is a warning, and the code is left out:

```texish error
\isbn{978-1-4028-9462-7}
```

```text
\isbn: the check digit of 978-1-4028-9462-7 is 7, and the other twelve digits make it 6; one of the thirteen is wrong, and the bar code is left out (line 1, column 1):
```

A number of ten digits, from before 2007:

```texish error
\isbn{0-19-852663-6}
```

```text
\isbn: 0-19-852663-6 has 10 digits, and a bar code needs 13; the number of 13 is 978, the first nine of these, and a new check digit, which may be left out (line 1, column 1):
```

An ink that a scanner does not see:

```texish error
\isbn color:red {978-1-4028-9462-6}
```

```text
\isbn: a scanner may not see red on white: in its red light they differ by 0 parts in 100, and it needs 40 (line 1, column 1):
```

A margin too narrow for a scanner:

```texish error
\qrcode quiet:1 {https://example.com}
```

```text
\qrcode: a margin of 1 is less than the 4 that a scanner needs; quiet: counts squares (line 1, column 1):
```

A command in the data that gives no text, as where a backslash was meant:

```texish error
\qrcode{WIFI:S=Harbor\;Office;;}
```

```text
\qrcode: \; gives no text; a backslash that is part of the text is written \textbackslash{} (line 1, column 1):
```

## What it does not do

It does not check the hyphens of an ISBN. Where they belong is in the papers of the agency that gave out the number. It
makes no other bar codes, such as UPC-A, Code 128 or Code 39, and puts no picture in the middle of a QR code. A Data Matrix
has 48 by 48 squares at the most.

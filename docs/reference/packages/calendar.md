# calendar

The package `calendar` draws the days of a month, or of a year.

```text
\use{calendar}
```

## Example

```texish
\use{calendar}

\calendar mark:{3 10 17 24} today:19 weekstart:monday {2027}{6}
```

It is June 2027, with its name and the names of the weekdays over the days. The first column is Monday. The four Thursdays
have a tint, the weekend has a paler one, and the 19th stands on a dark disc.

## \calendar

```text
\calendar options {year}{month}
```

The month is a number from 1 to 12.

| Option | What it is | Default |
|---|---|---|
| `mark:` | the days to tint: `mark:{3 10 17}` | none |
| `today:` | the one day that stands out, on a disc | none |
| `weekstart:` | the day that is in the first column | `calendarweekstart` |
| `weekend:` | the days that are set apart, `weekend:{friday saturday}`; `{}` for none | `calendarweekend` |
| `rows:` | for how many weeks there is room, so that months side by side are level at the foot | as many as the month has |
| `width:` | how wide the whole is; the type and the cells are made to fit | by the type of the text |
| `scale:` | the whole larger or smaller, its lines too | `1` |
| `compact:` | `on` sets the days close together and without lines | `off` |

The month in which a document is set, with its day on a disc:

```texish
\calendar compact:on today:{\the{today.day}} {\the{today.year}}{\the{today.month}}
```

Two months in one line, level at head and foot:

```texish
\calendar compact:on rows:6 {2027}{1} \quad \calendar compact:on rows:6 {2027}{2}
```

## \yearcalendar

```text
\yearcalendar options {year}
```

Sets twelve months under the number of the year. It is as wide as the line. A day is written as its month and its number:
`7-4` is the fourth of July.

It takes the options of `\calendar`, but for `rows:`. These are different:

| Option | What it is | Default |
|---|---|---|
| `columns:` | how many months stand side by side, from 1 to 12 | `3` |
| `mark:`, `today:` | days as month and number: `mark:{1-1 7-4 12-25}` | none |
| `width:` | how wide the whole is | the width of the line |
| `compact:` | `off` draws the lines around the days | `on` |

```texish
\yearcalendar columns:4 mark:{1-1 7-4 12-25} {2027}
```

## Another language

The names are settings. The names of the weekdays go from Sunday on, whatever day the week begins with:

```texish
\set calendarmonthnames {janvier février mars avril mai juin juillet août septembre octobre novembre décembre}
\set calendarweekdaynames {dim lun mar mer jeu ven sam}
\set calendarweekstart {monday}
\calendar{2027}{8}
```

The options `weekstart:` and `weekend:` take the English names in every language, with a capital or without.

## Settings

Set a word, a color or a list with `\set`, a length in `em` or a style with `\def`, after `\use{calendar}`.

| Name | What it is | Default |
|---|---|---|
| `calendarweekstart` | the first day of the week | `sunday` |
| `calendarweekend` | the days set apart | `saturday sunday` |
| `calendarmonthnames` | the names of the months | `January` to `December` |
| `calendarweekdaynames` | the names of the weekdays, from Sunday on | `Sun` to `Sat` |
| `calendarcellwidth`, `calendarcellheight` | the room of a day | `3.2em`, `2.7em` |
| `calendarcompactwidth`, `calendarcompactheight` | the same with `compact:on`, and in a year | `2.2em`, `1.6em` |
| `calendartitleheight` | the room of the name of the month | `2.1em` |
| `calendarheadheight` | the room of the names of the weekdays | `1.7em` |
| `calendarpad` | from a number to the lines at its right and above it | `0.55em` |
| `calendargap` | from month to month of a year | `2em` |
| `calendarrule` | the thickness of the lines | `0.4pt` |
| `calendarrulecolor` | the color of the lines | `drawingcolor` |
| `calendartitlefill`, `calendarheadfill` | the areas behind the names of the month and of the weekdays | `none` |
| `calendarweekendfill` | the columns of the weekend; `none` for no color | `drawingfill` |
| `calendarmarkfill` | the days of `mark:`; `auto` is a darker tint of the page | `auto` |
| `calendartodayfill` | the disc of `today:`; `auto` is the color of the text | `auto` |
| `calendaryearstyle` | style of the year over its months | the typeface of headings, 2em, bold |
| `calendartitlestyle` | style of the name of a month | the typeface of headings, 1.15em, bold |
| `calendarheadstyle` | style of the names of the weekdays | `drawinglabelstyle` |
| `calendardaystyle` | style of the numbers of the days | `drawingstyle` |
| `calendarweekendstyle` | style of those of the weekend, over that | empty |
| `calendartodaystyle` | style of the number on the disc, over that | the color of the page |

## Messages

A day that the month does not have:

```texish error
\calendar mark:{31}{2027}{6}
```

```text
\calendar: June 2027 has no day 31; it has 30 (line 1, column 1):
```

A day of a year without its month:

```texish error
\yearcalendar mark:{4}{2027}
```

```text
\yearcalendar: '4' is not a month and a day, as 7-4 is (line 1, column 1):
```

The first day of the week by a number, or by a name that is not English:

```texish error
\calendar weekstart:1 {2027}{6}
```

```text
\calendar: weekstart: there is no day '1'; there are sunday, monday, tuesday, wednesday, thursday, friday and saturday (line 1, column 1):
```

## What it does not do

It knows no holidays: name them with `mark:`. It writes nothing into the days but their numbers, and has no numbers of the
weeks. The days are those of the Gregorian calendar, however early the year.

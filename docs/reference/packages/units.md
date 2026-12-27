# units

The package `units` sets numbers and quantities with their units, in the same way in the text and in formulas.

```text
\use{units}
```

## Example

```texish
\use{units}

The cell gives \quantity{1.5}{V}, works at \quantity{-10..50}{°C}, and holds \quantity{1.6e4}{A s}.
Light goes \number{299792458} metres in a second, and what falls gains speed at \quantity{9.81}{m/s^2}.
```

It is printed as 1.5 V, −10 – 50 °C, 1.6 × 10⁴ A s, 299 792 458 and 9.81 m/s². The spaces between number and unit are thin,
and no line ends inside a quantity.

## \number

```text
\number{number}
```

Prints a number. It is written with a point, without spaces, and printed with the decimal mark of the language of the text:
4.5 in English, 4,5 in German. From five digits on it is parted into groups of three.

| Written | Printed | What it is |
|---|---|---|
| `12345.6` | 12 345.6 | |
| `-0.5`, `+3` | −0.5, +3 | a hyphen is a minus |
| `1.6e-19` | 1.6 × 10⁻¹⁹ | a power of ten; `e5` alone is 10⁵ |
| `5.0+-0.2` | 5.0 ± 0.2 | how far it may be off; `5.0±0.2` is the same |
| `1.234(5)` | 1.234(5) | the same, in units of the last digits |
| `10..20` | 10–20 | from one number to another |

A number that has both an error and a power of ten gets brackets, (5.0 ± 0.2) × 10³.

## \unit

```text
\unit{unit}
```

Prints a unit by itself. It is written with its own signs, such as `µ`, `Ω` and `°`. There is no list of the units that are
allowed: `kg`, `kWh` and `trains` all do.

| Written | Printed | What it is |
|---|---|---|
| `m/s^2` | m/s² | a line for "per", one at the most |
| `W/(m^2 K)` | W/(m² K) | brackets where more than one unit is under the line |
| `kW h` | kW h | a space between two units is a thin one |
| `N*m` | N·m | a star is a dot |
| `m s^-1` | m s⁻¹ | any power, after `^` |
| `1/K` | 1/K | one over a unit |

## \quantity

```text
\quantity{number}{unit}
```

Prints a number with its unit. Both are written as in `\number` and `\unit`. There is a thin space between them, but none
before the signs of an angle: `\quantity{45}{°}` is 45°. A number with an error gets brackets, (5.0 ± 0.2) V. The 1 of one
over a unit falls away: `\quantity{0.0039}{1/K}` is 0.0039/K.

Letters and figures are upright, in the typeface of the text, in a formula too:

```texish
The force is $F = m g = \quantity{70}{kg} \cdot \quantity{9.81}{m/s^2} = \quantity{687}{N}$.

{\set unitsdecimal {,} In a table of another country it is \quantity{9.81}{m/s^2}.}
```

## Settings

| Name | What it is | Default |
|---|---|---|
| `unitsstyle` | style of the letters and figures | `\upshape` |
| `unitsdecimal` | the decimal mark; `auto` is that of the language of the text | `auto` |
| `unitsgroupfrom` | how many digits a number has before it is parted into groups; `0` for never | `5` |
| `unitsgroupsep` | the space between two groups | `0.1667em` |
| `unitssep` | the space between a number and its unit, and between two units | `0.1667em` |
| `unitstimes` | the sign before a power of ten | `×` |
| `unitstimessep` | the space on each side of that sign, and of ± | `0.2222em` |

Set them with `\set` after `\use{units}`, and the style with `\def`.

## Messages

A comma. It could be a decimal mark or part the thousands, so neither is guessed. Write `1234.5`:

```texish error
\number{1,234.5}
```

```text
\number: '1,234.5' has a comma; a number is written with a point, and printed with the decimal mark of the language (line 1, column 1):
```

What is no number, here because the unit stands in the wrong place:

```texish error
\quantity{25 °C}{}
```

```text
\quantity: '25 °C' is no number; there are 12345.6, -0.5, 1.6e-19, 5.0+-0.2, 1.234(5) and 10..20 (line 1, column 1):
```

A power without `^`:

```texish error
\unit{m2}
```

```text
\unit: the unit 'm2' cannot be read; a power stands after ^, m^2 (line 1, column 1):
```

Two lines for "per". Write `kg/(m s^2)`:

```texish error
\unit{kg/m/s^2}
```

```text
\unit: the unit 'kg/m/s^2' cannot be read; it has two lines for “per”; write m/s^2, or kg/(m s^2) (line 1, column 1):
```

## What it does not do

It does not convert units, and does not check them: `\unit{metrs}` is printed as it is. It has no names for units, such as a
command for the ohm; write the sign `Ω` itself. Columns of numbers that stand by their decimal points are the column type `S`
of a table.

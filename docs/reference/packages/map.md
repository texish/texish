# map

The package `map` draws maps of a part of the earth, by longitude and latitude.

```text
\use{map}
```

## Example

```texish
\use{map}

\drawmap west:18.2 south:-34.4 east:18.9 north:-33.8 width:260 {
  \land{cape.geojson}
  \graticule step:0.2
  \place {18.42 -33.92}{Cape Town}
  \place side:right halo:{\mapseafill} {18.43 -34.19}{Simon's Town}
  \route line:dashed {18.42 -33.92  18.46 -34.1  18.43 -34.19}
  \mapwater {18.7 -34.25}{False Bay}
  \scalebar  \northarrow  \neatline
}
```

The land of the file `cape.geojson` is laid out in a warm cream with its coast, on a pale blue sea. Thin lines of longitude
and latitude cross it. Two towns have a dot and a name, a dashed line joins them, and the name of the bay is in italics.
There are a scale bar, an arrow to the north and a frame.

## \drawmap

```text
\drawmap west: south: east: north: options {…}
```

Draws a map of the window between two longitudes and two latitudes, in degrees. They are below zero west of Greenwich and
south of the equator. All four are needed. The commands below exist only in the braces, and whatever a `\picture` has may
stand there too.

| Option | What it is | Default |
|---|---|---|
| `width:`, `height:` | the size of the map, in points; one follows from the other | as wide as the text, and no higher than `mapheight` |
| `scale:` | the size of the whole, type and all; with `width:` or `height:`, that of the type alone | `1` |

A **place** is always one argument, `{longitude latitude}`: `{18.42 -33.92}`. A line or an area is a list of places, one
after the other.

What is written first lies underneath. So land comes first, then lakes, rivers and borders, then names, and the frame last.

## Land and water from a file

```text
\land    options {file}
\lakes   options {file}
\rivers  options {file}
\borders options {file}
```

Each draws a file of GeoJSON, the format in which maps are given on the web. Natural Earth (naturalearthdata.com) has the
whole earth in three scales, free for every use. A file is looked for beside the document. In a [project](../projects.md#naming-files) its name is a path from the root. It may have far more than the map
shows: what is outside the window is cut off, and what is finer than a printer can show is left out.

| Command | What it draws | Options |
|---|---|---|
| `\land` | areas in the color of land, and the coast that they end at | `fill:` `color:` `rule:` `only:` `by:` |
| `\lakes` | areas in the color of water, and their shores | `fill:` `color:` `rule:` `only:` `by:` |
| `\rivers` | lines | `color:` `rule:` `line:` `only:` `by:` |
| `\borders` | lines, and where areas end, `dashed` | `color:` `rule:` `line:` `only:` `by:` |

`fill:` is the color of an area, `color:` and `rule:` are those of a line, and `line:` is `solid`, `dashed` or `dotted`.

A file often has many features, such as every country of the earth. `only:` draws one by its name, or several as a list, and
leaves out the rest:

```text
\land only:{France} {countries.geojson}
\land fill:khaki only:{\seq{Belgium {United Kingdom}}} {countries.geojson}
\rivers only:{Rhein} by:{name_de} {rivers.geojson}
```

The name is the property `name` of a feature. `by:` says another one, for a name in another language, a code, or anything else
that the file says of its features and that is a text or a number; `id` is there too. Capital and small letters make no difference,
in the property or in what it is.

## Places, lines and areas

### \place, \marker

```text
\place side:auto halo:color {18.42 -33.92}{Cape Town}
\marker color:navy {18.42 -33.92}
```

`\place` draws a dot and its name. `side:` is the side of the dot that the name is on: `above`, `below`, `left` or `right`.
Without it the name is at the right, or at the left where it would run off the map. `\marker` is a dot alone.

### \maplabel, \mapwater

```text
\maplabel anchor:center halo:color {18.6 -33.9}{Cape}
\mapwater anchor:center halo:color {18.7 -34.25}{False Bay}
```

Words without a dot. The middle of the words is on the place, or that part of them which `anchor:` names, such as `left`,
`above` or `below-right`. `\mapwater` is for the names of waters, in italics.

Names have a thin halo that keeps them clear of the lines below them. It has the color of land, and for `\mapwater` that of
the sea. `halo:{\mapseafill}` is for a place whose name is out at sea, and `halo:off` takes the halo away.

### \route, \region

```text
\route color:brown line:dashed rule:1pt {18.42 -33.92  18.46 -34.1  18.43 -34.19}
\region fill:khaki {18.4 -33.95  18.44 -33.95  18.46 -34.0  18.4 -34.05}
```

`\route` is a line: a road, a journey, a border. `\region` is an area. Without `fill:` it is land; with a color it is laid
over the map so that what is under it is seen.

## What goes around a map

```text
\graticule step:0.5
\scalebar km:10 at:(14,14)
\northarrow at:(250,200)
\neatline
```

`\graticule` draws the lines of longitude and latitude, `step:` degrees apart. `\scalebar` shows how long so many kilometers
are at the middle of the map. Both choose a round number where none is given. `\northarrow` is an arrow to the north, and
`\neatline` the frame. `at:` is a point of the picture, in points from the lower left corner of the map.

## Drawing on a map

`\mapx{longitude}` and `\mapy{latitude}` are where a place is in the picture:

```texish
\drawmap west:18.2 south:-34.4 east:18.9 north:-33.8 width:200 {
  \region {18.44 -33.8  18.9 -33.8  18.9 -34.09  18.75 -34.08  18.48 -34.1  18.43 -34.19  18.47 -34.36
           18.40 -34.3  18.35 -34.14  18.31 -34.05  18.38 -33.92  18.48 -33.88}
  \stroke{navy}
  \circle{{\mapx{18.42}} {\mapy{-33.92}} 14}
  \neatline
}
```

`\readgeojson west: south: east: north: width: {file}` gives what is in a file as numbers, a map with the keys `areas`,
`edges`, `lines` and `points`, for a drawing of your own. It takes `only:` and `by:` too.

## The projection

It is Web Mercator, that of the maps on the web. North is up. `x` goes by the longitude alone and `y` by the latitude alone:

```text
x = (rad(lon) - rad(west)) * s
y = (m(lat) - m(south)) * s        m(lat) = ln(tan(pi/4 + rad(lat)/2))
```

## Settings

Set them with `\set` after `\use{map}`; a length in `em` and a style with `\def`. The colors are those of a printed atlas, on a
dark page too, since a map has a ground of its own.

| Name | What it is | Default |
|---|---|---|
| `mapwidth` | the width of a map that is given none | the width of the text |
| `mapheight` | the height that such a map does not go beyond, in points | `480` |
| `mapsea` | `on` or `off`: whether the whole map is laid out in the color of the sea first | `on` |
| `mapdotsize` | the diameter of the dot of a place | `0.3em` |
| `maplabelsep` | from a dot to its name | `0.3em` |
| `mapseafill` | sea and lakes | `#d3e4f0` |
| `maplandfill` | land, and a `\region` given no color | `#f5f1e6` |
| `mapcoastcolor`, `mapcoastrule` | coasts | `#59564d`, `0.6pt` |
| `maprivercolor`, `mapriverrule` | rivers and the shores of lakes | `#6f97bd`, `0.5pt` |
| `mapbordercolor`, `mapborderrule` | borders; the color is that of the graticule too | `#b7a99a`, `0.5pt` |
| `mapgraticulerule` | the thickness of the graticule | `0.3pt` |
| `maproutecolor`, `maprouterule` | a `\route` | `#a03323`, `1.4pt` |
| `mapmarkercolor` | the dot of a `\place` and a `\marker` | `#a03323` |
| `mapregionopacity` | how much a `\region` with a color covers, from 0 to 1 | `0.45` |
| `mapframerule` | the thickness of the `\neatline` | `0.5pt` |
| `mapfurniturecolor` | the words, the frame, the scale bar and the arrow | `#2b2b2b` |
| `mapfurniturerule` | the thickness of the arrow and the scale bar | `drawingrule` |
| `maphalocolor` | the halo of `\place` and `\maplabel` | `maplandfill`; with `mapsea` off, the color of the page until land is painted |
| `mapwaterhalocolor` | the halo of `\mapwater` | `mapseafill`; with `mapsea` off, the color of the page until a lake is painted |
| `maplabelstyle` | style of `\place` and `\maplabel` | `drawinglabelstyle` |
| `mapwaterstyle` | style of `\mapwater` | `maplabelstyle`, italic |
| `mapfurniturestyle` | style of the scale bar and the arrow | `0.75em` |

## Messages

An end of the window is missing:

```texish error
\drawmap west:18.2 south:-34.4 east:18.9 {\neatline}
```

```text
\drawmap: there is no north:, and the window needs all four, as in west:18.2 south:-34.4 east:18.9 north:-33.8 (line 1, column 1):
```

A place is not on the map. Most often the latitude was written first, or a minus is missing:

```texish error
\drawmap west:18.2 south:-34.4 east:18.9 north:-33.8 width:200 {
  \place {18.42 33.92}{Cape Town}
}
```

```text
\place: 'Cape Town' is outside the map (line 2, column 3):
```

A file has nothing in the window:

```texish error
\drawmap west:2 south:48 east:3 north:49 width:200 {\land{cape.geojson}}
```

```text
\land: cape.geojson has nothing in the map (line 1, column 53):
```

No feature has the name that is asked for:

```texish error
\drawmap west:0 south:0 east:3 north:3 width:200 {\land only:{Westlnd} {islands.geojson}}
```

```text
\readgeojson: islands.geojson: it has no feature whose name is 'Westlnd'; did you mean 'Westland'? (line 1, column 51):
```

If the name is another property of a feature, the message says which, for `by:`.

## What it does not do

It fetches nothing, and has no land of its own: a map without a file or a `\region` is all sea. It has no other projection,
and does not move names that lie on each other. A window cannot go across the 180th meridian.

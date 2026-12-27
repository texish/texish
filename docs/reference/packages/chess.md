# chess

The package `chess` prints the moves of games, and draws positions.

```text
\use{chess}
```

## Example

```texish
\use{chess}

\newgame
\moves{1.e4 e5 2.Nf3 Nc6 3.Bb5 a6}

\board mark:{b5 a6}
```

The moves are printed in bold, with a small bishop and knights in place of the letters. The board below them shows the
position after the third move, with the squares b5 and a6 tinted. The moves are played as well as printed, so the board
cannot disagree with them.

## Setting up a game

```text
\newgame
\position{4k3/8/8/8/8/8/4P3/4K3 w - - 0 40}
\positiontext
```

`\newgame` sets up the men for a game. Write it before the first `\moves`. `\position` begins from any other position,
written in the notation FEN. Its last number is that of the next move; without it the first number that is written counts.
`\positiontext` prints the position of the game in FEN: where the men stand, and whose move it is, `w` or `b`.

## \moves

```text
\moves show:on {1.e4 e5 2.Nf3}
```

Plays moves and prints them. `show:off` only plays them. The moves are written as a book prints them, `1.e4 e5 2.Nf3` or
`1. e4 e5 2. Nf3`, with the letters K, Q, R, B and N, or without numbers. They may stand in several `\moves` with text
between them. What is printed is numbered from the position. A result, `1-0`, `0-1` or `1/2-1/2`, signs like `±`, and `e.p.`
are printed as they are.

| Written | What it is |
|---|---|
| `Nf3` | a knight goes to f3 |
| `Nbd2`, `R1e2` | where two could go there, the file or the rank it comes from |
| `Bxf6` | with `x`, it takes something |
| `O-O`, `O-O-O` | castling, short and long |
| `e8=Q` | a pawn becomes a queen |
| `+`, `#` | check, and mate |
| `16...Qxd7` | a move of Black by itself |

## \variation

```text
\variation{16.Rd3}
```

Prints moves and leaves the game as it is. It begins where its number says. After 16.Qb8+ has been played,
`\variation{16.Rd3}` is a move in its place, and `\variation{15...Qxd7}` one a move before. Without a number it begins at the
position of the game.

```texish
\newgame
\moves{1.e4 e5 2.Nf3 Nc6 3.Bc4 Bc5}
Black could also play \variation{3...Nf6 4.Ng5 d5}. \moves{4.c3 Nf6}
```

## \board

```text
\board options
```

Draws the position of the game.

| Option | What it is | Default |
|---|---|---|
| `position:` | another position in FEN, which leaves the game as it is | that of the game |
| `mark:` | squares to tint: `mark:{e4 d5}` | none |
| `view:` | `white` or `black`: from whose side the board is seen | `chessview` |
| `labels:` | `off` leaves out the letters and numbers at the edge | `chesslabels` |
| `scale:` | the whole larger or smaller | `1` |

```texish
\board scale:0.7 position:{4k3/8/8/8/8/8/4P3/4K3 w - - 0 1}
\quad
\board scale:0.7 view:black labels:off position:{4k3/8/8/8/8/8/4P3/4K3 w - - 0 1}
```

## Settings

Set a word, a number or a color with `\set`, a length in `em` or a style with `\def`, after `\use{chess}`.

| Name | What it is | Default |
|---|---|---|
| `chesssquaresize` | the side of a square | `1.75em` |
| `chessfont` | the typeface that the men are drawn from | `chess` |
| `chesspiecescale` | the size of the men, in squares | `1.1` |
| `chesspiececolor` | the ink of the men | `black` |
| `chesswhitefill` | what White's are filled with | `white` |
| `chesslightfill` | the light squares; `auto` is the page, or nearly white on a dark one | `auto` |
| `chessdarkfill` | the dark squares; `auto` is a light gray | `auto` |
| `chessmarkfill` | the squares of `mark:`; `auto` is a darker gray | `auto` |
| `chessrule` | the thickness of the line around the board | `0.5pt` |
| `chessrulecolor` | its color | `drawingcolor` |
| `chessview` | whose side a board is seen from: `white` or `black` | `white` |
| `chesslabels` | `on` or `off`: the letters and numbers at the edge | `on` |
| `chesslabelsep` | from the line to them | `0.35em` |
| `chessfigurines` | the men in printed moves: `outline`, for both sides; `sides`, with Black's solid; or `letters`, as they are written | `outline` |
| `chesslabelstyle` | style of the letters and numbers at the edge | `drawingstyle`, 0.75em |
| `chessmovestyle` | style of the moves of the game | `\bfseries` |
| `chessvariationstyle` | style of those of a variation | empty |
| `chessfigurinestyle` | style of the men in both, over that | `chessfont`, 0.95em |

## Messages

All but mistakes in a position are warnings. A move that no piece can make, or that the rules forbid, is
printed but not played, and the rest of the line goes on without it. Each warning ends with the position that the move was read in:

```texish error
\newgame
\moves{1.e4 e5 2.Nd4}
```

```text
\moves: the move 'Nd4' is one that no piece can make, in the position rnbqkbnr/pppp1ppp/8/4p3/4P3/8/PPPP1PPP/RNBQKBNR w (line 2, column 1):
```

A slip in the notation of a move that can be made: the move is played. Here a bishop takes, and the `x` is missing:

```texish error
\newgame
\moves{1.e4 e5 2.Nf3 Nc6 3.Bb5 a6 4.Bc6}
```

```text
\moves: the move 'Bc6' takes a man, and is written without x, in the position r1bqkbnr/1ppp1ppp/p1n5/1B2p3/4P3/5N2/PPPP1PPP/RNBQK2R w (line 2, column 1):
```

A check without its `+`. In a game that marks no checks at all this is said once:

```texish error
\newgame
\moves{1.e4 d5 2.Bb5}
```

```text
\moves: the move 'Bb5' gives check, and is not marked with + (no check of the game is so far, and only this one is told of), in the position it leads to, rnbqkbnr/ppp1pppp/8/1B1p4/4P3/8/PPPP1PPP/RNBQK1NR b (line 2, column 1):
```

A position whose rows do not have eight squares:

```texish error
\board position:{4k3/8/8/8/8/8/4P2/4K3 w - - 0 1}
```

```text
\board: rank 2, '4P2', has 7 squares, and not 8 (line 1, column 1):
```

## What it does not do

It does not play, and does not say which move is good. It reads the moves of a game, not a whole file in the format PGN with
its tags and comments. It draws no arrows on a board.

# Venn diagrams

Load `\use{venn}`. The two circles are A (left) and B (right). A third, C, can go below. Formulas always use these letters, even when printed labels change.

    \venn shade:{A or B}
    \venn shade:{A and B}
    \venn shade:{A and not B}
    \venn frame:on shade:{not A}
    \venn sets:3 shade:{A and B and not C} pattern:hatch

These show union, intersection, difference, complement and an intersection with a third set removed. Parentheses group expressions. Use frame:on to show the universe when shading outside the circles.

## Reading a syllogism

    \venn sets:3 left:S right:A lower:D shade:{B and not C}
      marks:{\vennMark{ABC}{Jo}}

All actors dance, so exclude the part of the right circle outside the lower one. Some singers act. Jo stands for one such person. Only the central region remains available to Jo. To show that a region is empty use shading. To assert existence put a mark there. Avoid choosing a precise region when a premise still leaves two possibilities.

## Options

- sets takes 2 (default) or 3. left, right and lower set the printed labels.
- shade defaults to 0. It accepts A, B, C, and, or, not, parentheses and 0 or 1.
- pattern takes solid (default) or hatch. frame takes off (default) or on.
- radius scales the whole drawing from its default of 46 points. gap adjusts horizontal centre spacing from 48 to 64 in the unscaled drawing, default 56.
- marks takes drawing commands. Place one short label per region with \vennMark. Positioning uses fixed anchors. There is no collision detection.
- Redefine \vennInk for lines and \vennTint for the solid fill.

## Exact regions

    \vennTwo{A}{B}{\vennShade{AB}}
    \vennThree{S}{A}{D}{\vennShade{B AB}\vennMark{ABC}{Jo}}

Region codes list exactly which circles contain the point, in ABC order. O means outside all circles. AB excludes C, while the formula A and B includes ABC. Shade before placing marks.

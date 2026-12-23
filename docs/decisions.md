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
| 2026-12-22 | Of equally good paragraph breakings, the one with fuller earlier lines wins | the earlier choice followed hash order | possibly |
| 2026-12-22 | A mark straight after `«` keeps its full fine space of 3pt | it was halved twice | yes |
| 2026-12-22 | A picture `\group` also restores the line width | the group restored it in the drawing but not in what a later command read | yes |
| 2026-12-22 | A USFM `\fig` inside a span, heading, note or cell is set after what holds it | a block image cannot stand inside those arguments | yes |
| 2026-12-22 | A BibTeX name made only of commas is left out | it crashed | yes |
| 2026-12-22 | A cross-reference table that never settles reports `settled = false` | a caller can then warn; nothing was said before | not yet |

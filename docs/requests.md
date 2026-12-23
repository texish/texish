# Requests

Reports and wishes from documents set with the earlier engine, to be met here. A row is removed when its
change is on `dev`.

| From | Request |
|---|---|
| course | A long address in a bibliography goes whole to the next line and leaves the line before it stretched, though a break after a slash (`\bibmono` in `packages/bibliography.texish` puts a `\discretionary` there) looks as if it would fit. Seen with 0.34.24 in the entries Armstrong 2003 and Hewitt 1973 of the course book's fascicle 30; `lamport.org/pubs/` in the same list does break. Not measured. Set those entries with this engine at the same width, and see what each break costs: the tolerance, the penalty of a discretionary, or a tight line beside a loose one |
| course | A formula in a field of a bibliography entry is set as a formula: `$\pi$` in an annotation prints `$$`. `texish.text` (`bibtex.avin`) drops commands it does not know even between dollar signs, and a field is plain text by the time the bibliography sets it, where `\$` and `$` look the same. Meet it with the bibliography package |
| texish | The ISBN price add-on has not been read by a real scanner |

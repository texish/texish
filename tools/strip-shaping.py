#!/usr/bin/env python3
"""Copy a directory of fonts, leaving out the tables that shape text and lay out formulas.

Usage: strip-shaping.py FONTS OUT

An engine that does not kern, shape or read the MATH table differs from the reference on nearly every line,
and that hides every other difference. When both engines set the scripts with fonts that have none of it,
whatever still differs between their pages has another cause.

Put the copy in the place of `fonts` in an installed tree (fonts, grammars, hyphenation, packages), run both
engines on that tree, and compare their pages with compare-pages.zsh.

The reference engine looks for its files beside its own program before it looks in TEXISHHOME. An installed
one therefore uses its own fonts whatever TEXISHHOME says: copy the program into a tree with the stripped
fonts and run that copy. A page of text with kerned pairs (AVA, To) shows whether the fonts are the right ones.

Every .otf and .ttf below FONTS is written to the same place below OUT, and the names of links are kept
as files. Collections cannot be stripped and are copied whole. The checksums of the file as a whole are not
made again; the engines do not read them.
"""

import os
import struct
import sys

DROPPED = {b"GPOS", b"GSUB", b"kern", b"kerx", b"morx", b"mort", b"MATH"}


def stripped(font):
    """The font file `font` without the dropped tables."""
    count = struct.unpack(">H", font[4:6])[0]
    tables = [struct.unpack(">4sIII", font[12 + 16 * i : 28 + 16 * i]) for i in range(count)]
    kept = [table for table in tables if table[0] not in DROPPED]
    power = max(len(kept).bit_length() - 1, 0)
    search = 16 << power
    header = font[:4] + struct.pack(">HHHH", len(kept), search, power, 16 * len(kept) - search)
    directory, body = b"", b""
    start = 12 + 16 * len(kept)
    for tag, checksum, offset, length in kept:
        directory += struct.pack(">4sIII", tag, checksum, start + len(body), length)
        body += font[offset : offset + length] + b"\0" * (-length % 4)
    return header + directory + body


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: strip-shaping.py FONTS OUT")
    source, out = sys.argv[1:]
    if not os.path.isdir(source):
        sys.exit(f"no such directory: {source}")
    if os.path.realpath(out) == os.path.realpath(source):
        sys.exit("OUT must not be FONTS")
    written = 0
    for folder, _, names in os.walk(source, followlinks=True):
        for name in names:
            if not name.lower().endswith((".otf", ".ttf")):
                continue
            with open(os.path.join(folder, name), "rb") as file:
                font = file.read()
            if font[:4] == b"ttcf":
                print(f"a collection, copied whole: {name}")
            else:
                font = stripped(font)
            target = os.path.join(out, os.path.relpath(folder, source), name)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "wb") as file:
                file.write(font)
            written += 1
    print(f"{written} fonts")


if __name__ == "__main__":
    main()

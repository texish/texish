"""What the comparison needs of an OpenType font file: its characters, its widths, and which glyphs are the
alternates of others for the script sizes."""

import struct


class Font:
    def __init__(self, path):
        with open(path, "rb") as f:
            self.data = f.read()
        self.tables = {}
        for i in range(self.u16(4)):
            tag, _, offset, length = struct.unpack_from(">4sLLL", self.data, 12 + 16 * i)
            self.tables[tag.decode("latin-1")] = (offset, length)
        self.units = self.u16(self.tables["head"][0] + 18)
        self.char_to_glyph = self._cmap()
        self.glyph_to_char = {}
        for char, glyph in sorted(self.char_to_glyph.items(), reverse=True):
            self.glyph_to_char[glyph] = char
        self.script_alternates = self._alternates("ssty")
        self.base_of = {alt: base for base, alts in self.script_alternates.items() for alt in alts}
        self.variant_of = self._variants()

    def u16(self, at):
        return struct.unpack_from(">H", self.data, at)[0]

    def u32(self, at):
        return struct.unpack_from(">L", self.data, at)[0]

    def advance(self, glyph):
        """The advance of a glyph, in ems."""
        count = self.u16(self.tables["hhea"][0] + 34)
        return self.u16(self.tables["hmtx"][0] + 4 * min(glyph, count - 1)) / self.units

    def script_scales(self):
        """The parts of the size of the text that a script and a script of that have, as the constants of the font say."""
        math = self.tables["MATH"][0]
        constants = math + self.u16(math + 4)
        return self.u16(constants) / 100, self.u16(constants + 2) / 100

    def describe(self, glyph):
        """A glyph in words: its number, its character, and what it is a form of."""
        char = self.glyph_to_char.get(glyph)
        if char is not None:
            return f"{glyph} {chr(char)} U+{char:04X}"
        if glyph in self.base_of:
            return f"{glyph} (script form of {self.describe(self.base_of[glyph])})"
        if glyph in self.variant_of:
            base, form = self.variant_of[glyph]
            return f"{glyph} ({form} of {self.describe(base)})"
        return str(glyph)

    def _cmap(self):
        start = self.tables["cmap"][0]
        result = {}
        for i in range(self.u16(start + 2)):
            at = start + self.u32(start + 8 + 8 * i)
            kind = self.u16(at)
            if kind == 4:
                n = self.u16(at + 6) // 2
                for k in range(n):
                    end = self.u16(at + 14 + 2 * k)
                    first = self.u16(at + 16 + 2 * n + 2 * k)
                    delta = self.u16(at + 16 + 4 * n + 2 * k)
                    where = at + 16 + 6 * n + 2 * k
                    offset = self.u16(where)
                    for c in range(first, end + 1):
                        if c == 0xFFFF:
                            continue
                        if offset == 0:
                            glyph = (c + delta) & 0xFFFF
                        else:
                            glyph = self.u16(where + offset + 2 * (c - first))
                            glyph = (glyph + delta) & 0xFFFF if glyph else 0
                        if glyph:
                            result.setdefault(c, glyph)
            elif kind == 12:
                for k in range(self.u32(at + 12)):
                    first, end, glyph = struct.unpack_from(">LLL", self.data, at + 16 + 12 * k)
                    for c in range(first, end + 1):
                        result[c] = glyph + c - first
        return result

    def _coverage(self, at):
        kind, count = self.u16(at), self.u16(at + 2)
        if kind == 1:
            return [self.u16(at + 4 + 2 * i) for i in range(count)]
        glyphs = []
        for i in range(count):
            glyphs.extend(range(self.u16(at + 4 + 6 * i), self.u16(at + 6 + 6 * i) + 1))
        return glyphs

    def _alternates(self, feature):
        """The glyphs a feature puts in the place of each glyph, first to last."""
        if "GSUB" not in self.tables:
            return {}
        start = self.tables["GSUB"][0]
        features, lookups = start + self.u16(start + 6), start + self.u16(start + 8)
        wanted = set()
        for i in range(self.u16(features)):
            at = features + 2 + 6 * i
            if self.data[at:at + 4].decode("latin-1") == feature:
                table = features + self.u16(at + 4)
                wanted.update(self.u16(table + 4 + 2 * k) for k in range(self.u16(table + 2)))
        result = {}
        for index in sorted(wanted):
            lookup = lookups + self.u16(lookups + 2 + 2 * index)
            for k in range(self.u16(lookup + 4)):
                sub, kind = lookup + self.u16(lookup + 6 + 2 * k), self.u16(lookup)
                if kind == 7:
                    kind = self.u16(sub + 2)
                    sub += self.u32(sub + 4)
                form = self.u16(sub)
                covered = self._coverage(sub + self.u16(sub + 2))
                for i, glyph in enumerate(covered):
                    if kind == 1:
                        new = [(glyph + self.u16(sub + 4)) & 0xFFFF if form == 1 else self.u16(sub + 6 + 2 * i)]
                    elif kind == 3:
                        choice = sub + self.u16(sub + 6 + 2 * i)
                        new = [self.u16(choice + 2 + 2 * j) for j in range(self.u16(choice))]
                    else:
                        new = []
                    result.setdefault(glyph, []).extend(g for g in new if g != glyph)
        return result

    def _variants(self):
        """The larger forms of glyphs and the pieces they are built from."""
        if "MATH" not in self.tables:
            return {}
        math = self.tables["MATH"][0]
        variants = math + self.u16(math + 8)
        up, across = self.u16(variants + 6), self.u16(variants + 8)
        result = {}
        for coverage, count, first in [(2, up, 10), (4, across, 10 + 2 * up)]:
            if count == 0:
                continue
            for i, base in enumerate(self._coverage(variants + self.u16(variants + coverage))):
                at = variants + self.u16(variants + first + 2 * i)
                for k in range(self.u16(at + 2)):
                    glyph = self.u16(at + 4 + 4 * k)
                    if glyph != base:
                        result.setdefault(glyph, (base, f"size {k}"))
                assembly = self.u16(at)
                if assembly:
                    for k in range(self.u16(at + assembly + 4)):
                        glyph = self.u16(at + assembly + 6 + 10 * k)
                        if glyph != base:
                            result.setdefault(glyph, (base, f"piece {k}"))
        return result

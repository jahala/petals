"""A line of text as outlines, from the bytes of a TrueType font. Pure.

word(font, text) sets the text the way a browser would at normal tracking:
each letter's own width, and the kerning the font states for each pair. The
result is a path, so a wordmark needs no font where it is shown. It reads what
Google Fonts serves for one weight: glyf outlines, a Unicode cmap, and pair
kerning in GPOS or, in older fonts, the kern table. A few faces also adjust the
space between two words on its own; that is not read.
"""
import struct
from collections import namedtuple

# d is path data with its origin at the top left of the ink; em is the font's
# units to one em, so size/em turns the path's units into pixels.
Word = namedtuple("Word", "d width height em")


class CannotSet(ValueError):
    """The font cannot set this text; the message says why."""


def word(font, text):
    f = _Font(font)
    glyphs = []
    for c in text:
        found = f.cmap.get(ord(c))
        if not found:
            raise CannotSet("the font has no letter %s" % c)
        glyphs.append(found)
    x, contours = 0, []
    for i, g in enumerate(glyphs):
        contours += [[(px + x, py, on) for px, py, on in run] for run in f.outline(g)]
        x += f.advance(g) + (f.kern(g, glyphs[i + 1]) if i + 1 < len(glyphs) else 0)
    pieces = [_pieces(run) for run in contours if len(run) > 1]
    ink = [p for run in pieces for piece in run for p in _extent(piece)]
    if not ink:
        raise CannotSet("the text draws nothing")
    left, right = min(p[0] for p in ink), max(p[0] for p in ink)
    low, high = min(p[1] for p in ink), max(p[1] for p in ink)

    def at(p):
        return "%g %g" % (round(p[0] - left, 1), round(high - p[1], 1))
    d = "".join("M%s%sZ" % (at(run[0][0]), "".join(("Q%s %s" % (at(p[1]), at(p[2])) if len(p) == 3 else "L" + at(p[1])) for p in run)) for run in pieces)
    return Word(d, round(right - left, 1), round(high - low, 1), f.em)


def _pieces(run):
    """A contour as lines (a, b) and curves (a, control, b). Between two
    control points TrueType leaves out the point halfway."""
    full = []
    for (ax, ay, a_on), (bx, by, b_on) in zip(run, run[1:] + run[:1]):
        full.append((ax, ay, a_on))
        if not a_on and not b_on:
            full.append(((ax + bx) / 2, (ay + by) / 2, True))
    first = next(i for i, p in enumerate(full) if p[2])
    full = full[first:] + full[:first + 1]
    out, i = [], 0
    while i < len(full) - 1:
        step = 1 if full[i + 1][2] else 2
        out.append(tuple(p[:2] for p in full[i:i + step + 1]))
        i += step
    return out


def _extent(piece):
    """The ends of a piece and where a curve turns back."""
    points = [piece[0], piece[-1]]
    if len(piece) == 3:
        a, c, b = piece
        for axis in (0, 1):
            bend = a[axis] - 2 * c[axis] + b[axis]
            t = (a[axis] - c[axis]) / bend if bend else -1
            if 0 < t < 1:
                points.append(tuple((1 - t) ** 2 * a[k] + 2 * t * (1 - t) * c[k] + t * t * b[k] for k in (0, 1)))
    return points


class _Font:
    def __init__(self, data):
        self.data = data
        if data[:4] not in (b"\0\1\0\0", b"true"):
            raise CannotSet("not a TrueType font file (.ttf)")
        self.tables = {}
        for i in range(self.u16(4)):
            at = 12 + 16 * i
            self.tables[data[at:at + 4].decode("latin-1")] = struct.unpack(">I", data[at + 8:at + 12])[0]
        for name in ("glyf", "loca", "head", "hhea", "hmtx", "cmap"):
            if name not in self.tables:
                raise CannotSet("the font has no %s table" % name)
        self.em = self.u16(self.tables["head"] + 18)
        self.wide = self.u16(self.tables["head"] + 50)
        self.metrics = self.u16(self.tables["hhea"] + 34)
        self.cmap = self._cmap()
        self.pairs = self._kern_subtables()
        self.old = {} if self.pairs else self._old_pairs()

    def u16(self, at):
        return struct.unpack_from(">H", self.data, at)[0]

    def s16(self, at):
        return struct.unpack_from(">h", self.data, at)[0]

    def u32(self, at):
        return struct.unpack_from(">I", self.data, at)[0]

    def advance(self, g):
        return self.u16(self.tables["hmtx"] + 4 * min(g, self.metrics - 1))

    def _cmap(self):
        base, out = self.tables["cmap"], {}
        for i in range(self.u16(base + 2)):
            at = base + self.u32(base + 4 + 8 * i + 4)
            kind = self.u16(at)
            if self.u16(base + 4 + 8 * i) not in (0, 3):
                continue
            if kind == 4:
                n = self.u16(at + 6)
                for s in range(0, n, 2):
                    end, start = self.u16(at + 14 + s), self.u16(at + 16 + n + s)
                    delta, where = self.u16(at + 16 + 2 * n + s), at + 16 + 3 * n + s
                    offset = self.u16(where)
                    for c in range(start, min(end, 0xFFFE) + 1):
                        g = self.u16(where + offset + 2 * (c - start)) if offset else c
                        if g or not offset:
                            out[c] = (g + delta) & 0xFFFF
            elif kind == 12:
                for s in range(self.u32(at + 12)):
                    start, end, first = struct.unpack_from(">III", self.data, at + 16 + 12 * s)
                    out.update((c, first + c - start) for c in range(start, end + 1))
        return out

    # ---- outlines ----

    def outline(self, g):
        """The glyph's contours, each a list of (x, y, on the curve)."""
        loca = self.tables["loca"]
        start, end = (self.u32(loca + 4 * g), self.u32(loca + 4 * g + 4)) if self.wide else (2 * self.u16(loca + 2 * g), 2 * self.u16(loca + 2 * g + 2))
        if start == end:
            return []
        at = self.tables["glyf"] + start
        count = self.s16(at)
        return self._simple(at + 10, count) if count >= 0 else self._composite(at + 10)

    def _simple(self, at, count):
        ends = [self.u16(at + 2 * i) for i in range(count)]
        at += 2 * count
        at += 2 + self.u16(at)
        total, flags = ends[-1] + 1 if ends else 0, []
        while len(flags) < total:
            flag, at = self.data[at], at + 1
            again = 0
            if flag & 8:
                again, at = self.data[at], at + 1
            flags += [flag] * (again + 1)
        axes = []
        for short, same in ((2, 16), (4, 32)):
            value, values = 0, []
            for flag in flags:
                if flag & short:
                    value, at = value + (self.data[at] if flag & same else -self.data[at]), at + 1
                elif not flag & same:
                    value, at = value + self.s16(at), at + 2
                values.append(value)
            axes.append(values)
        points = [(x, y, bool(flag & 1)) for x, y, flag in zip(axes[0], axes[1], flags)]
        return [points[a:b + 1] for a, b in zip([0] + [e + 1 for e in ends], ends)]

    def _composite(self, at):
        out, more = [], True
        while more:
            flags, g = self.u16(at), self.u16(at + 2)
            at, more = at + 4, flags & 0x20
            if not flags & 2:
                raise CannotSet("a letter is joined by points, which petals does not read")
            dx, dy = (self.s16(at), self.s16(at + 2)) if flags & 1 else struct.unpack_from(">bb", self.data, at)
            at += 4 if flags & 1 else 2
            a, b, c, d = 1, 0, 0, 1
            if flags & 8:
                a = d = self.s16(at) / 16384
                at += 2
            elif flags & 0x40:
                a, d = self.s16(at) / 16384, self.s16(at + 2) / 16384
                at += 4
            elif flags & 0x80:
                a, b, c, d = (self.s16(at + 2 * i) / 16384 for i in range(4))
                at += 8
            out += [[(a * x + c * y + dx, b * x + d * y + dy, on) for x, y, on in run] for run in self.outline(g)]
        return out

    # ---- kerning ----

    def _kern_subtables(self):
        """The pair tables the kern feature for Latin text names, in the font's
        own order, one list a lookup."""
        base = self.tables.get("GPOS")
        if base is None:
            return []
        features, lookups = base + self.u16(base + 6), base + self.u16(base + 8)
        wanted = set()
        for i in self._latin_features(base + self.u16(base + 4)):
            if self.data[features + 2 + 6 * i:features + 6 + 6 * i] == b"kern":
                at = features + self.u16(features + 6 + 6 * i)
                wanted.update(self.u16(at + 4 + 2 * k) for k in range(self.u16(at + 2)))
        out = []
        for index in sorted(wanted):
            at = lookups + self.u16(lookups + 2 + 2 * index)
            kind, tables = self.u16(at), []
            for k in range(self.u16(at + 4)):
                sub, what = at + self.u16(at + 6 + 2 * k), kind
                if what == 9:
                    what, sub = self.u16(sub + 2), sub + self.u32(sub + 4)
                if what == 2:
                    tables.append(sub)
            out.append(tables)
        return out

    def _latin_features(self, at):
        """The features the font turns on for Latin, or for any script it does
        not name."""
        scripts = {self.data[at + 2 + 6 * i:at + 6 + 6 * i]: at + self.u16(at + 6 + 6 * i) for i in range(self.u16(at))}
        script = scripts.get(b"latn", scripts.get(b"DFLT"))
        if script is None or not self.u16(script):
            return []
        language = script + self.u16(script)
        return [self.u16(language + 6 + 2 * i) for i in range(self.u16(language + 4))]

    def _old_pairs(self):
        """{(first, second): kerning} from the kern table."""
        base, out = self.tables.get("kern"), {}
        if base is None or self.u16(base):
            return out
        at = base + 4
        for _ in range(self.u16(base + 2)):
            length, coverage = self.u16(at + 2), self.u16(at + 4)
            if coverage & 0xFF07 == 1:  # format 0, horizontal, plain kerning
                for i in range(self.u16(at + 6)):
                    first, second, value = struct.unpack_from(">HHh", self.data, at + 14 + 6 * i)
                    out[first, second] = out.get((first, second), 0) + value
            at += length
        return out

    def kern(self, first, second):
        if not self.pairs:
            return self.old.get((first, second), 0)
        total = 0
        for tables in self.pairs:
            for at in tables:
                said = self._pair(at, first, second)
                if said is not None:
                    total += said
                    break
        return total

    def _pair(self, at, first, second):
        """What one table says of a pair; None when it says nothing."""
        covered = self._covered(at + self.u16(at + 2), first)
        if covered is None:
            return None
        one, two = self.u16(at + 4), self.u16(at + 6)
        size, before = 2 * bin(one).count("1"), 2 * bin(one & 3).count("1")
        step = size + 2 * bin(two).count("1")
        if self.u16(at) == 1:
            pairs = at + self.u16(at + 10 + 2 * covered)
            for i in range(self.u16(pairs)):
                entry = pairs + 2 + i * (2 + step)
                if self.u16(entry) == second:
                    return self.s16(entry + 2 + before) if one & 4 else 0
            return None
        row, column = self._class(at + self.u16(at + 8), first), self._class(at + self.u16(at + 10), second)
        entry = at + 16 + step * (row * self.u16(at + 14) + column)
        return self.s16(entry + before) if one & 4 else 0

    def _covered(self, at, g):
        n = self.u16(at + 2)
        if self.u16(at) == 1:
            return next((i for i in range(n) if self.u16(at + 4 + 2 * i) == g), None)
        for i in range(n):
            start, end, index = struct.unpack_from(">HHH", self.data, at + 4 + 6 * i)
            if start <= g <= end:
                return index + g - start
        return None

    def _class(self, at, g):
        if self.u16(at) == 1:
            start = self.u16(at + 2)
            return self.u16(at + 6 + 2 * (g - start)) if start <= g < start + self.u16(at + 4) else 0
        for i in range(self.u16(at + 2)):
            start, end, which = struct.unpack_from(">HHH", self.data, at + 4 + 6 * i)
            if start <= g <= end:
                return which
        return 0

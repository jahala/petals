"""An SVG mark, read and measured. Pure: text in, values out.

read(svg) gives the shapes of a clean, portable drawing, or says why it is not
one. thin() draws it at a small size on a fine grid and finds the lines and the
gaps a screen of that size cannot show. It answers for a mark without a
browser, so it covers what a mark needs: filled and stroked shapes, paths,
groups and transforms. Line ends and joins are drawn round.
"""
import math
import re
import xml.etree.ElementTree as ET
from collections import namedtuple

_NUMBER = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"
SHAPES = ("path", "rect", "circle", "ellipse", "line", "polyline", "polygon")
_QUIET = ("title", "desc")
_ATTRIBUTES = {"d", "x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r", "rx", "ry", "width", "height", "points", "transform", "fill", "stroke", "stroke-width", "stroke-linecap",
               "stroke-linejoin", "stroke-miterlimit", "fill-rule", "viewBox", "role", "aria-label", "aria-hidden", "aria-labelledby", "id", "version"}
FINE = 10  # cells in one pixel of the small size

# lines is a list of closed or open runs of points, in the drawing's units
Shape = namedtuple("Shape", "fill stroke width evenodd lines")
# idea is what the drawing's <desc> says it shows
Drawing = namedtuple("Drawing", "grid shapes idea")
# colour is "" for a gap that shows what is behind the drawing
Thin = namedtuple("Thin", "colour length at")


class NotClean(ValueError):
    """The SVG holds something a portable mark cannot; the message names it."""


# ---- reading ----------------------------------------------------------------------------------------

def read(svg):
    if re.search(r"<!(?:DOCTYPE|ENTITY)", svg, re.I):
        raise NotClean("it declares a DOCTYPE or an entity")
    try:
        root = ET.fromstring(svg)
    except ET.ParseError as why:
        raise NotClean("it is not valid XML (%s)" % why) from why
    if _tag(root) != "svg":
        raise NotClean("its root is not <svg>")
    box = re.fullmatch(r"0 0 ([0-9.]+) ([0-9.]+)", " ".join(root.get("viewBox", "").split()))
    if not box or box.group(1) != box.group(2) or not float(box.group(1)):
        raise NotClean("its viewBox is not a square that starts at 0 0")
    shapes = []
    _walk(root, (1, 0, 0, 1, 0, 0), {"fill": "#000000", "stroke": "none", "stroke-width": "1", "fill-rule": "nonzero"}, shapes)
    if not shapes:
        raise NotClean("it draws nothing")
    idea = next((" ".join((n.text or "").split()) for n in root if _tag(n) == "desc"), "")
    return Drawing(float(box.group(1)), shapes, idea)


def _tag(node):
    return node.tag.rsplit("}", 1)[-1]


def _walk(node, matrix, style, out):
    tag = _tag(node)
    if tag in _QUIET:
        return
    if tag not in SHAPES and tag not in ("svg", "g"):
        raise NotClean("it holds <%s>; a mark is shapes only" % tag)
    for name in node.attrib:
        if name not in _ATTRIBUTES:
            raise NotClean("<%s> has %s, which does not travel with every program" % (tag, name.rsplit("}", 1)[-1]))
    style = dict(style, **{k: node.get(k).strip() for k in style if node.get(k)})
    for paint in ("fill", "stroke"):
        if style[paint] != "none" and not re.fullmatch(r"#[0-9A-Fa-f]{6}", style[paint]):
            raise NotClean("%s=\"%s\" is not a six-digit hex or none" % (paint, style[paint]))
    if tag == "svg" and node.get("transform"):
        raise NotClean("<svg> has a transform; put it on a <g>, since programs differ on the root")
    if tag != "svg":
        matrix = _times(matrix, _transform(node.get("transform", "")))
    if tag in SHAPES:
        lines = [[_apply(matrix, p) for p in run] for run in _outline(tag, node)]
        scale = math.sqrt(abs(matrix[0] * matrix[3] - matrix[1] * matrix[2]))
        out.append(Shape(style["fill"].upper(), style["stroke"].upper(), _number(style["stroke-width"]) * scale, style["fill-rule"] == "evenodd", lines))
        return
    for child in node:
        _walk(child, matrix, style, out)


def _number(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        raise NotClean("\"%s\" is not a plain number" % text) from None


def _numbers(text):
    return [float(n) for n in re.findall(_NUMBER, text or "")]


def _times(m, n):
    a, b, c, d, e, f = m
    g, h, i, j, k, l = n
    return (a * g + c * h, b * g + d * h, a * i + c * j, b * i + d * j, a * k + c * l + e, b * k + d * l + f)


def _apply(m, p):
    return (m[0] * p[0] + m[2] * p[1] + m[4], m[1] * p[0] + m[3] * p[1] + m[5])


def _transform(text):
    matrix = (1, 0, 0, 1, 0, 0)
    for name, inside in re.findall(r"(\w+)\s*\(([^)]*)\)", text):
        n = _numbers(inside)
        if name == "translate" and n:
            step = (1, 0, 0, 1, n[0], n[1] if len(n) > 1 else 0)
        elif name == "scale" and n:
            step = (n[0], 0, 0, n[-1], 0, 0)
        elif name == "rotate" and len(n) in (1, 3):
            t = math.radians(n[0])
            step = (math.cos(t), math.sin(t), -math.sin(t), math.cos(t), 0, 0)
            if len(n) == 3:
                step = _times(_times((1, 0, 0, 1, n[1], n[2]), step), (1, 0, 0, 1, -n[1], -n[2]))
        elif name == "matrix" and len(n) == 6:
            step = tuple(n)
        else:
            raise NotClean("transform %s(%s) is not one petals reads" % (name, inside))
        matrix = _times(matrix, step)
    return matrix


def _outline(tag, node):
    def of(name):
        return _number(node.get(name, "0"))
    if tag == "path":
        return _path(node.get("d", ""))
    if tag == "line":
        return [[(of("x1"), of("y1")), (of("x2"), of("y2"))]]
    if tag in ("polyline", "polygon"):
        n = _numbers(node.get("points"))
        run = list(zip(n[::2], n[1::2]))
        return [run + run[:1] if tag == "polygon" else run]
    if tag in ("circle", "ellipse"):
        rx, ry = (of("r"), of("r")) if tag == "circle" else (of("rx"), of("ry"))
        return [[(of("cx") + rx * math.cos(t * math.pi / 32), of("cy") + ry * math.sin(t * math.pi / 32)) for t in range(65)]]
    x, y, w, h = of("x"), of("y"), of("width"), of("height")
    rx = min(of("rx") if node.get("rx") else of("ry"), w / 2)
    ry = min(of("ry") if node.get("ry") else of("rx"), h / 2)
    run = []
    for cx, cy, start in ((x + w - rx, y + ry, -90), (x + w - rx, y + h - ry, 0), (x + rx, y + h - ry, 90), (x + rx, y + ry, 180)):
        run += [(cx + rx * math.cos(math.radians(start + t)), cy + ry * math.sin(math.radians(start + t))) for t in range(0, 91, 10)]
    return [run + run[:1]]


_TOKENS = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|" + _NUMBER)
_TAKES = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}


def _path(d):
    """The path as runs of points, its curves cut into short lines."""
    # an arc's two flags may be written without a space after them: "a2 2 0 012 2"
    d = re.sub(r"([Aa])([^A-Za-z]*)", lambda m: m.group(1) + _spaced(m.group(2)), d)
    words, runs, at, start, bend, last, command = _TOKENS.findall(d), [], (0.0, 0.0), (0.0, 0.0), None, "", ""
    i = 0
    while i < len(words):
        if words[i].isalpha():
            command, i = words[i], i + 1
        elif command.upper() in ("", "Z"):
            raise NotClean("a path has a number where a command belongs")
        kind, count = command.upper(), _TAKES[command.upper()]
        if len(words) < i + count or any(w.isalpha() for w in words[i:i + count]):
            raise NotClean("a path command %s lacks numbers" % command)
        n, i = [float(w) for w in words[i:i + count]], i + count
        base = at if command.islower() else (0.0, 0.0)
        if kind == "Z":
            if runs:
                runs[-1].append(start)
            at, last = start, kind
            continue
        if kind == "A":
            pairs = [(base[0] + n[5], base[1] + n[6])]
        elif kind == "H":
            pairs = [(base[0] + n[0], at[1])]
        elif kind == "V":
            pairs = [(at[0], base[1] + n[0])]
        else:
            pairs = [(base[0] + x, base[1] + y) for x, y in zip(n[::2], n[1::2])]
        if kind == "M":
            runs.append([pairs[0]])
            at = start = pairs[0]
            command = "l" if command == "m" else "L"
            last = kind
            continue
        if not runs:
            raise NotClean("a path does not start with M")
        if last == "Z":
            runs.append([at])
        mirror = (2 * at[0] - bend[0], 2 * at[1] - bend[1]) if bend and last in {"S": "CS", "T": "QT"}.get(kind, "") else at
        if kind == "S":
            pairs = [mirror] + pairs
        elif kind == "T":
            pairs = [mirror] + pairs
        if kind in "CSQT":
            control, bend = [at] + pairs, pairs[-2]
            runs[-1] += [_bezier(control, t / 16) for t in range(1, 17)]
        elif kind == "A":
            runs[-1] += _arc(at, n, pairs[0])
        else:
            runs[-1].append(pairs[0])
        at, last = pairs[-1], kind
    return runs


_ARC = re.compile(r"[\s,]*(%s)" % _NUMBER * 3 + r"[\s,]*([01])" * 2 + r"[\s,]*(%s)" % _NUMBER * 2)


def _spaced(numbers):
    out, at = [], 0
    while True:
        m = _ARC.match(numbers, at)
        if not m:
            return " " + " ".join(out) + numbers[at:]
        out.append(" ".join(m.groups()))
        at = m.end()


def _bezier(points, t):
    while len(points) > 1:
        points = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(points, points[1:])]
    return points[0]


def _arc(p, n, q):
    """An elliptical arc from p to q, by the SVG specification's appendix B.2.4."""
    rx, ry, turn, large, sweep = abs(n[0]), abs(n[1]), math.radians(n[2]), n[3], n[4]
    if p == q:
        return []
    if not rx or not ry:
        return [q]
    cos, sin = math.cos(turn), math.sin(turn)
    dx, dy = (p[0] - q[0]) / 2, (p[1] - q[1]) / 2
    x, y = cos * dx + sin * dy, -sin * dx + cos * dy
    grow = max(1.0, math.sqrt((x / rx) ** 2 + (y / ry) ** 2))
    rx, ry = rx * grow, ry * grow
    under = (rx * y) ** 2 + (ry * x) ** 2
    k = math.sqrt(max(0.0, ((rx * ry) ** 2 - under) / under)) * (-1 if large == sweep else 1)
    cx, cy = k * rx * y / ry, -k * ry * x / rx
    first = math.atan2((y - cy) / ry, (x - cx) / rx)
    span = math.atan2((-y - cy) / ry, (-x - cx) / rx) - first
    if sweep and span < 0:
        span += 2 * math.pi
    if not sweep and span > 0:
        span -= 2 * math.pi
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    steps = max(2, math.ceil(abs(span) / (math.pi / 16)))
    out = []
    for s in range(1, steps + 1):
        t = first + span * s / steps
        ex, ey = cx + rx * math.cos(t), cy + ry * math.sin(t)
        out.append((cos * ex - sin * ey + mx, sin * ex + cos * ey + my))
    return out


# ---- drawing it small -------------------------------------------------------------------------------

def cells(drawing, size):
    """The drawing at size pixels, FINE cells to a pixel: {colour: rows}, each
    row an integer with one bit a cell. "" is where nothing is drawn."""
    side = round(size * FINE)
    scale, whole = side / drawing.grid, (1 << side) - 1
    painted = {"": [whole] * side}

    def paint(colour, rows):
        for y, bits in rows.items():
            if bits:
                for layer in painted.values():
                    layer[y] &= ~bits
                painted.setdefault(colour, [0] * side)[y] |= bits
    for shape in drawing.shapes:
        runs = [[(x * scale, y * scale) for x, y in run] for run in shape.lines]
        if shape.fill != "NONE":
            paint(shape.fill, _filled(runs, shape.evenodd, side))
        if shape.stroke != "NONE" and shape.width:
            paint(shape.stroke, _stroked(runs, shape.width * scale / 2, side))
    return painted


def _span(left, right, side):
    """The cells whose centres lie from left to right, as bits."""
    a, b = max(0, math.ceil(left - 0.5)), min(side - 1, math.floor(right - 0.5))
    return ((1 << (b - a + 1)) - 1) << a if b >= a else 0


def _filled(runs, evenodd, side):
    crossings = {}
    for run in runs:
        for (x1, y1), (x2, y2) in zip(run, run[1:] + run[:1]):
            if y1 == y2:
                continue
            way = 1 if y2 > y1 else -1
            low, high = min(y1, y2), max(y1, y2)
            for y in range(max(0, math.ceil(low - 0.5)), min(side, math.ceil(high - 0.5))):
                crossings.setdefault(y, []).append((x1 + (y + 0.5 - y1) * (x2 - x1) / (y2 - y1), way))
    out = {}
    for y, found in crossings.items():
        found.sort()
        wind, bits = 0, 0
        for (x, way), (after, _) in zip(found, found[1:]):
            wind += way
            if wind % 2 if evenodd else wind:
                bits |= _span(x, after, side)
        out[y] = bits
    return out


def _stroked(runs, r, side):
    """Every cell within r of a line, row by row: a line is a slab between two
    round ends."""
    out = {}
    for run in runs:
        for (x1, y1), (x2, y2) in zip(run, run[1:] or run):
            dx, dy = x2 - x1, y2 - y1
            length = math.hypot(dx, dy)
            for y in range(max(0, math.floor(min(y1, y2) - r)), min(side, math.ceil(max(y1, y2) + r) + 1)):
                at, reach = y + 0.5, []
                for cx, cy in ((x1, y1), (x2, y2)):
                    if abs(at - cy) <= r:
                        half = math.sqrt(r * r - (at - cy) ** 2)
                        reach.append((cx - half, cx + half))
                if length:
                    # where the row crosses the slab: within r across it, and between its ends along it
                    left, right = -math.inf, math.inf
                    for normal, low, high in (((-dy / length, dx / length), -r, r), ((dx / length, dy / length), 0, length)):
                        base = normal[1] * (at - y1) - normal[0] * x1
                        if abs(normal[0]) < 1e-9:
                            if not low <= base <= high:
                                left, right = 1, 0
                            continue
                        ends = sorted(((low - base) / normal[0], (high - base) / normal[0]))
                        left, right = max(left, ends[0]), min(right, ends[1])
                    if right > left:
                        reach.append((left, right))
                for left, right in reach:
                    out[y] = out.get(y, 0) | _span(left, right, side)
    return out


def borders(drawing, size):
    """{colour: the colours it meets along at least a pixel}, "" for what is
    behind the drawing."""
    painted = cells(drawing, size)
    out = {colour: set() for colour, rows in painted.items() if colour and any(rows)}
    for one in out:
        for other, rows in painted.items():
            if other == one:
                continue
            mine = painted[one]
            met = sum(bin(a & (b << 1)).count("1") + bin(a & (b >> 1)).count("1") for a, b in zip(mine, rows))
            met += sum(bin(a & b).count("1") for a, b in zip(mine[1:], rows)) + sum(bin(a & b).count("1") for a, b in zip(mine, rows[1:]))
            if not other:  # past the edge of the square is what is behind it, too
                last = len(mine) - 1
                met += bin(mine[0]).count("1") + bin(mine[last]).count("1") + sum((row & 1) + (row >> last & 1) for row in mine)
            if met >= FINE:
                out[one].add(other)
    return out


# ---- what is too thin -------------------------------------------------------------------------------

def _shifted(bits, dx):
    return bits << dx if dx >= 0 else bits >> -dx


def _disc(r):
    return [(dy, int(math.sqrt(r * r - dy * dy))) for dy in range(-int(r), int(r) + 1)]


def _opened(rows, r):
    """The cells a disc of radius r can reach while it stays inside."""
    side, inside, out = len(rows), [], [0] * len(rows)
    for y in range(side):
        bits = -1
        for dy, half in _disc(r):
            row = rows[y + dy] if 0 <= y + dy < side else 0
            for dx in range(-half, half + 1):
                bits &= _shifted(row, dx)
        inside.append(bits)
    for y, bits in enumerate(inside):
        if bits:
            for dy, half in _disc(r):
                for dx in range(-half, half + 1):
                    out[y + dy] |= _shifted(bits, dx)
    return out


def thin(drawing, size):
    """The lines and gaps narrower than one pixel at this size, the longest
    first. What a disc one pixel wide cannot reach is thin; length is how far
    such a piece runs, in pixels, so a caller can pass over sharp corners."""
    out, margin, painted = [], FINE, cells(drawing, size)
    for colour, rows in painted.items():
        side = len(rows)
        # around the drawing there is room: only what the drawing itself encloses is a gap
        edge = (1 << (side + 2 * margin)) - 1 if colour == "" else 0
        sides = ((1 << margin) - 1) | (((1 << margin) - 1) << (side + margin)) if colour == "" else 0
        padded = [edge] * margin + [(row << margin) | sides for row in rows] + [edge] * margin
        opened = _opened(padded, FINE / 2 - 0.5)
        left = {(x, y) for y, (a, b) in enumerate(zip(padded, opened)) for x in _bits(a & ~b)}
        while left:
            piece, todo = [], [left.pop()]
            while todo:
                x, y = todo.pop()
                piece.append((x, y))
                for near in ((x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
                    if near in left:
                        left.remove(near)
                        todo.append(near)
            xs, ys = [p[0] for p in piece], [p[1] for p in piece]
            length = math.hypot(max(xs) - min(xs) + 1, max(ys) - min(ys) + 1) / FINE
            back = drawing.grid / side
            out.append(Thin(colour, length, (round((sum(xs) / len(xs) - margin) * back, 1), round((sum(ys) / len(ys) - margin) * back, 1))))
    return sorted(out, key=lambda t: -t.length)


def _bits(row):
    while row:
        low = row & -row
        yield low.bit_length() - 1
        row ^= low

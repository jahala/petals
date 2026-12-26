"""A logo for a brand that has none. Pure: drawings and a brand in, values out.

An agent draws, this module measures, the owner chooses. It holds no opinion on
style. problems() names only what would let down the people who see the mark: a
colour that is not the brand's, a line or gap too thin for a browser tab, too
little contrast by day or by night. Every other file is derived: the night
version, the tile for a browser tab, and the name set in the heading face.
"""
import html
import re
from collections import namedtuple

from . import colour, drawing
from .brand import BrandError

TAB = 16  # the pixels a browser tab gives an icon
INSET = 0.8  # how much of its tile a mark fills
APP = 64  # the pixels of an app icon, the size a tile's corner is taken from
VISIBLE = 3.0  # the contrast WCAG asks of graphics
# How far, in pixels, something may run at less than a pixel wide. A pointed
# tip always does for a little: 2.5 lets a 23 degree point through.
TIP = 2.5

# When two tokens share a colour by day, the first of these is what the mark
# is taken to use, which decides its colour by night.
_FIRST = ("primary", "accent", "primary-text", "text", "text-soft", "on-primary", "bg", "surface")
_HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
_ROOT = re.compile(r"\A.*?<svg\b[^>]*>", re.S)

# tokens is {colour by day: token}, night {colour by day: colour by night};
# ground is the page's colour by day, corner a tile's radius on a unit square.
# panel is None when the page's text also reads on the brand's surface colour,
# else (the surface's token, words that read on it by day, and by night)
Palette = namedtuple("Palette", "tokens night ground dark corner panel")


def palette(brand):
    light, dark = brand.tokens
    day = {n: r.hex for n, r in ((n, colour.parse(v)) for n, v in light.items()) if r and r.hex}
    late = dict(day, **{n: r.hex for n, r in ((n, colour.parse(v)) for n, v in dark.items()) if r and r.hex})
    if brand.token("bg") not in day:
        raise BrandError("tokens.css has no %s; run petals tokens" % brand.token("bg"))
    first = [brand.token(role) for role in _FIRST if brand.token(role) in day]
    tokens, night = {}, {}
    for name in first + [n for n in day if n not in first]:
        tokens.setdefault(day[name], name)
        night.setdefault(day[name], late[name])
    corner = re.fullmatch(r"([0-9.]+)px", light.get(brand.prefix + "radius-lg", "0px"))
    return Palette(tokens, night, day[brand.token("bg")], bool(brand.dark_selectors), min(0.5, float(corner.group(1)) / APP) if corner else 0, _panel(brand, day, late))


def _panel(brand, day, late):
    text, surface = brand.token("text"), brand.token("surface")
    if text not in day or surface not in day:
        return None
    # a colour made for a status is no logo's, but an ink may also tell of errors
    status = {values.get(brand.prefix + role) for role in ("error", "success", "warning", "info") for values in (day, late)}
    inks = []
    for values in (day, late):
        ink, ground = values[text], values[surface]
        if colour.contrast(ink, ground) < VISIBLE:
            words = [fg for (fg, bg), kind in brand.pairs.items() if bg == ground and kind == "reading" and fg not in status]
            ink = max(words, key=lambda fg: colour.contrast(fg, ground), default="")
        inks.append(ink)
    return None if inks == [day[text], late[text]] else (surface, *inks)


# ---- what would let people down -----------------------------------------------------------------------

def problems(svg, colours):
    """Each reason this drawing cannot be the mark, in words that say where."""
    try:
        drawn = drawing.read(svg)
    except drawing.NotClean as why:
        return [str(why)]
    out, grid = [], drawn.grid
    inks = sorted({c for s in drawn.shapes for c in (s.fill, s.stroke) if c != "NONE"})
    strange = [c for c in inks if c not in colours.tokens]
    if strange:
        out.append("%s is not a colour of the brand; it has %s" % (", ".join(strange), ", ".join("%s (%s)" % (c, n) for c, n in colours.tokens.items())))
    reach = [(p, s.width / 2 if s.stroke != "NONE" else 0) for s in drawn.shapes for run in s.lines for p in run]
    if any(min(p) - r < -0.01 or max(p) + r > grid + 0.01 for p, r in reach):
        out.append("it runs outside its square of %g, where it is cut off" % grid)
    share = 1 if _own_tile(drawn) else INSET
    pixel = grid / (TAB * share)
    for thin in drawing.thin(drawn, TAB * share):
        if thin.length > TIP:
            out.append("%s around %g,%g is thinner than a pixel in a browser tab; a line or gap needs %.1f units there"
                       % ("something %s" % thin.colour if thin.colour else "a gap", *thin.at, pixel))
    if not strange:
        out += _faint(drawn, colours)
    return out


def _faint(drawn, colours):
    """A colour on the page must show against the page. One that only sits on
    other colours must show against at least one of them, and on a mark that
    brings its own ground every colour does."""
    touching = drawing.borders(drawn, TAB * 2)
    if _own_tile(drawn):
        touching = {ink: beside - {""} or beside for ink, beside in touching.items()}
    out = []
    for when, shown in (("day", {c: c for c in colours.tokens}), ("night", colours.night))[:2 if colours.dark else 1]:
        page = shown[colours.ground]
        for ink, beside in sorted(touching.items()):
            against = [page] if "" in beside else [shown[c] for c in sorted(beside)]
            best = max((colour.contrast(shown[ink], c), c) for c in against)
            if best[0] < VISIBLE:
                out.append("%s (%s) is %.1f:1 against %s by %s; a logo needs %g:1" % (ink, colours.tokens[ink], best[0], "the page" if "" in beside else best[1], when, VISIBLE))
    return out


def idea(svg):
    """What the drawing says it shows, in the words of its <desc>."""
    return drawing.read(svg).idea


def _own_tile(drawn):
    """Whether the drawing brings its own ground: its first shape is filled and
    spans the whole square."""
    first = drawn.shapes[0]
    points = [p for run in first.lines for p in run]
    return first.fill != "NONE" and all(abs(min(p[k] for p in points)) < 0.01 and abs(max(p[k] for p in points) - drawn.grid) < 0.01 for k in (0, 1))


# ---- the files made from the drawing --------------------------------------------------------------------

def night(svg, colours):
    return _HEX.sub(lambda m: colours.night.get(m.group(0).upper(), m.group(0)), svg)


def tile(svg, colours):
    """The mark on the page's colour, for a browser tab or a home screen."""
    drawn = drawing.read(svg)
    if _own_tile(drawn):
        return svg
    root = _ROOT.match(svg).group(0)
    kept = " ".join(re.findall(r'\b(?:fill|stroke|stroke-width|stroke-linecap|stroke-linejoin|stroke-miterlimit|fill-rule)="[^"]*"', root))
    inner = re.sub(r"</svg>\s*\Z", "", svg[len(root):]).strip()
    g, edge = drawn.grid, drawn.grid * (1 - INSET) / 2
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {g:g} {g:g}">\n  <rect width="{g:g}" height="{g:g}" rx="{r:g}" fill="{ground}"/>\n'
            '  <g transform="translate({e:g} {e:g}) scale({s:g})"{kept}>\n    {inner}\n  </g>\n</svg>\n').format(
                g=g, r=round(g * colours.corner, 2), ground=colours.ground, e=round(edge, 3), s=INSET, kept=" " + kept if kept else "", inner=inner)


def wordmark(word, colours, brand, name):
    """The name as a drawing, in the brand's text colour. word is outlines.word's."""
    ink = next(c for c, token in colours.tokens.items() if token == brand.token("text"))
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %g %g" role="img" aria-label="%s">\n  <path fill="%s" d="%s"/>\n</svg>\n' % (
        word.width, word.height, html.escape(name, quote=True), ink, word.d)


def derived(path, svg, colours):
    """{path: svg} of every file that follows from this one."""
    stem = path[:-len(".svg")]
    out = {}
    if path.endswith("-mark.svg"):
        out[stem[:-len("-mark")] + "-favicon.svg"] = _noted(tile(svg, colours), path)
        if colours.dark:
            out[stem[:-len("-mark")] + "-favicon-night.svg"] = _noted(night(tile(svg, colours), colours), path)
    if path.endswith("-wordmark.svg") and colours.panel:
        surface, *inks = colours.panel
        if not all(inks):
            raise BrandError("colors.md pairs no words with %s, and the page's text cannot be read on it; add the pair to Contrast Pairings" % surface)
        for ending, ink in zip(("", "-night") if colours.dark else ("",), inks):
            out[stem + "-on-surface%s.svg" % ending] = _noted(_HEX.sub(ink, svg), path)
    if colours.dark:
        out[stem + "-night.svg"] = _noted(night(svg, colours), path)
    return out


def _noted(svg, path):
    root = _ROOT.match(svg).group(0)
    return "%s\n  <!-- made by petals marks from %s; change that file and run it again -->%s" % (root, path.split("/")[-1], svg[len(root):])


# ---- what the brand says of it --------------------------------------------------------------------------

_MARK = " <!-- generated -->"


def section(slug, svg, colours, smallest):
    """identity.md's Marks section, measured from the drawing the owner chose.
    smallest is the least height of the wordmark, in pixels."""
    drawn = drawing.read(svg)
    inks = [colours.tokens[c] for c in colours.tokens if any(c in (s.fill, s.stroke) for s in drawn.shapes)]
    widths = sorted({round(s.width, 2) for s in drawn.shapes if s.stroke != "NONE"})
    built = "The mark is drawn on a square of %g units, in %s. %s" % (drawn.grid, _listed("`%s`" % i for i in inks),
                                                                  "Its lines are %s units wide." % _listed("%g" % w for w in widths) if widths else "It is made of filled shapes, with no lines.")
    rows = [("mark", "Beside the name, or alone where the name is already said", _listed(inks), "%dpx" % TAB, "a quarter of its width"),
            ("favicon", "Browser tab and home screen", _listed(inks), "%dpx" % TAB, "none; the tile holds it"),
            ("wordmark", "The name, wherever it stands as a logo", "text", "%dpx high" % smallest, "half its height")]
    if colours.panel:
        rows.append(("wordmark-on-surface", "The name on %s" % colours.panel[0], colours.tokens[colours.panel[1]], "%dpx high" % smallest, "half its height"))
    said = ["## Marks", "", "| File | Use | Ink | Smallest size | Clear space |", "|------|-----|-----|---------------|-------------|"]
    said += ["| assets/%s-%s.svg | %s | %s | %s | %s |%s" % (slug, kind, use, ink.replace("`", ""), size, clear, _MARK) for kind, use, ink, size, clear in rows]
    said += [""] + (["The idea: %s" % drawn.idea, ""] if drawn.idea else []) + [built + " A new icon or a product's mark is built the same way." + _MARK, ""]
    said += ["- %s%s" % (rule, _MARK) for rule in
             (("On a dark surface use the file ending in -night.",) if colours.dark else ()) + (
                 ("On `%s` use the wordmark ending in -on-surface, and the favicon in place of the mark: it brings its own ground." % colours.panel[0],) if colours.panel else ()) + (
                 "Never stretch, turn, outline, shade or recolour a logo file.", "Never set the name in another face and call it the logo.", "Never draw the mark again by hand; place the file.")]
    return "\n".join(said) + "\n"


def _listed(words):
    words = list(words)
    return words[0] if len(words) == 1 else "%s and %s" % (", ".join(words[:-1]), words[-1])


def with_section(identity, text):
    """identity.md with the Marks section in it, before its notes."""
    at = re.search(r"^## Notes\b", identity, re.M)
    return identity[:at.start()] + text + "\n" + identity[at.start():] if at else identity.rstrip("\n") + "\n\n" + text

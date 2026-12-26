"""Inventing a brand: one direction request becomes a full design system.

When a project has no brand, the agent drafts three short directions from the owner's brief
(docs/plans/2026-11-11-invent-a-brand.md). This script does the arithmetic for one of them, once
and exactly: every colour role in a light and a dark theme, the contrast pairs the brand will
document, and the type, spacing, radius and motion scales. There are no preset palettes: the page,
the main colour and the second colour are the request's own, any colour at all, and the rules
below work out the rest around them.

  petals system <request.json>   print the system as JSON on stdout

The request is one JSON object, every field required:
  name       as its owner writes it; the token prefix is its letters and digits in lowercase ASCII
  key        the main colour. {"hex": "#RRGGBB", "night": "#RRGGBB"}: this colour, and by night
             that one. Without a night, it stays, or takes a shade that shows where it would
             melt into the night page.
             {"hue": <0 to 360>}: a hue of the familiar colour wheel (HSL), 0 red, 120 green,
             240 blue. {"hex": "#RRGGBB", "hold": "exact" | "bounded" | "flexible"}: the owner's
             own colour, and how far it may move; bounded needs "within", a CIEDE2000 distance
  accent     the second colour, {"hex": "#RRGGBB", "night": "#RRGGBB"} or {"hue": <0 to 360>}
  page       {"day": "#RRGGBB", "night": "#RRGGBB"}: the page's own colour. Without a night, a
             dark page stays as it is and a light one gets a dark page of its hue
  loudness   quiet | balanced | loud     how saturated the palette is, and how far the type steps
  contrast   standard | high             the floors below
  shape      sharp | soft | round        the radius scale
  density    compact | roomy             the spacing unit, line heights and motion durations
  faces      {"heading": <family>, "body": <family>, "code": <family>}: open-licensed families
             from data/fonts.tsv, so every weight the system asks for exists
Two more may be given:
  text       standard | large: body text of 16px or 18px, for readers who need it bigger
  idea       one sentence: what this direction says the product is. The owner reads it beside
             the page, and it opens DESIGN.md
A bad request exits 2 with one line naming the field and why. A request whose rules cannot all
hold (a role no shade of which reaches its floor) exits 1 naming the role. At standard contrast
black or white can be read on any page, so that happens at high contrast only.

The rules the arithmetic holds:
  contrast   WCAG 2.x, from colour.py, which the check uses too. Floors by class:
               standard  reading 4.5:1, large 3:1
               high      reading 7:1, large 4.5:1
             Text, soft text, words in the primary colour and the status colours are reading
             pairs on bg and surface; text on a primary fill (on-primary) is reading: bg or
             text when one reaches the floor, else a shade pushed toward white or black. On a seed
             that keeps its value no colour may reach 7:1; then the pair is large, which white or
             black always reaches. The primary and the accent are measured where they stand: reading, large, or decorative, for fills and marks.
  the page   its own lightness says which way ink goes: darker on a page that black reads best on,
             lighter on the others. The day page may be dark, and the night page light. The
             surface is the page a step lighter, or darker where there is no room; the border is
             the page a step toward the ink; text is ink with a trace of the page's hue.
  the seed   exact: the seed is the primary in both themes, never changed. When it cannot be
             words on bg or surface, it keeps its role for fills and marks, and words in the
             primary colour take a derived shade, primary-text, in both themes (where the seed
             passes, primary-text is the seed). bounded: the primary moves along its lightness
             no further than "within" from the seed; when that cannot reach the floor it stays
             the seed and takes primary-text as an exact seed does. flexible: the seed is where
             the lightness walk starts.
  a hue      starts at the loudness's chroma and moves in lightness until it carries words (the
             primary) or large type (the accent). Orange, yellow and lime turn brown or olive on
             the way (NAMED_FROM), so there the colour stays as light as its name needs, for
             fills and marks, and words in the primary take primary-text.
  apart      primary, accent and the four status colours should look different in both themes, and
             the first two should show on the page. Those two are the request's. Each status is
             placed ALIKE from the ones before it (colour.py; the measure and the limit come from
             the owner's verdicts in docs/research/telling-colours-apart.md), or as far as it goes.
             A pair that ends up closer is listed under "look": people may take the two for one
             colour, so look at it, and always give a status an icon or a word too. A status colour
             starts at the hue its meaning carries (error red, warning amber, success green, info
             blue) and turns no more than 12 degrees from it, or moves up to 0.08 further from the
             background in lightness: larger moves got more pairs past ALIKE, but turned error peach
             and info purple. The receipt says how far.
  determinism  the same request prints the same bytes: no clock, no randomness, a fixed walk.

How a colour is found: OKLCH (a perceptual lightness, chroma, hue space) gives each role a start;
the walk changes only the lightness, in steps of 0.002, toward the dark end on a light page and
the light end on a dark one, keeping the hue and as much chroma as sRGB allows, and takes the
first hex that meets every floor. Every check runs on the final six-digit hex. A colour whose
chroma did not fit sRGB says so in the receipt.

The scales: type steps from a 16px body by a ratio (quiet 1.2, balanced 1.25, loud 1.333), with
line heights by density; spacing is multiples of 4px (compact on a 4px unit, roomy on 8px), as
the check's spacing rule wants; the radius scale by shape; motion durations by density, with one
easing that settles and never overshoots. Headings take the weight nearest to 500, 600 or 700
(quiet, balanced, loud) that their face ships; body text takes 400, and 600 for emphasis. Shadows
take the tint of the text on a light page and of the background on a dark one.

The output: name, prefix, the request, floors, look, light and dark palettes (the roles
colors.md names, plus on-primary and, when needed, primary-text), pairs as
{fg, bg, theme, class, ratio} with role names, the type, space, radius, stroke, shadow, layout
and motion scales, the faces with the weights to load, and a receipt of every seed, hold and value
a rule moved, with why.
"""
import json
import math
import re
import unicodedata
from collections import namedtuple
from functools import lru_cache

from .colour import ALIKE, apart, contrast, delta_e, fit, hex_to_oklch, luminance, rgb, wheel_to_oklch_hue

FLOORS = {"standard": {"reading": 4.5, "large": 3.0}, "high": {"reading": 7.0, "large": 4.5}}
ROUNDING = 0.005  # the chroma a six-digit hex may lose without it being a loss
STEP = 0.002  # one step of the lightness walk, in OKLCH lightness

FIELDS = ["name", "key", "accent", "page", "loudness", "contrast", "shape", "density", "faces"]
TEXT = {"standard": 16, "large": 18}  # body text in px
OPTIONAL = ("text", "idea")
CHOICES = {
    "loudness": ["quiet", "balanced", "loud"],
    "contrast": ["standard", "high"],
    "shape": ["sharp", "soft", "round"],
    "density": ["compact", "roomy"],
}
THEMES = ("light", "dark")
# What the ink does on a page: on a light one it goes darker, on a dark one lighter.
AWAY = {"light": -1, "dark": 1}

# How the rest of the page follows from its own colour. A surface and a border
# stand off it by a contrast, so the step is as visible on black as on cream.
SURFACE_STEP = 1.09
BORDER_STEP = 1.45
INK_START = {"light": {"text": 0.25, "text-soft": 0.50}, "dark": {"text": 0.94, "text-soft": 0.76}}
INK_TINT = {"text": 1.75, "text-soft": 2.25}  # times the page's chroma, up to TINT
TINT = 0.03
GREY = 0.004  # under this chroma a colour has no hue worth keeping
NIGHT = 0.18  # the lightness of a night page nobody named
COLOUR_START = {"light": 0.55, "dark": 0.74}
# OKLCH chroma by loudness, for a primary or an accent from a hue, and the status colours.
CHROMA = {"quiet": 0.07, "balanced": 0.12, "loud": 0.17}
STATUS_CHROMA = {"quiet": 0.09, "balanced": 0.13, "loud": 0.16}
# The hue each status meaning carries, on the familiar wheel.
STATUS_HUE = {"error": 0, "warning": 40, "success": 130, "info": 210}
STATUS = ["error", "warning", "success", "info"]
STATUS_TURN = 12  # how far a status hue may turn from its meaning, in OKLCH degrees
# Orange, yellow and lime are light, strong colours: darker, people call them
# brown or olive; weaker, sand. (OKLCH hue, least lightness, times the chroma),
# read off the names the xkcd colour survey collected (222,500 sessions); straight
# lines between, and outside it no limit.
NAMED_FROM = ((35, 0.55, 1.0), (42, 0.63, 1.0), (55, 0.69, 1.1), (73, 0.79, 1.3), (94, 0.86, 1.45), (103, 0.90, 1.45),
              (116, 0.90, 1.45), (121, 0.86, 1.45), (130, 0.76, 1.4), (137, 0.55, 1.0))

TYPE_RATIO = {"quiet": 1.2, "balanced": 1.25, "loud": 1.333}
RADIUS = {"sharp": [0, 2, 4, 6], "soft": [2, 4, 8, 12], "round": [4, 8, 16, 24]}

FACES = ("heading", "body", "code")
HEADING_WEIGHT = {"quiet": 500, "balanced": 600, "loud": 700}
FALLBACK = {"Serif": "Georgia, serif", "Monospace": "ui-monospace, monospace"}

# One family of data/fonts.tsv; upright and italic are weights cells, "100..900" or "400,700".
Family = namedtuple("Family", "name category upright italic")


class RequestError(Exception):
    """The request breaks the interface; the message names the field."""

    def __init__(self, field, why):
        super().__init__("%s: %s" % (field, why))


class RuleError(Exception):
    """The rules cannot all hold for this request."""


# ---- the walk -------------------------------------------------------------------------------------

def side_of(page):
    """"light" when black reads best on this page, else "dark"."""
    return "light" if contrast("#000000", page) >= contrast("#FFFFFF", page) else "dark"


def walk(start, side, ok, limit=None, extra=0):
    """Walk an OKLCH colour's lightness away from a page of this side ("light" goes darker,
    "dark" lighter), from its own value, and
    return the first hex for which ok(hex) holds, then `extra` steps further while ok still holds.
    limit(hex) false stops the walk. None when no lightness passes."""
    L0, C, h = start
    d = AWAY[side]
    steps = int(math.ceil((L0 if d < 0 else 1 - L0) / STEP))
    for i in range(steps + 1):
        hx = _hex(L0 + d * i * STEP, C, h)
        if limit is not None and not limit(hx):
            return None
        if ok(hx):
            if extra:
                j = i + extra
                further = _hex(L0 + d * j * STEP, C, h)
                while not ok(further) and j < steps:
                    j += 1
                    further = _hex(L0 + d * j * STEP, C, h)
                return further if ok(further) else hx
            return hx
    return None


@lru_cache(maxsize=65536)  # the walks go over the same steps again and again
def _hex(L, C, h):
    return fit(L, C, h).hex


def named_from(hue):
    """(the least lightness, the times the chroma) at which people call this
    OKLCH hue by its own name."""
    for (h0, *low), (h1, *high) in zip(NAMED_FROM, NAMED_FROM[1:]):
        if h0 <= hue <= h1:
            return tuple(a + (b - a) * (hue - h0) / (h1 - h0) for a, b in zip(low, high))
    return 0.0, 1.0


def floor_ok(floor, *bgs):
    return lambda hx: all(contrast(hx, b) >= floor for b in bgs)


def _clear(cand, pal, others):
    """How far a candidate, one hex for each theme, stays from the nearest of
    these roles. Less than 0 when a theme has no candidate."""
    return min(apart(cand[t], pal[t][o]) if cand[t] else -1 for t in THEMES for o in others)


def fmt(r):
    return "%.2f:1" % r


# ---- the request ----------------------------------------------------------------------------------

def _letters(name):
    """What a CSS variable can hold of a name: "Blåbær Øl" gives "blabaerol"."""
    plain = unicodedata.normalize("NFKD", name.lower().replace("ø", "o").replace("æ", "ae"))
    return re.sub(r"[^a-z0-9]", "", plain)


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def families(table):
    """data/fonts.tsv as {lowercase name: Family}."""
    rows = [line.split("\t") for line in table.split("\n") if line and not line.startswith("#")]
    return {row[0].lower(): Family(*row) for row in rows}


def ships(cell, want):
    """The weight nearest to this one that a weights cell holds, or None."""
    if ".." in cell:
        low, high = cell.split("..")
        return min(max(want, int(low)), int(high))
    return min((int(w) for w in cell.split(",") if w), key=lambda w: (abs(w - want), w), default=None)


def _hex_of(field, value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
        raise RequestError(field, "must be a six-digit hex such as #2F6B4F")
    return value.upper()


def _colour(field, given, also=()):
    """{"hex"} or {"hue"}, checked; `also` names what else may stand beside a hex."""
    if not isinstance(given, dict):
        raise RequestError(field, "must be an object: {\"hex\"} or {\"hue\"}")
    if ("hue" in given) == ("hex" in given):
        raise RequestError(field, "gives both a hue and a hex; give one" if "hex" in given else "needs a hex or a hue")
    kind = "hue" if "hue" in given else "hex"
    extra = sorted(set(given) - {kind, *(("night", *also) if kind == "hex" else ())})
    if extra:
        raise RequestError("%s.%s" % (field, extra[0]), "does not go with a %s here" % kind)
    if kind == "hex":
        return {k: _hex_of("%s.%s" % (field, k), given[k]) for k in ("hex", "night") if k in given}
    if not is_number(given["hue"]) or not 0 <= given["hue"] <= 360:
        raise RequestError(field + ".hue", "must be a number from 0 to 360")
    return {"hue": given["hue"]}


def _key(given):
    """The main colour. Only the owner's own colour carries a hold."""
    out = _colour("key", given, also=("hold", "within"))
    if "within" in given and given.get("hold") != "bounded":
        raise RequestError("key.within", "applies to a bounded hold only")
    if "hold" in given:
        if "night" in given:
            raise RequestError("key.night", "the owner's own colour is held by day and by night")
        if given["hold"] not in ("exact", "bounded", "flexible"):
            raise RequestError("key.hold", "must be exact, bounded or flexible (got %s)" % json.dumps(given["hold"]))
        out["hold"] = given["hold"]
    if out.get("hold") == "bounded":
        if "within" not in given:
            raise RequestError("key.within", "a bounded hold needs the CIEDE2000 distance the seed may move")
        if not is_number(given["within"]) or given["within"] <= 0:
            raise RequestError("key.within", "must be a positive number (a CIEDE2000 distance)")
        out["within"] = given["within"]
    return out


def _page(given):
    if not isinstance(given, dict) or "day" not in given or not set(given) <= {"day", "night"}:
        raise RequestError("page", "must be an object: {\"day\": a hex, \"night\": a hex}; the night may be left out")
    return {when: _hex_of("page." + when, given[when]) for when in ("day", "night") if when in given}


def parse_request(text, known):
    """The request, checked. known is what families() returns."""
    try:
        req = json.loads(text)
    except ValueError as exc:
        raise RequestError("request", "not valid JSON (%s)" % exc) from exc
    if not isinstance(req, dict):
        raise RequestError("request", "must be a JSON object")
    for k in req:
        if k not in FIELDS and k not in OPTIONAL:
            raise RequestError(k, "not a field of a direction request (fields: %s)" % ", ".join([*FIELDS, *OPTIONAL]))
    for k in FIELDS:
        if k not in req:
            raise RequestError(k, "missing")
    name = req["name"]
    if not isinstance(name, str) or name != name.strip() or not re.fullmatch(r"[^|<>{}\x00-\x1f]{1,60}", name):
        raise RequestError("name", "must be one line of at most 60 characters, without | < > { or }")
    if not _letters(name):
        raise RequestError("name", "needs a letter from a to z or a digit in it, to start the design tokens with")
    for k, allowed in CHOICES.items():
        if req[k] not in allowed:
            raise RequestError(k, "must be %s or %s (got %s)" % (", ".join(allowed[:-1]), allowed[-1], json.dumps(req[k])))
    out = {"name": name, "key": _key(req["key"]), "accent": _colour("accent", req["accent"]), "page": _page(req["page"])}
    for k in CHOICES:
        out[k] = req[k]
    faces = req["faces"]
    if not isinstance(faces, dict) or set(faces) != set(FACES):
        raise RequestError("faces", "must name a family for each of heading, body and code")
    for role in FACES:
        if not isinstance(faces[role], str) or faces[role].lower() not in known:
            raise RequestError("faces." + role, "%s is no open-licensed family petals knows (data/fonts.tsv)" % json.dumps(faces[role]))
        if known[faces[role].lower()].upright == "":
            raise RequestError("faces." + role, "%s ships no upright style" % faces[role])
    if "text" in req:
        if req["text"] not in TEXT:
            raise RequestError("text", "must be %s (got %s)" % (" or ".join(TEXT), json.dumps(req["text"])))
        out["text"] = req["text"]
    if "idea" in req:
        if not isinstance(req["idea"], str) or not re.fullmatch(r"[^|<>{}\x00-\x1f]{1,300}", req["idea"].strip()):
            raise RequestError("idea", "must be one line of at most 300 characters, without | < > { or }")
        out["idea"] = req["idea"].strip()
    out["faces"] = {role: known[faces[role].lower()]._asdict() for role in FACES}
    return out


# ---- the system -----------------------------------------------------------------------------------

def _night(day):
    """The night page when only a day page is given."""
    if side_of(day) == "dark":
        return day
    _, C, h = hex_to_oklch(day)
    return _hex(NIGHT, min(C, TINT) if C >= GREY else 0.0, h)


def build(req):
    floors = FLOORS[req["contrast"]]
    reading, large = floors["reading"], floors["large"]
    receipt = []
    pal = {t: {} for t in THEMES}

    def note(role, theme, frm, to, why, chroma=0.0):
        """chroma is what was asked for; the receipt says when sRGB holds less."""
        held = hex_to_oklch(to)[1]
        if chroma - held > ROUNDING:
            why += "; sRGB holds %.3f of the %.3f chroma asked for at this lightness" % (held, chroma)
        receipt.append({"role": role, "theme": theme, "from": frm, "to": to, "why": why})

    # the page is the request's; the surface, the border and the ink follow from it
    page = req["page"]
    pal["light"]["bg"], pal["dark"]["bg"] = page["day"], page.get("night") or _night(page["day"])
    if "night" not in page:
        note("bg", "dark", page["day"], pal["dark"]["bg"], "no night page given; the day page is dark already, so it stays" if pal["dark"]["bg"] == page["day"]
             else "no night page given; a dark page in the hue of the day page")
    side = {t: side_of(pal[t]["bg"]) for t in THEMES}
    moved = {t: "darkened" if side[t] == "light" else "lightened" for t in THEMES}
    for t in THEMES:
        bg = pal[t]["bg"]
        L, C, h = hex_to_oklch(bg)
        C = C if C >= GREY else 0.0
        ink = "#000000" if side[t] == "light" else "#FFFFFF"
        surfaces = [walk((L, C, h), to, floor_ok(SURFACE_STEP, bg)) for to in ("dark", "light")]
        surface = next((x for x in surfaces if x and min(contrast(ink, bg), contrast(ink, x)) >= reading), None)
        if surface is None:
            raise RuleError("no text reaches %s:1 on the page %s; a lighter or a darker page can carry it" % (reading, bg))
        pal[t]["surface"] = surface
        pal[t]["border"] = walk((L, max(C, min(1.75 * C, TINT)), h), side[t], floor_ok(BORDER_STEP, bg))
        for role in ("text", "text-soft"):
            start = (INK_START[side[t]][role], min(INK_TINT[role] * C, TINT), h)
            first = _hex(*start)
            pal[t][role] = walk(start, side[t], floor_ok(reading, bg, pal[t]["surface"]))
            if pal[t][role] != first:
                note(role, t, first, pal[t][role], "%s to reach the %s:1 reading floor on bg and surface (now %s on bg)"
                     % (moved[t], reading, fmt(contrast(pal[t][role], bg))))

    def from_hue(role, hue, ok, floor):
        """This hue in both themes at the loudness's chroma, walked until ok, or
        left where people still call it by its name."""
        h = wheel_to_oklch_hue(hue)
        least, stronger = named_from(h)
        chroma = CHROMA[req["loudness"]] * stronger
        for t in THEMES:
            start = (max(COLOUR_START[side[t]], least), chroma, h)
            first, asked = _hex(*start), "from wheel hue %s at %s chroma; " % (hue, req["loudness"])
            hx = walk(start, side[t], ok[t])
            if hx != first and hex_to_oklch(hx)[0] < least - STEP:
                pal[t][role] = first
                note(role, t, first, first, asked + "dark enough for %s (%s) people would call it another colour, so it stays this light, for fills and marks" % (floor, hx), chroma)
                continue
            pal[t][role] = hx
            note(role, t, first, hx, asked + ("%s to carry %s on bg and surface (now %s on bg)" % (moved[t], floor, fmt(contrast(hx, pal[t]["bg"])))
                                              if hx != first else "carries %s where it starts (%s on bg)" % (floor, fmt(contrast(hx, pal[t]["bg"])))), chroma)

    def by_night(role, given):
        """A colour chosen for the direction, by night: the one it names, or
        itself, or where that would melt into the night page, the first shade of
        it that shows there."""
        if "night" in given:
            return given["night"]
        hx, day, night = given["hex"], pal["light"]["bg"], pal["dark"]["bg"]
        if night == day or apart(hx, night) >= ALIKE:
            return hx
        lifted = walk(hex_to_oklch(hx), side["dark"], floor_ok(large, night, pal["dark"]["surface"]))
        if lifted is None:
            return hx
        note(role, "dark", hx, lifted, "%s from the day's colour, which hardly shows on the night page (now %s on bg)" % (moved["dark"], fmt(contrast(lifted, night))))
        return lifted

    # the primary
    key = req["key"]
    words = {t: floor_ok(reading, pal[t]["bg"], pal[t]["surface"]) for t in THEMES}
    if "hue" in key:
        from_hue("primary", key["hue"], words, "words")
    else:
        hold = key.get("hold")
        seeds = {"light": key["hex"], "dark": key["hex"] if hold else by_night("primary", key)}
        held = "seed held %s%s" % (hold, " within %s" % key["within"] if hold == "bounded" else "") if hold else "the direction's own colour"
        for t in THEMES:
            seed = seeds[t]
            sl = hex_to_oklch(seed)
            if words[t](seed):
                pal[t]["primary"] = seed
                note("primary", t, seed, seed, "%s; it meets the %s:1 reading floor on bg and surface as it is (%s on bg)"
                     % (held, reading, fmt(contrast(seed, pal[t]["bg"]))))
                continue
            hx = None
            if hold == "flexible":
                hx = walk(sl, side[t], words[t])
            elif hold == "bounded":
                hx = walk(sl, side[t], words[t], limit=lambda c, seed=seed: delta_e(c, seed) <= key["within"])
            if hx is not None:
                pal[t]["primary"] = hx
                note("primary", t, seed, hx, "%s; %s from %s to %s to reach the %s:1 reading floor on bg and surface (now %s on bg, %.2f from the seed)"
                     % (held, moved[t], seed, hx, reading, fmt(contrast(hx, pal[t]["bg"])), delta_e(hx, seed)), sl[1])
            else:
                pal[t]["primary"] = seed
                note("primary", t, seed, seed, "%s; at %s on bg it cannot carry words%s, so it keeps its role for fills and marks"
                     % (held, fmt(contrast(seed, pal[t]["bg"])),
                        " within the bound" if hold == "bounded" else ""))
    if not all(words[t](pal[t]["primary"]) for t in THEMES):
        for t in THEMES:
            p = pal[t]["primary"]
            if words[t](p):
                pal[t]["primary-text"] = p
                note("primary-text", t, p, p, "words in the primary colour use the primary itself in this theme (%s on bg)" % fmt(contrast(p, pal[t]["bg"])))
            else:
                hx = walk(hex_to_oklch(p), side[t], words[t])
                pal[t]["primary-text"] = hx
                note("primary-text", t, p, hx, "words in the primary colour take this shade of it, %s to reach the %s:1 reading floor on bg and surface (now %s on bg)"
                     % (moved[t], reading, fmt(contrast(hx, pal[t]["bg"]))))

    # on-primary: the text on a primary fill
    on_class = {}
    for t in THEMES:
        p = pal[t]["primary"]
        best = max((pal[t]["bg"], pal[t]["text"]), key=lambda c: contrast(c, p))
        if contrast(best, p) >= reading:
            name = "bg" if best == pal[t]["bg"] else "text"
            pal[t]["on-primary"] = best
            on_class[t] = "reading"
            note("on-primary", t, None, best, "text on a primary fill takes %s, %s on the primary" % (name, fmt(contrast(best, p))))
            continue
        # neither neutral reaches the floor: walk each, the better first, further from the
        # primary, toward white or black ("dark" walks toward white, "light" toward black)
        found = None
        for c in sorted((pal[t]["bg"], pal[t]["text"]), key=lambda c: -contrast(c, p)):
            found = walk(hex_to_oklch(c), "dark" if luminance(c) > luminance(p) else "light", lambda x, p=p: contrast(x, p) >= reading)
            if found is not None:
                pal[t]["on-primary"] = found
                on_class[t] = "reading"
                note("on-primary", t, c, found, "text on a primary fill: no neutral reaches %s:1 on the primary, so this shade is pushed to %s"
                     % (reading, fmt(contrast(found, p))))
                break
        if found is not None:
            continue
        hx = max(("#FFFFFF", "#000000"), key=lambda c: contrast(c, p))
        if contrast(hx, p) < large:
            raise RuleError("no text colour reaches %s:1 on the primary %s" % (large, p))
        pal[t]["on-primary"] = hx
        on_class[t] = "large"
        note("on-primary", t, None, hx, "text on a primary fill: no colour reaches the %s:1 reading floor on the primary; %s reaches %s, so a primary fill carries large and large type only"
             % (reading, hx, fmt(contrast(hx, p))))

    family = ["primary"] + (["primary-text"] if "primary-text" in pal["light"] else [])

    # the accent
    if "hue" in req["accent"]:
        from_hue("accent", req["accent"]["hue"], {t: floor_ok(large, pal[t]["bg"], pal[t]["surface"]) for t in THEMES}, "large type")
    else:
        for t in THEMES:
            hx = pal[t]["accent"] = req["accent"]["hex"] if t == "light" else by_night("accent", req["accent"])
            note("accent", t, hx, hx, "the direction's own colour (%s on bg, %.2f from the primary)" % (fmt(contrast(hx, pal[t]["bg"])), apart(hx, pal[t]["primary"])))

    # status colours: the hue of their meaning, turned or stepped a little to stand clear of the others
    schroma = STATUS_CHROMA[req["loudness"]]
    turns = [0]
    for d in range(6, STATUS_TURN + 1, 6):
        turns += [d, -d]
    tries = sorted(((abs(tn) / 6 + ex / 20, i, tn, ex) for i, tn in enumerate(turns) for ex in (0, 20, 40)))
    for s in STATUS:
        anchor = wheel_to_oklch_hue(STATUS_HUE[s])
        others = family + ["accent"] + [x for x in STATUS if x in pal["light"]]
        tried = []
        for _, _, tn, ex in tries:
            cand = {}
            for t in THEMES:
                cand[t] = walk((COLOUR_START[side[t]], schroma, (anchor + tn) % 360), side[t], words[t], extra=ex)
            tried.append((_clear(cand, pal, others), cand, tn, ex))
            if tried[-1][0] >= ALIKE:
                break
        _, cand, tn, ex = max(tried, key=lambda x: x[0])
        for t in THEMES:
            pal[t][s] = cand[t]
            near = min(others, key=lambda o: apart(cand[t], pal[t][o]))
            how = "at the hue of its meaning" if tn == 0 else "turned %+d degrees from the hue of its meaning" % tn
            if ex:
                how += ", %.2f further from the background in lightness" % (ex * STEP)
            note(s, t, None, cand[t], "%s; meets the %s:1 reading floor on bg and surface (%s on bg); nearest role %s at %.2f"
                 % (how, reading, fmt(contrast(cand[t], pal[t]["bg"])), near, apart(cand[t], pal[t][near])), schroma)

    # what the numbers cannot settle: two of these a person may take for one colour,
    # or a primary or an accent that hardly shows on the page
    roles = family + ["accent"] + STATUS
    look = [{"theme": t, "roles": [a, b], "apart": round(apart(pal[t][a], pal[t][b]), 1)} for t in THEMES
            for i, a in enumerate(roles) for b in roles[i + 1:] if {a, b} != {"primary", "primary-text"} and apart(pal[t][a], pal[t][b]) < ALIKE]
    look += [{"theme": t, "roles": [r, "bg"], "apart": round(apart(pal[t][r], pal[t]["bg"]), 1)} for t in THEMES
             for r in ("primary", "accent") if apart(pal[t][r], pal[t]["bg"]) < ALIKE]

    # the documented pairs
    pairs = []

    def pair(t, fg, bg, cls):
        pairs.append({"fg": fg, "bg": bg, "theme": t, "class": cls, "ratio": float("%.2f" % contrast(pal[t][fg], pal[t][bg]))})

    for t in THEMES:
        for fg in ("text", "text-soft"):
            for bg in ("bg", "surface"):
                pair(t, fg, bg, "reading")
        for fg in ("primary", "accent"):
            r = min(contrast(pal[t][fg], pal[t][x]) for x in ("bg", "surface"))
            for bg in ("bg", "surface"):
                pair(t, fg, bg, "reading" if r >= reading else "large" if r >= large else "decorative")
        if "primary-text" in pal[t]:
            for bg in ("bg", "surface"):
                pair(t, "primary-text", bg, "reading")
        pair(t, "on-primary", "primary", on_class[t])
        for s in ("error", "success", "warning", "info"):
            for bg in ("bg", "surface"):
                pair(t, s, bg, "reading")
    seen = {}
    for p in pairs:
        k = (pal[p["theme"]][p["fg"]], pal[p["theme"]][p["bg"]])
        if seen.setdefault(k, p["class"]) != p["class"]:
            raise RuleError("%s on %s would be documented as both %s and %s" % (k[0], k[1], seen[k], p["class"]))

    order = ["primary", "primary-text", "on-primary", "accent", "text", "text-soft", "bg", "surface", "border",
             "error", "success", "warning", "info"]
    palettes = {t: {r: pal[t][r] for r in order if r in pal[t]} for t in THEMES}

    # the faces: only weights each family ships
    faces = {}
    for role in FACES:
        family = Family(**req["faces"][role])
        wanted = {"heading": [HEADING_WEIGHT[req["loudness"]]], "body": [400, 600], "code": [400]}[role]
        faces[role] = {"family": family.name, "weights": sorted({ships(family.upright, w) for w in wanted}),
                       "italic": role == "body" and ships(family.italic, 400) == 400,
                       "fallback": FALLBACK.get(family.category, "system-ui, sans-serif")}

    # the scales
    ratio_t = TYPE_RATIO[req["loudness"]]
    compact = req["density"] == "compact"
    body_line = 1.45 if compact else 1.6
    head_line = 1.15 if compact else 1.2
    levels = [("h1", 4, head_line - 0.05), ("h2", 3, head_line), ("h3", 2, head_line),
              ("body", 0, body_line), ("small", -0.5, body_line - 0.05), ("caption", -1, body_line - 0.1)]
    base = TEXT[req.get("text", "standard")]
    type_scale = {"base": "%dpx" % base, "ratio": ratio_t,
                  "levels": [{"level": lv, "size": "%dpx" % math.floor(base * ratio_t ** e + 0.5), "line": round(ln, 2)}
                             for lv, e, ln in levels]}
    unit = 4 if compact else 8
    steps = [1, 2, 3, 4, 6, 8, 12, 16] if compact else [0.5, 1, 2, 3, 4, 6, 8, 12]
    names = ["2xs", "xs", "sm", "md", "lg", "xl", "2xl", "3xl"]
    space = {"unit": "%dpx" % unit, "scale": {n: "%dpx" % int(unit * s) for n, s in zip(names, steps)}}
    radius = {"radius-%s" % n: "%dpx" % v for n, v in zip(("xs", "sm", "md", "lg"), RADIUS[req["shape"]])}
    radius["radius-full"] = "999px"
    motion = {"ease": "cubic-bezier(0.2, 0, 0, 1)",
              "dur-micro": "0.1s" if compact else "0.15s",
              "dur-entrance": "0.2s" if compact else "0.3s",
              "stagger-step": "0.03s" if compact else "0.05s"}

    shadow = {}
    for t in THEMES:
        ink, strength = (pal[t]["text"], (0.08, 0.12, 0.16)) if side[t] == "light" else (_hex(0.13, 0.02, hex_to_oklch(pal[t]["bg"])[2]), (0.4, 0.5, 0.6))
        shadow[t] = {n: "%s rgba(%d, %d, %d, %s)" % (box, *rgb(ink), a)
                     for n, box, a in zip(("shadow-rest", "shadow-lift", "shadow-float"), ("0 1px 2px", "0 4px 16px", "0 12px 32px"), strength)}

    origin = [{"role": "seed", "theme": None, "from": key.get("hex"), "to": key.get("hex"),
              "why": "the owner's colour, hold %s%s" % (key["hold"], " within %s" % key["within"] if key["hold"] == "bounded" else "") if "hold" in key
              else "a colour chosen for this direction" if "hex" in key else "no colour given; the primary comes from wheel hue %s" % key["hue"]}]
    return {
        "name": req["name"],
        "prefix": "--%s-" % _letters(req["name"]),
        "request": req,
        "floors": floors,
        "look": look,
        "light": palettes["light"],
        "dark": palettes["dark"],
        "pairs": pairs,
        "type": type_scale,
        "space": space,
        "radius": radius,
        "stroke": {"stroke-hairline": "1px", "stroke-emphasis": "2px", "stroke-rule": "3px"},
        "shadow": shadow,
        "layout": {"container": "1120px" if compact else "1200px", "gutter": "16px" if compact else "24px", "measure": "65ch",
                   "breakpoints": {"narrow": "640px", "wide": "1024px"}},
        "motion": motion,
        "faces": faces,
        "receipt": origin + receipt,
    }

"""Keeping invented brands apart: whether directions are too alike to be a
choice, or too close to a project this person made lately. Pure: systems
(new_brand.py) and the history in, reasons out.

Two directions are too alike when
  - they set headings in one face, unless the owner settled on that face
  - a person may take their key colours for one (colour.ALIKE), unless both
    hold the owner's own colour
  - fewer than two of page, loudness, shape and density differ: one design in
    another key colour is no second option. Pages differ when nobody would take
    one for the other; two near-white pages are one page
A recent project is too close when it has the same heading face, or a key
colour like it with fewer than two of those four apart. Colour alone is
not held against a new project: twenty projects would use up every hue.
"""
import json

from . import colour

KEPT = 20
CHOICES = ("page", "loudness", "shape", "density")
# Pages closer than this look like one page. A whole page is easier to tell from
# another than two small marks are, so colour.ALIKE is too wide here. The near-white
# pages that made two brands siblings (tests/kill-test) lie 5 apart or less, and a
# pale blue or green page lies 9 or more from white. A dial.
ONE_PAGE = 7
APART = 2  # how many of CHOICES must differ; a dial, judged by the kill test


class HistoryError(Exception):
    """The history file is not one petals wrote."""


def record(system):
    """What the history keeps of a system."""
    asked = system["request"]
    return {"name": system["name"], "primary": system["light"]["primary"], "seed": asked["key"]["hex"] if "hold" in asked["key"] else "", "heading": system["faces"]["heading"]["family"],
            **{c: asked[c] for c in CHOICES if c != "page"}, "page": system["light"]["bg"]}


def parse_history(text):
    try:
        kept = json.loads(text)
    except ValueError as why:
        raise HistoryError("not valid JSON (%s)" % why) from why
    if not isinstance(kept, list) or any(not isinstance(x, dict) or set(x) != {"name", "primary", "seed", "heading", *CHOICES} for x in kept):
        raise HistoryError("not a list of directions as petals writes them")
    return kept


def remember(history, system):
    """The history with this system last; one entry a project, the last KEPT."""
    return ([x for x in history if x["name"] != system["name"]] + [record(system)])[-KEPT:]


def _same_choices(a, b):
    """The choices two directions share, when too few differ; else none."""
    shared = [c for c in CHOICES if (colour.apart(a[c], b[c]) < ONE_PAGE if c == "page" else a[c] == b[c])]
    return shared if len(CHOICES) - len(shared) < APART else []


def refusals(directions, history, fixed_face=""):
    """Why these cannot be shown, one line each. directions is {label: system}."""
    out = []
    made = [(label, record(system)) for label, system in directions.items()]
    for i, (name, a) in enumerate(made):
        for other, b in made[i + 1:]:
            both = "%s and %s" % (name, other)
            if _one_face(a, b, fixed_face):
                out.append("%s both set headings in %s. Give each its own heading face." % (both, a["heading"]))
            gap = colour.apart(a["primary"], b["primary"])
            if gap < colour.ALIKE and not (a["seed"] and a["seed"] == b["seed"]):
                out.append("%s have key colours a person may take for one (measure %.1f, look-alikes are under %d)." % (both, gap, colour.ALIKE))
            shared = _same_choices(a, b)
            if shared:
                out.append("%s share %s. Change one of them or more, so at least %d of %s differ." % (both, _listed(shared), APART, _listed(CHOICES)))
        for old in history:
            if old["name"] == a["name"]:
                continue
            if _one_face(a, old, fixed_face):
                out.append("%s sets headings in %s, as the recent project %s does." % (name, a["heading"], old["name"]))
            elif colour.apart(a["primary"], old["primary"]) < colour.ALIKE and _same_choices(a, old):
                out.append("%s has a key colour like the recent project %s, with the same %s." % (name, old["name"], _listed(_same_choices(a, old))))
    return out


def _one_face(a, b, fixed_face):
    return a["heading"] == b["heading"] and a["heading"].lower() != fixed_face.lower()


def _listed(words):
    return words[0] if len(words) == 1 else "%s and %s" % (", ".join(words[:-1]), words[-1])

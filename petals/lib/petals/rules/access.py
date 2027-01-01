"""access: what the source of a page shows about who can use it.

Each rule that locks a real person out when broken is an error in every stage.
An error message a screen reader cannot tie to its field is a warning: people
can still find it. Quoted markup is not judged, and neither is a tag whose attributes come
from {...props}, which the source does not show.
"""
import re
from collections import namedtuple

from .. import css
from ..findings import error, warning

_VISIBLE = re.compile(r"outline(?:-color|-style|-width)?|box-shadow|border(?:-.+)?|stroke(?:-width)?|background(?:-color)?|text-decoration(?:-.+)?|fill")
_OFF = re.compile(r"(?:none|0(?:px)?)(?:\s*!important)?$")
_FOCUSED = re.compile(r"(?<!\\):focus(?:-visible|-within)?(?![\w-])")
_NO_FIELD = ("hidden", "submit", "button", "reset", "image")
_Drawn = namedtuple("_Drawn", "selector block")


def check(subject):
    page = subject.page
    yield from _tags(page)
    yield from _focus(page)


# ---- tags -----------------------------------------------------------------------------------------

def _tags(page):
    tags = page.live_tags
    names = [t.name.lower() if page.kind != "script" else t.name for t in tags]
    labelled = {t.get("for", "htmlFor") for t in tags}
    wraps = []  # one entry per open <label>: whether it labels what it wraps
    undrawn = {s.start for s in page.inline_styles if any(d.name == "display" and d.value.strip() == "none" for d in s.declarations)}
    held = 0  # how many <template>s are open: a script fills in what an HTML one holds
    for i, (tag, name) in enumerate(zip(tags, names)):
        line = page.line(tag.start)
        if name == "label" and tag.closing:
            wraps = wraps[:-1]
        elif name == "template" and page.kind == "markup":
            held += -1 if tag.closing else 1
        elif name == "label":
            wraps.append(tag.get("for", "htmlFor") is None)
        if tag.closing or tag.spread:
            continue
        if name == "img" and tag.get("alt") is None:
            yield error("access/img-alt", line, "an image without alt text. Screen readers read out the file name; describe what it shows, or set "
                        "alt=\"\" for decoration.")
        elif name in ("input", "select", "textarea"):
            kind = (tag.get("type") or "").lower() if name == "input" else ""
            # nobody reaches a file field that is not drawn: a button with a name of its own opens it
            hidden = kind in _NO_FIELD or (kind == "file" and (_hidden(tag) or tag.start in undrawn))
            if not (hidden or any(wraps) or _named(tag) or (tag.get("id") and tag.get("id") in labelled)):
                yield error("access/unlabelled-field", line, "a form field without a label. A placeholder vanishes as people type; add a <label for>, "
                            "or aria-label.")
            if tag.name in ("input", "select", "textarea") and _wrong(tag) and tag.get("aria-describedby", "aria-errormessage") is None:
                yield warning("access/unexplained-error", line, "a field marked wrong with no message tied to it. Screen readers say \"invalid\" and not why; "
                              "point aria-describedby at the message.")
        elif name == "button" and not held and not tag.selfclosing and not _named(tag) and not _has_words(page, tags, names, i):
            if tags[i + 1].closing and any(map(_hidden, [tag] + [around for around, _ in page.around[tag.start]])):
                yield warning("access/unnamed-button", line, "an empty button in a part that starts hidden. petals cannot see whether a script names it before "
                              "it shows. If none does, add text, or aria-label.")
            else:
                yield error("access/unnamed-button", line, "a button with no name. Screen readers say only \"button\"; add text, or aria-label.")
        elif name in ("div", "span") and tag.get("onclick", "onClick", "@click", "on:click", "v-on:click") is not None:
            if tag.get("role") is None or tag.get("tabindex", "tabIndex") is None:
                yield error("access/fake-button", line, "a clickable <%s>. Keyboard users cannot reach or press it; use a <button>." % name)
        elif name == "meta" and (tag.get("name") or "").lower() == "viewport":
            why = _zoom_block((tag.get("content") or "").lower())
            if why:
                yield error("access/zoom-blocked", line, "the viewport blocks zooming (%s). People who need larger text cannot zoom in; remove it." % why)


def _hidden(tag):
    """Whether the source hides the tag outright; hidden={closed} may show it."""
    return "hidden" in tag.attributes and not tag.attributes["hidden"].braced


def _named(tag):
    return bool(tag.get("aria-label")) or tag.get("aria-labelledby", "title") is not None


def _wrong(tag):
    return (tag.get("aria-invalid") or "false").strip().strip("\"'").lower() != "false"


def _has_words(page, tags, names, at):
    """Whether anything between a button's tags gives it a name."""
    start = tags[at].end
    for tag, name in zip(tags[at + 1:], names[at + 1:]):
        if re.sub(r"&nbsp;|&#160;|\s", "", page.markup[start:tag.start]) or (name == "img" and tag.get("alt")) or _named(tag):
            return True
        if tag.closing and name == "button":
            return False
        start = tag.end
    return True  # its closing tag is not in this file


def _zoom_block(content):
    m = re.search(r"user-scalable\s*=\s*(?:no|0)\b", content)
    if m:
        return m.group(0)
    m = re.search(r"maximum-scale\s*=\s*([\d.]+)", content)
    return m.group(0) if m and float(m.group(1)) < 2 else ""


# ---- focus ----------------------------------------------------------------------------------------

def _focus(page):
    drawn = [_Drawn(s, b) for b in page.blocks if _draws(b) for s in b.selectors if _FOCUSED.search(s) and ":not(:focus-visible)" not in s]
    for block in page.blocks:
        if not _OFF.match(block.value("outline", "outline-style", "outline-width") or "") or _draws(block):
            continue
        for selector in block.selectors:
            if ":focus:not(:focus-visible)" in selector or re.search(r"::|:(?:before|after)\b", selector):
                continue  # a mouse click only, or a pseudo-element, which never has focus
            reaching = [d for d in drawn if _reaches(d.selector, selector, page.live_tags)]
            if not all(_beaten(d, selector, block) for d in reaching):
                continue
            state = next((s for b in page.blocks if _rings(b) for s in b.selectors if _adds_a_class(s, selector)), None)
            if state:
                yield warning("access/focus-removed", page.line(block.start), "focus outline removed on %s. %s draws one, and petals cannot see whether a script "
                              "adds that class on focus. If none does, draw a style with :focus-visible." % (selector, state))
            else:
                weaker = " The focus style on line %d is there, but this rule is stronger." % page.line(reaching[0].block.start) if reaching else ""
                yield error("access/focus-removed", page.line(block.start), "focus outline removed on %s with no visible focus style in its place.%s "
                            "Keyboard users lose their place; draw one with :focus-visible." % (selector or "an element", weaker))


def _reaches(drawn, bare, tags):
    """Whether a focus style may show on every element the bare selector takes
    the outline from. What the source cannot tell counts as yes: a wrapper that
    reacts to focus inside it, :is(), a class name built for composing."""
    focused = next((c for c in map(_plain, css.compounds(drawn)) if _FOCUSED.search(c)), None)
    if focused is None or ":focus-within" in focused or re.search(r":(?:is|where|has)\b|\\", focused):
        return True
    tag, names = _needs(focused)
    bare_tag, bare_names = _needs(_plain(css.compounds(bare)[-1]))
    if tag and bare_tag and tag != bare_tag:
        return False
    if names <= bare_names or not bare_names:
        return True
    hit = [have for name, have in ((t.name.lower(), _carries(t)) for t in tags if not t.closing) if bare_names <= have and bare_tag in ("", name)]
    return bool(hit) and all(names <= have for have in hit)


def _adds_a_class(state, bare):
    """Whether a selector is the bare one's element with a class more, and no
    pseudo-class: the look a script may give an element that has focus."""
    last = css.compounds(state)[-1]
    tag, names = _needs(_plain(last))
    bare_tag, bare_names = _needs(_plain(css.compounds(bare)[-1]))
    return ":" not in last and tag in ("", bare_tag) and set() < bare_names < names and any(n.startswith(".") for n in names - bare_names)


def _beaten(drawn, bare, block):
    """Whether the cascade drops the focus style: both set the outline of one
    element, and the rule that takes it away is stronger, or as strong and later."""
    last = css.compounds(drawn.selector)[-1]
    if not _FOCUSED.search(_plain(last)) or "::" in last or any(level.startswith("@") for level in drawn.block.levels + block.levels):
        return False
    if any(not d.name.startswith("outline") for d in _visible(drawn.block)):
        return False
    mine, other = css.specificity(drawn.selector), css.specificity(bare)
    if mine is None or other is None:
        return False
    return (_important(block), other, block.start) > (_important(drawn.block), mine, drawn.block.start)


def _important(block):
    return any(d.name.startswith("outline") and "!important" in d.value for d in block.declarations)


def _plain(compound):
    """A compound without what its functions take: ":has(a:focus)" is ":has"."""
    return re.sub(r"\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)", "", compound)


def _needs(compound):
    """(the tag, the classes, ids and attributes) an element must have."""
    tag = re.match(r"[A-Za-z][\w-]*", compound)
    return tag.group(0).lower() if tag else "", set(re.findall(r"[.#](?:\\.|[\w-])+|\[[^\]]*\]", compound))


def _carries(tag):
    return {"." + c for c in tag.classes} | {"#" + (tag.get("id") or "")}


def _visible(block):
    return [d for d in block.declarations if _VISIBLE.fullmatch(d.name) and not _OFF.match(d.value)]


def _rings(block):
    return any(d.name.startswith("outline") or d.name == "box-shadow" for d in _visible(block))


def _draws(block):
    """Whether a rule sets anything a person sees."""
    return bool(_visible(block))

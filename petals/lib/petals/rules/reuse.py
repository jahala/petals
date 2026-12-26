"""reuse: a control rebuilt by hand where a component contract covers it, and
a use that lacks an attribute its contract needs."""
import re

from ..findings import error


def check(subject):
    yield from _rebuilt(subject)
    yield from _lacking(subject)


def _rebuilt(subject):
    page = subject.page
    covering = {}  # selector: the contracts that name it, at any of their homes
    for contract in subject.brand.contracts:
        for selector in dict.fromkeys(s for h in contract.homes for s in h.covers if "." not in s):
            covering.setdefault(selector, []).append(contract)
    # The most specific selector answers for a tag, whatever its file is called:
    # one with an attribute first, then the longer one.
    selectors = sorted(covering, key=lambda s: ("[" not in s, -len(s)))
    for tag in page.live_tags:
        if tag.closing or (tag.name == "input" and (tag.get("type") or "").lower() == "hidden"):
            continue  # nobody sees a hidden field, so there is nothing to rebuild
        selector = next((s for s in selectors if _match(s, tag)), None)
        if selector is None:
            continue
        homes = [h for contract in covering[selector] for h in contract.homes]
        names = {n.lstrip(".") for h in homes for n in h.names}
        if subject.home not in {h.file for h in homes} and not set(tag.classes) & names and not _wrapped(page, tag, selector, names):
            yield error("reuse/rebuilt-component", page.line(tag.start), "a raw <%s> rebuilds a component. Use %s."
                        % (_match(selector, tag), ", or ".join(map(_where, covering[selector]))))


def _wrapped(page, tag, selector, names):
    """Whether the class is on an element around this control and no other of
    its kind, as on the <label> of a radio. A class around several is a part of
    the page, and says nothing of what is in it."""
    return any(set(outer.classes) & names and sum(outer.end <= t.start < end and _match(selector, t) is not None for t in page.live_tags if not t.closing) == 1
               for outer, end in page.around.get(tag.start, ()))


def _lacking(subject):
    """A tag with a component's class and without an attribute its Home row
    needs. {...props} and an expression may give it, so they count as given."""
    asked = [(contract.path, name.lstrip("."), need) for contract in subject.brand.contracts for home in contract.homes for name in home.names for need in home.needs]
    for tag in subject.page.live_tags:
        if tag.closing or tag.spread or not asked:
            continue
        for path, name, need in dict.fromkeys(a for a in asked if a[1] in tag.classes):
            attribute, _, value = need.partition("=")
            have = tag.attributes.get(attribute)
            if ":" + attribute in tag.attributes or (have and (have.braced or "{" in (have.value or ""))):
                continue
            if have is None or (value and have.value != value):
                yield error("reuse/missing-attribute", subject.page.line(tag.start), "a .%s without %s. Its contract asks for it (%s)." % (name, need, path))


def _where(contract):
    """A component's classes and where each comes from."""
    return "%s (%s)" % (" or ".join("%s from %s" % (", ".join(h.names) or "it", h.file) for h in contract.homes), contract.path)


def _match(selector, tag):
    """The tag as the selector names it, or None. A selector is a tag, with an
    optional [attribute] or [attribute=value]."""
    m = re.fullmatch(r"([a-z][\w-]*)(?:\[\s*([\w-]+)\s*(?:=\s*[\"']?([^\"'\]]*)[\"']?\s*)?\])?", selector)
    if not m or m.group(1) != tag.name:
        return None
    _, name, value = m.groups()
    if name is None:
        return tag.name
    have = tag.get(name)
    if have is None or (value is not None and have != value):
        return None
    return "%s %s%s" % (tag.name, name, "=" + value if value is not None else "")

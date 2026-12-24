"""reuse: a control rebuilt by hand where a component contract covers it."""
import re

from ..findings import error


def check(subject):
    page = subject.page
    covers = [(selector, contract) for contract in subject.brand.contracts if contract.home != subject.home
              for selector in contract.covers if "." not in selector]
    # The most specific selector answers for a tag, whatever its file is called:
    # one with an attribute first, then the longer one.
    covers.sort(key=lambda pair: ("[" not in pair[0], -len(pair[0])))
    for tag in page.live_tags:
        if tag.closing:
            continue
        for selector, contract in covers:
            shown = _match(selector, tag)
            if shown:
                if not set(tag.classes) & {n.lstrip(".") for n in contract.names}:
                    yield error("reuse/rebuilt-component", page.line(tag.start), "a raw <%s> rebuilds a component. Use %s from %s (%s)."
                                % (shown, ", ".join(contract.names) or "it", contract.home, contract.path))
                break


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

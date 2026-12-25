"""The starter controls of a brand: a stylesheet, a contract for each control,
and the page that shows every state. Pure: a brand and the forms in, text out.

The stylesheet and the contracts are written once and are then the project's
own. The page is made again each time from the stylesheet as it is now, so it
shows what a change did, and names a state the contract promises and the
stylesheet has no rule for.
"""
import html
import re

from . import css, markdown

NAMES = ("button", "input", "textarea", "select", "checkbox", "radio", "toggle", "link")
# How a state is held still on the page: a class in place of what the reader
# would do, or the attribute that is the state.
_DONE = {"hover": "is-hover", "active": "is-active", "focus visible": "is-focus-visible"}
_SAID = {"disabled": " disabled", "checked": " checked", "invalid": ' aria-invalid="true" aria-describedby="WHY"'}
_ASKED = {"hover": ":hover", "active": ":active", "focus visible": ":focus-visible", "disabled": ":disabled", "checked": ":checked", "invalid": "[aria-invalid"}
_FORMS = {
    "button": ('<button type="button" class="btn%(cls)s"%(attr)s>%(action)s</button>', '<button type="button" class="btn btn-second%(cls)s"%(attr)s>%(second)s</button>'),
    "input": ('<input type="text" class="input%(cls)s" aria-label="%(label)s"%(attr)s value="%(field)s">',),
    "textarea": ('<textarea class="input%(cls)s" aria-label="%(label)s"%(attr)s>%(field)s</textarea>',),
    "select": ('<select class="input%(cls)s" aria-label="%(label)s"%(attr)s><option>%(field)s</option></select>',),
    "checkbox": ('<input type="checkbox" class="check%(cls)s" aria-label="%(label)s"%(attr)s>',),
    "radio": ('<input type="radio" class="radio%(cls)s" aria-label="%(label)s"%(attr)s>',),
    "toggle": ('<input type="checkbox" role="switch" class="toggle%(cls)s" aria-label="%(label)s"%(attr)s>',),
    "link": ('<a class="link%(cls)s" href="#%(id)s">%(action)s</a>',),
}


def _filled(form, brand, **more):
    """A form with this brand's prefix and what it says of words and rings."""
    light = brand.tokens[0]
    readable = brand.token("primary-text") if brand.token("primary-text") in light else brand.token("primary")
    said = dict(more, BRAND_NAME=brand.name, FOCUS=readable[len(brand.prefix):])
    out = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: said[m.group(1)], form)
    return re.sub(r"--p-([\w-]+)", lambda m: brand.token(m.group(1)), out)


def lacking(brand, texts):
    """The tokens these texts use and the brand does not have, each once."""
    used = [t for text in texts for t in re.findall(re.escape(brand.prefix) + r"[\w-]+", text)]
    return [t for t in dict.fromkeys(used) if t not in brand.tokens[0]]


def stylesheet(brand, form):
    """controls.css for this brand. Words on the primary fill are larger where
    the brand's own pair allows them only large."""
    light = brand.tokens[0]
    fill = brand.pairs.get((light.get(brand.token("on-primary")), light.get(brand.token("primary"))))
    size = "var(--p-text-h2)" if fill == "large" else "var(--p-text-body)"
    return _filled(form, brand, BUTTON_SIZE=size, STRONG=str(_strong(brand)))


def contracts(brand, forms, home):
    """{path in the brand folder: text}, every contract at its home."""
    return {"components/%s.md" % name: _filled(forms[name], brand, HOME=home) for name in NAMES}


def _strong(brand):
    """The boldest weight the body face ships."""
    body = next((f for f in brand.faces if "body" in f.role.lower()), None)
    return max((int(w) for w in re.findall(r"\d{3}", body.weights)), default=400) if body else 400


# ---- the page of every state ----------------------------------------------------------------------------

def held(sheet):
    """The stylesheet with each state a reader causes also given to a class, so
    a page can hold it still."""
    return re.sub(r"([^\s{},;/][^{},;/]*):(hover|active|focus-visible)(?=\s*[,{])", r"\1:\2, \1.is-\2", sheet)


def promised(brand):
    """{contract name: its states}, for every contract this brand has."""
    out = {}
    paths = [p for p in brand.files if p.startswith("components/") and p.count("/") == 1]
    order = {"components/%s.md" % name: i for i, name in enumerate(NAMES)}
    for path in sorted(paths, key=lambda p: (order.get(p, len(order)), p)):
        rows = [state for table in markdown.tables_under(brand.text(path), "States") for (state,) in table.pairs("state")]
        out[path[len("components/"):-len(".md")]] = rows
    return out


def missing(brand, sheet):
    """[(control, state)] a contract promises and no rule of the stylesheet draws."""
    selectors = [s for b in css.parse(sheet).blocks for s in css.split_list(b.selector)]
    out = []
    for name, states in promised(brand).items():
        if name not in _FORMS:
            continue
        own = re.search(r'class="([\w-]+)', _FORMS[name][0]).group(1)
        for state in states:
            asked = _ASKED.get(state)
            if asked and not any(re.match(r"(?:\w+)?\.%s(?![\w-])" % own, s) and asked in s for s in selectors):
                out.append((name, state))
    return out


def page(brand, sheet, words):
    """Every control in every state its contract names, by day and by night."""
    lost = set(missing(brand, sheet))
    others = [name for name in promised(brand) if name not in _FORMS]

    def controls(theme):
        return "".join('<section><h2>%s</h2><div class="states">%s</div></section>'
                       % (name.capitalize(), "".join(_cell(name, state, words, (name, state) in lost, theme) for state in states))
                       for name, states in promised(brand).items() if name in _FORMS)

    themes = '<div class="theme">%s</div>' % controls("light")
    if brand.dark_selectors:
        themes += '<div class="theme" data-theme="dark">%s</div>' % controls("dark")
    note = "<p>petals knows no markup for %s, so look at %s in the product.</p>" % (html.escape(", ".join(others)), "it" if len(others) == 1 else "them") if others else ""
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s: every control</title>\n%s\n<style>\n%s\n%s\n%s</style>\n</head>\n'
            '<body>\n<header><h1>%s: every control, in every state</h1><p>Each one held still. Press Tab to walk through them as a keyboard does.</p>%s</header>\n<main>%s</main>\n</body>\n</html>\n'
            % (html.escape(brand.name), "\n".join(brand.font_links), brand.text("tokens.css"), held(sheet), _PAGE.replace("WEIGHT", str(brand.heading[1])).replace("--p-", brand.prefix), html.escape(brand.name), note, themes))


_PAGE = """
html { font-synthesis: none; }
body { margin: 0; background: var(--p-bg); color: var(--p-text); font-family: var(--p-font-body); font-size: var(--p-text-body); line-height: var(--p-leading-body); }
h1, h2, p { margin: 0; }
h1, h2 { font-family: var(--p-font-heading); font-weight: WEIGHT; }
h1 { font-size: var(--p-text-h1); line-height: var(--p-leading-h1); }
h2 { font-size: var(--p-text-h3); line-height: var(--p-leading-h3); }
header, section { box-sizing: border-box; width: 100%; max-width: var(--p-container-max); margin: 0 auto; padding: 0 var(--p-gutter); }
header { display: grid; gap: var(--p-space-xs); padding-top: var(--p-space-2xl); padding-bottom: var(--p-space-lg); }
.theme { display: grid; gap: var(--p-space-xl); background: var(--p-bg); color: var(--p-text); padding: var(--p-space-2xl) 0; }
.states { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 10rem), 1fr)); gap: var(--p-space-lg); margin-top: var(--p-space-md); }
.state { display: grid; gap: var(--p-space-sm); align-content: space-between; justify-items: start; }
.state p { font-size: var(--p-text-caption); line-height: var(--p-leading-caption); color: var(--p-text-soft); }
.state p.lost { color: var(--p-error); }
.pair { display: flex; flex-wrap: wrap; gap: var(--p-space-sm); align-items: center; }
"""


def _cell(name, state, words, lost, theme):
    why = "%s-%s-why" % (name, theme)  # what a wrong field points at: the words under it
    made = "".join(form % dict(words, cls=" " + _DONE[state] if state in _DONE else "", attr=_SAID.get(state, "").replace("WHY", why), label="%s, %s" % (name, state), id=name) for form in _FORMS[name])
    said = "%s: the stylesheet has no rule for it" if lost else "%s"
    return '<div class="state"><div class="pair">%s</div><p%s%s>%s</p></div>' % (
        made, ' id="%s"' % why if state == "invalid" else "", ' class="lost"' if lost else "", said % html.escape(state.capitalize()))

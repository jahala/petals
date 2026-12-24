"""The pages an owner chooses a direction or a logo by. Pure: values in, HTML
out. page() shows one direction in its own tokens, day and night; board() sets
the pages one above the other and takes no side, so it wears no brand. logos()
shows three marks for one brand, so it wears that brand.
"""
import html

from . import colour
from .brand_writer import stylesheet

_STATUS = (("success", "Done"), ("info", "Note"), ("warning", "Careful"), ("error", "Failed"))
_SWATCHES = ("primary", "primary-text", "accent", "text", "text-soft", "border", "surface", "bg", "success", "info", "warning", "error")
_CALLED = {"primary-text": "primary text", "text-soft": "soft text", "bg": "background"}

# --p- stands for the brand's own token prefix.
_CSS = """
* { box-sizing: border-box; }
html { font-synthesis: none; }
body { margin: 0; background: var(--p-bg); color: var(--p-text); font-family: var(--p-font-body); font-size: var(--p-text-body); line-height: var(--p-leading-body); }
h1, h2, h3, p, dl, dd, ul { margin: 0; padding: 0; }
h1, h2, h3 { font-family: var(--p-font-heading); font-weight: WEIGHT; text-wrap: balance; }
h1 { font-size: var(--p-text-h1); line-height: var(--p-leading-h1); max-width: 20ch; }
h2 { font-size: var(--p-text-h2); line-height: var(--p-leading-h2); }
h3 { font-size: var(--p-text-h3); line-height: var(--p-leading-h3); }
.wrap { max-width: var(--p-container-max); margin: 0 auto; padding: 0 var(--p-gutter); }
.name { font-family: var(--p-font-heading); font-size: var(--p-text-h3); line-height: var(--p-leading-h3); font-weight: WEIGHT; }
.soft { color: var(--p-text-soft); }
.small { font-size: var(--p-text-small); line-height: var(--p-leading-small); }
.caption { font-size: var(--p-text-caption); line-height: var(--p-leading-caption); }
.code { font-family: var(--p-font-code); font-size: var(--p-text-small); line-height: var(--p-leading-small); }
.strong { font-weight: STRONG; }

.hero { padding: var(--p-space-lg) 0 var(--p-space-3xl); }
.hero .name { margin-bottom: var(--p-space-2xl); }
.hero-text { display: grid; gap: var(--p-space-md); align-content: center; justify-items: start; }
.hero-text p { max-width: 65ch; }
.fill { background: var(--p-primary); color: var(--p-on-primary); }
.tint { background: var(--p-surface); }
.split { display: grid; gap: var(--p-space-xl); align-items: start; }

.btn { display: inline-block; font-family: var(--p-font-body); font-size: BUTTON; line-height: var(--p-leading-body); font-weight: STRONG; padding: var(--p-space-xs) var(--p-space-md); border-radius: var(--p-radius-sm); border: var(--p-stroke-hairline) solid var(--p-primary); background: var(--p-primary); color: var(--p-on-primary); }
.btn-second { background: var(--p-bg); color: var(--p-text); border-color: var(--p-border); }
.is-hover { box-shadow: var(--p-shadow-lift); }
.is-focus { outline: var(--p-stroke-emphasis) solid var(--p-FOCUS); outline-offset: var(--p-stroke-emphasis); }
.is-off { background: var(--p-surface); color: var(--p-text-soft); border-color: var(--p-border); }
.row { display: flex; flex-wrap: wrap; gap: var(--p-space-sm); align-items: center; }

.card { background: var(--p-surface); color: var(--p-text); border: var(--p-stroke-hairline) solid var(--p-border); border-radius: var(--p-radius-lg); padding: var(--p-space-md); }
.raised { background: var(--p-bg); box-shadow: var(--p-shadow-float); }
.stack { display: grid; gap: var(--p-space-md); }
.tight { display: grid; gap: var(--p-space-2xs); }
.field { display: grid; gap: var(--p-space-2xs); }
.input { width: 100%; font-family: var(--p-font-body); font-size: var(--p-text-body); line-height: var(--p-leading-body); padding: var(--p-space-xs) var(--p-space-sm); border-radius: var(--p-radius-sm); border: var(--p-stroke-hairline) solid var(--p-text-soft); background: var(--p-bg); color: var(--p-text); }
.input.wrong { border-color: var(--p-error); }
.success { color: var(--p-success); } .info { color: var(--p-info); } .warning { color: var(--p-warning); } .error { color: var(--p-error); }
.mark { display: inline-block; width: var(--p-space-xs); height: var(--p-space-xs); border-radius: var(--p-radius-full); background: currentColor; margin-right: var(--p-space-xs); }

section { padding: var(--p-space-3xl) 0; }
.theme { background: var(--p-bg); color: var(--p-text); padding: var(--p-space-2xl) 0; }
.cards { display: grid; gap: var(--p-space-md); margin-top: var(--p-space-xl); }
.cards .card { display: grid; gap: var(--p-space-xs); align-content: start; }
.accent-rule { width: var(--p-space-2xl); height: var(--p-stroke-rule); background: var(--p-accent); }
.scale { display: grid; gap: var(--p-space-md); margin-top: var(--p-space-xl); }
.scale > div { border-top: var(--p-stroke-hairline) solid var(--p-border); padding-top: var(--p-space-sm); display: grid; gap: var(--p-space-2xs); }
.reading { max-width: 65ch; }
.swatches { display: grid; grid-template-columns: 1fr 1fr; gap: var(--p-space-md); margin-top: var(--p-space-xl); }
.chips { display: grid; grid-template-columns: 1fr 1fr; height: var(--p-space-3xl); border: var(--p-stroke-hairline) solid var(--p-border); border-radius: var(--p-radius-md); overflow: hidden; margin-bottom: var(--p-space-xs); }
.notes { list-style: none; margin-top: var(--p-space-md); display: grid; gap: var(--p-space-xs); }
@media (min-width: 640px) { .cards { grid-template-columns: repeat(3, 1fr); } .swatches { grid-template-columns: repeat(4, 1fr); } }
@media (min-width: 1024px) { .split { grid-template-columns: 1.2fr 1fr; gap: var(--p-space-2xl); } }
"""

_BOARD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(name)s: three directions</title>
<style>
body { margin: 0; background: #ffffff; color: #1a1a1a; font: 16px/1.5 system-ui, sans-serif; }
header, .about { max-width: 1200px; margin: 0 auto; padding: 32px 24px 16px; }
h1 { font-size: 32px; line-height: 1.2; margin: 0 0 8px; }
h2 { font-size: 24px; line-height: 1.2; margin: 0; }
p { margin: 0; color: #595959; max-width: 65ch; }
.about { display: flex; flex-wrap: wrap; gap: 8px 24px; align-items: baseline; padding-top: 48px; }
.about .idea { flex-basis: 100%%; color: #1a1a1a; }
.about a { color: #1a1a1a; font-weight: 600; }
iframe { display: block; width: 100%%; height: 820px; border: 0; border-top: 1px solid #1a1a1a; border-bottom: 1px solid #1a1a1a; }
</style>
</head>
<body>
<header>
<h1>%(name)s: three directions</h1>
<p>Each one is a whole brand: colours, type, shapes and spacing, by day and by night. Scroll inside a page or open it. Then tell your agent the one you would use, or that none of them fits.</p>
</header>
%(directions)s
</body>
</html>
"""


def _e(text):
    return html.escape(str(text), quote=True)


def _states(words):
    """The controls in every state a page needs, held still."""
    return """<div class="stack">
<div class="row"><span class="btn">%(action)s</span><span class="btn is-hover">%(action)s</span><span class="btn is-focus">%(action)s</span><span class="btn is-off">%(action)s</span></div>
<p class="caption soft">At rest, under the pointer, chosen with the keyboard, not available</p>
<div class="row"><span class="btn btn-second">%(second)s</span><span class="btn btn-second is-hover">%(second)s</span><span class="btn btn-second is-focus">%(second)s</span></div>
</div>""" % words


def _form(words, name, wrong):
    note = '<p class="small error"><span class="mark"></span>%s</p>' % words["error"] if wrong else '<p class="small soft">%s</p>' % words["hint"] if words["hint"] else ""
    return """<div class="field"><label class="strong" for="%s">%s</label><input class="input%s" id="%s" type="text">%s</div>""" % (
        name, words["field"], " wrong" if wrong else "", name, note)


def _in_use(words, theme):
    statuses = "".join('<p class="%s strong"><span class="mark"></span>%s</p>' % s for s in _STATUS)
    return """<div class="theme"%s><div class="wrap"><h2>%s</h2><div class="split cards-top">
<div class="stack">%s<div class="row">%s</div></div>
<div class="card stack">%s%s</div>
</div>%s</div></div>""" % (' data-theme="dark"' if theme == "dark" else "", "By night" if theme == "dark" else "By day", _states(words), statuses,
                          _form(words, "%s-ok" % theme, False), _form(words, "%s-wrong" % theme, True), _cards(words))


def _cards(words):
    return '<div class="cards">%s</div>' % "".join(
        '<div class="card"><div class="accent-rule"></div><h3>%s</h3><p class="soft">%s</p></div>' % (_e(c["title"]), _e(c["text"])) for c in words["cards"]) if words["cards"] else ""


def _type(system, line):
    """Every step of the scale, set in the owner's own words."""
    faces, rows = system["faces"], []
    for x in system["type"]["levels"]:
        level = x["level"]
        face = faces["heading" if level[0] == "h" else "body"]["family"]
        # a heading level is styled by its element, here a class of the same size, so the page keeps one outline
        rows.append('<div><p class="caption soft">%s, %s, %s</p>%s</div>' % (level, _e(face), x["size"], {
            "h1": "<h2 class=\"as-h1\">%s</h2>", "h2": "<h2>%s</h2>", "h3": "<h3>%s</h3>", "body": '<p class="reading">%s</p>',
            "small": '<p class="small">%s</p>', "caption": '<p class="caption">%s</p>'}[level] % line))
    rows.append('<div><p class="caption soft">code, %s</p><p class="code">0123456789 { a: 1, l: I, O: 0 }</p></div>' % _e(faces["code"]["family"]))
    return '<div class="scale">%s</div>' % "".join(rows)


def _swatches(system):
    light, dark = system["light"], system["dark"]
    out = []
    for role in _SWATCHES:
        if role not in light:
            continue
        against = "" if role in ("bg", "surface", "border") else '<br>%.1f:1 by day, %.1f:1 by night' % (colour.contrast(light[role], light["bg"]), colour.contrast(dark[role], dark["bg"]))
        out.append('<div><div class="chips"><div style="background:var(--p-%s)"></div><div data-theme="dark" style="background:var(--p-%s)"></div></div><p class="strong">%s</p><p class="caption soft">%s and %s%s</p></div>'
                   % (role, role, _CALLED.get(role, role).capitalize(), light[role], dark[role], against))
    return '<div class="swatches">%s</div>' % "".join(out)


def page(system, brief, tokens):
    """One direction, whole. tokens is the tokens.css of the brand it would be."""
    said = brief.get("sample", {})
    words = {"cards": said.get("cards", []), **{k: _e(said.get(k, other)) for k, other in
             (("action", "Save"), ("second", "Cancel"), ("field", "Name"), ("hint", ""), ("error", "This field is needed."))}}
    line = _e(said.get("headline") or brief.get("job", system["name"]))
    light = system["light"]
    on_fill = next(p["class"] for p in system["pairs"] if p["theme"] == "light" and p["fg"] == "on-primary")
    # a loud palette fills the opening with its colour, a balanced one tints it, a quiet one leaves the page alone
    hero = {"quiet": "", "balanced": " tint", "loud": " fill"}[system["request"]["loudness"]] if on_fill == "reading" else " tint"
    first = "" if hero != " fill" else " btn-second"
    css = _CSS.replace("WEIGHT", str(system["faces"]["heading"]["weights"][0])).replace("STRONG", str(system["faces"]["body"]["weights"][-1]))
    css = css.replace("BUTTON", "var(--p-text-body)" if on_fill == "reading" else "var(--p-text-h2)").replace("FOCUS", "primary-text" if "primary-text" in light else "primary")
    css += ".as-h1 { font-size: var(--p-text-h1); line-height: var(--p-leading-h1); }\n.cards-top { margin-top: var(--p-space-xl); }\n"
    alike = ["%s and %s, %s" % (_CALLED.get(a, a), _CALLED.get(b, b), "by day" if x["theme"] == "light" else "by night") for x in system["look"] for a, b in [x["roles"]]]
    notes = '<h3 class="cards-top">Colours to look at twice</h3><p class="reading soft">Some people may take these for one colour, so a page says the difference with a word or an icon too.</p><ul class="notes small">%s</ul>' % "".join(
        "<li>%s</li>" % a.capitalize() for a in alike) if alike else ""
    body = """<header class="hero%s"><div class="wrap"><p class="name">%s</p><div class="split">
<div class="hero-text"><h1>%s</h1>%s<div class="row"><span class="btn%s">%s</span></div></div>
<div class="card raised stack">%s<div class="row"><span class="btn">%s</span><span class="btn btn-second">%s</span></div></div>
</div></div></header>
%s
%s
<section><div class="wrap"><h2>Type</h2>%s</div></section>
<section class="tint"><div class="wrap"><h2>Colours, by day and by night</h2>%s%s</div></section>""" % (
        hero, _e(system["name"]), line, "<p>%s</p>" % _e(brief["audience"]) if "audience" in brief else "", first, words["action"],
        _form(words, "start", False), words["action"], words["second"], _in_use(words, "light"), _in_use(words, "dark"), _type(system, line), _swatches(system), notes)
    out = '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n<link rel="stylesheet" href="%s">\n<style>\n%s%s</style>\n</head>\n<body>\n%s\n</body>\n</html>\n' % (
        _e(system["name"]), _e(stylesheet(system["faces"])), tokens, css, body)
    return out.replace("--p-", system["prefix"])


def board(name, systems):
    """The three pages, {label: system}, one above the other."""
    parts = []
    for label, system in systems.items():
        asked, faces = system["request"], system["faces"]
        parts.append('<div class="about"><h2>%s</h2>%s<p>Headings in %s, text in %s. A %s palette with %s greys, %s corners and a %s layout.</p><a href="%s.html">Open the whole page</a></div>\n<iframe src="%s.html" title="%s"></iframe>'
                     % (_e(label), "<p class=\"idea\">%s</p>" % _e(asked["idea"]) if "idea" in asked else "", _e(faces["heading"]["family"]), _e(faces["body"]["family"]), asked["loudness"], asked["neutrals"], asked["shape"], asked["density"], _e(label), _e(label), _e(label)))
    return _BOARD % {"name": _e(name), "directions": "\n".join(parts)}


# ---- the logo -------------------------------------------------------------------------------------------

_LOGOS = """
* { box-sizing: border-box; }
html { font-synthesis: none; }
body { margin: 0; background: var(--p-bg); color: var(--p-text); font-family: var(--p-font-body); font-size: var(--p-text-body); line-height: var(--p-leading-body); }
h1, h2, p, figure { margin: 0; }
h1, h2 { font-family: var(--p-font-heading); font-weight: WEIGHT; text-wrap: balance; }
h1 { font-size: var(--p-text-h1); line-height: var(--p-leading-h1); }
h2 { font-size: var(--p-text-h2); line-height: var(--p-leading-h2); }
.wrap { max-width: var(--p-container-max); margin: 0 auto; padding: var(--p-space-2xl) var(--p-gutter); }
.about { max-width: 65ch; margin-top: var(--p-space-xs); color: var(--p-text-soft); }
.logo { border-top: var(--p-stroke-hairline) solid var(--p-border); padding-top: var(--p-space-xl); margin-top: var(--p-space-2xl); }
.grounds { display: grid; gap: var(--p-space-md); margin-top: var(--p-space-lg); }
.ground { background: var(--p-bg); color: var(--p-text); border: var(--p-stroke-hairline) solid var(--p-border); border-radius: var(--p-radius-lg); padding: var(--p-space-lg); display: grid; gap: var(--p-space-xl); align-content: space-between; }
.beside, .sizes, .icons { display: flex; flex-wrap: wrap; }
.beside { flex-wrap: nowrap; align-items: center; gap: var(--p-space-sm); }
.beside > :first-child { flex: none; }
.beside > :last-child { min-width: 0; height: auto; }
.sizes { align-items: flex-end; gap: var(--p-space-lg); }
.icons { align-items: center; gap: var(--p-space-lg); background: var(--p-border); border-radius: var(--p-radius-md); padding: var(--p-space-md) var(--p-space-md) 0; }
.icons > img { margin-bottom: var(--p-space-md); }
.size { display: grid; gap: var(--p-space-xs); justify-items: center; font-size: var(--p-text-caption); line-height: var(--p-leading-caption); color: var(--p-text-soft); }
img { display: block; }
.tab { display: flex; align-items: center; align-self: flex-end; gap: var(--p-space-xs); background: var(--p-bg); border-radius: var(--p-radius-md) var(--p-radius-md) 0 0; padding: var(--p-space-xs) var(--p-space-md) var(--p-space-xs) var(--p-space-sm); font-size: var(--p-text-caption); line-height: var(--p-leading-caption); }
@media (min-width: 1024px) { .grounds { grid-template-columns: 1fr 1fr; } }
"""
_SIZES = (128, 64, 32, 16)


def logos(brand, name, links, marks, word):
    """The board of marks, {label: (idea, dark theme or not)}. The files it
    shows lie beside it: <label>-mark.svg, <label>-favicon.svg, wordmark.svg,
    and each one's night version. word is (width, height) of the wordmark in
    pixels, links the brand's own font links."""
    parts = []
    for label, (idea, dark) in marks.items():
        grounds = "".join(_ground(label, name, word, night) for night in ((False, True) if dark else (False,)))
        parts.append('<section class="logo"><h2>%s</h2>%s<div class="grounds">%s</div></section>' % (_e(label), '<p class="about">%s</p>' % _e(idea) if idea else "", grounds))
    css = brand.text("tokens.css") + _LOGOS.replace("WEIGHT", str(brand.heading[1])).replace("--p-", brand.prefix)
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s: three marks</title>\n%s\n<style>\n%s</style>\n</head>\n'
            '<body>\n<main class="wrap">\n<h1>%s: three marks</h1>\n<p class="about">Each one beside the name, at the sizes people will meet it, and in a browser tab. Tell your agent the one you would use, or that none of them fits.</p>\n%s\n</main>\n</body>\n</html>\n'
            % (_e(name), "\n".join(links), css, _e(name), "\n".join(parts)))


def _ground(label, name, word, night):
    late = "-night" if night else ""
    mark = "%s-mark%s.svg" % (_e(label), late)
    tall = max(48, round(word[1] * 1.6))
    sizes = "".join('<figure class="size"><img src="%s" width="%d" height="%d" alt="">%d</figure>' % (mark, n, n, n) for n in _SIZES)
    return ('<div class="ground"%s><div class="beside"><img src="%s" width="%d" height="%d" alt=""><img src="wordmark%s.svg" width="%d" height="%d" alt="%s"></div>'
            '<div class="sizes">%s</div><div class="icons"><img src="%s-favicon%s.svg" width="64" height="64" alt=""><div class="tab"><img src="%s-favicon%s.svg" width="16" height="16" alt="">%s</div></div></div>'
            % (' data-theme="dark"' if night else "", mark, tall, tall, late, *word, _e(name), sizes, _e(label), late, _e(label), late, _e(name)))

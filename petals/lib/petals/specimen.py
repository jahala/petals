"""The board an owner chooses a logo by. Pure: values in, HTML out. It shows
three marks for one brand, so it wears that brand.
"""
import html


def _e(text):
    return html.escape(str(text), quote=True)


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

"""search.py <project folder>...: every value the pages use that is outside
their brand's tokens, and every raw control without a contract's class, one a
line. Exits 1 when there is one. Shares no code with petals, so it can catch
what petals misses: a page is read by the standard HTML parser and plain
patterns, and a brand is the set of values in its tokens.css."""
import glob
import html.parser
import os
import re
import sys

CLASSES = {"button": {"btn"}, "textarea": {"input"}, "select": {"input"}, "input": {"input", "check", "radio", "toggle"}}

# what a value may say besides a token: where a colour goes, never which one
PLAIN = re.compile(r"linear-gradient|currentcolor|transparent|\bto\b|right|left|top|bottom|center|no-repeat|-?[\d.]+(?:deg|%|px|r?em)?|[(),/\s]", re.I)


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.css, self.raw, self.on = [], [], False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.on = tag == "style"
        if a.get("style"):
            self.css.append(a["style"])
        self.css += ["%s:%s" % (k, a[k]) for k in ("fill", "stroke", "color") if a.get(k)]
        if tag in CLASSES and a.get("type") not in ("hidden",) and not CLASSES[tag] & set((a.get("class") or "").split()):
            self.raw.append("line %d <%s %s>" % (self.getpos()[0], tag, " ".join("%s=%s" % x for x in attrs)[:80]))

    def handle_data(self, data):
        if self.on:
            self.css.append(data)

    def handle_endtag(self, tag):
        if tag == "style":
            self.on = False


def norm(v):
    return re.sub(r"\s+", "", v).lower()


def outside(at, name):
    """What one page uses that its project's brand does not have."""
    with open(at + "/.brand/tokens.css", encoding="utf-8") as f:
        tokens = re.sub(r"/\*.*?\*/", "", f.read(), flags=re.S)
    values = {norm(v) for v in re.findall(r"--[\w-]+:\s*([^;]+);", tokens)}
    names = set(re.findall(r"(--[\w-]+):", tokens))
    hexes = {h.lower() for h in re.findall(r"#[0-9a-fA-F]{6}", tokens)}
    p = Page()
    with open(name, encoding="utf-8") as f:
        p.feed(f.read())
    css = re.sub(r"/\*.*?\*/", "", ";\n".join(p.css), flags=re.S)
    out = ["colour " + c for c in re.findall(r"#[0-9a-fA-F]{3,8}\b", css) if c.lower() not in hexes]
    out += ["colour " + c for c in re.findall(r"\b(?:rgba?|hsla?|oklch|oklab|color-mix)\([^;{}]*", css)]
    own = set(re.findall(r"(--[\w-]+)\s*:", css))
    out += ["undefined " + n for n in re.findall(r"var\((--[\w-]+)", css) if n not in names | own]
    for prop, value in re.findall(r"(?:^|[;{\s])(font-family|font|border-radius|box-shadow|color|background(?:-color)?|border-color|outline-color|fill|stroke)\s*:\s*([^;}]+)", css):
        left = re.sub(r"var\([^()]*\)", "", value).strip()
        if not left or norm(value) in values or norm(left) in ("0", "none", "inherit", "50%", "unset", "initial"):
            continue
        if prop in ("fill", "stroke", "color", "background", "background-color", "border-color") and not PLAIN.sub("", re.sub("|".join(hexes), "", left.lower())):
            continue
        if re.fullmatch(r"(?:0|/|\s)+", left):
            continue
        out.append("%s: %s" % (prop, value.strip()[:90]))
    return list(dict.fromkeys(out + ["raw " + r for r in p.raw]))


found = 0
for at in sys.argv[1:]:
    pages = sorted(glob.glob(at + "/*.html"))
    if not pages:
        sys.exit("no pages in " + at)
    for name in pages:
        for line in outside(at, name):
            print("%s/%s: %s" % (os.path.basename(at), os.path.basename(name), line))
            found += 1
sys.exit(1 if found else 0)

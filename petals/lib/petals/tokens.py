"""Design tokens: the brand's machine views, derived from its markdown.

derive() builds one token list from the brand; css_text() and json_text() write
it twice, as tokens.css and as W3C DTCG groups of { $value, $type }. A value
that is prose is skipped and named, never guessed.

Where each token comes from:
  colour    the custom properties in colors.md's own CSS blocks, :root for the
            light theme and the brand's dark selector for the dark one. Each
            must also sit in a colors.md table row. A product in the Product
            Accents table that the block leaves out becomes <prefix><product>
  type      --font-<role> in typography.md's CSS block, and each Type Scale row
            as <prefix>text-<level> and <prefix>leading-<level>
  space, radius, stroke, shadow, motion
            the token and value columns of their tables, found by header
  layout    container max width, gutter and breakpoints, as layout.md states them
  night     the Shadow Recipes table's Night column, for a brand with a dark theme
"""
import json
import re
from collections import namedtuple

from . import colour, css, cssvalues, markdown
from .brand import VARIANTS, BrandError

SOURCES = ("colors.md", "typography.md", "layout.md", "components.md", "identity.md")
COMMAND = "petals tokens"

# section heads its group in tokens.css; group and key place it in tokens.json;
# source is the markdown file that states it.
Token = namedtuple("Token", "section name value type group key source")
# skipped: rows whose value is prose. lost: rows that promise a token the files
# cannot carry; petals tokens --check fails on those.
Derived = namedtuple("Derived", "light dark skipped lost")

_GROUPS = ("color", "fontFamily", "fontSize", "lineHeight", "space", "layout", "radius", "stroke", "shadow", "motion")
_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]*")


def derive(brand):
    """The brand's tokens. BrandError says why when the markdown contradicts itself."""
    skipped, lost = [], []
    light = _colours(brand, False, skipped) + _accents(brand, False, lost)
    dark = _colours(brand, True, skipped) + _accents(brand, True, [])
    if not light:
        raise BrandError("colors.md has no %s*: colour declarations in a CSS :root block" % brand.prefix)
    light += _type(brand, skipped, lost) + _scale(brand, "layout.md", "Spacing Scale", "space", cssvalues.as_length, skipped, lost)
    light += _layout(brand, skipped, lost)
    light += _scale(brand, "components.md", "Radius Scale", "radius", cssvalues.as_radius, skipped, lost)
    light += _scale(brand, "components.md", "Border Strokes", "stroke", cssvalues.as_stroke, skipped, lost)
    light += _scale(brand, "components.md", "Shadow Recipes", "shadow", cssvalues.as_shadow, skipped, lost)
    light += _motion(brand, skipped, lost)
    if brand.dark_selectors:
        dark += _scale(brand, "components.md", "Shadow Recipes", "shadow", cssvalues.as_shadow, [], [], "night")
    for theme, tokens in (("", light), ("dark ", dark)):
        names = [t.name for t in tokens]
        twice = sorted({n for n in names if names.count(n) > 1})
        if twice:
            raise BrandError("these %stokens come out twice: %s" % (theme, ", ".join(twice)))
    lost += _undeclared(brand, dark) + _glued(brand)
    return Derived(light, dark, skipped, lost)


# ---- each group -----------------------------------------------------------------------------------

def _colours(brand, dark, skipped):
    where = "colors.md's %s CSS block" % (" and ".join(brand.dark_selectors) if dark else ":root")
    out = {}
    for name, value in brand.declared(dark):
        read = colour.parse(value)
        if read is None:
            if colour.FUNCTION.match(value):
                raise BrandError("%s in %s is no colour petals can read: %s" % (name, where, value))
            skipped.append("%s: %s in %s is not a colour" % (name, value, where))
        elif read.hex is None:
            raise BrandError("%s in %s is outside sRGB: %s. Give a colour every screen can show" % (name, where, value))
        elif read.hex not in brand.table_colours:
            raise BrandError("%s in %s (%s) appears in no colors.md table row" % (value, where, name))
        elif name in out and cssvalues.canonical(out[name].value) != cssvalues.canonical(value):
            raise BrandError("%s declares %s twice with different values (%s, %s)" % (where, name, out[name].value, value))
        else:
            out.setdefault(name, Token("color", name, value, "color", "color", name[len(brand.prefix):], "colors.md"))
    return list(out.values())


def _accents(brand, dark, lost):
    declared = {name for name, _ in brand.declared()}
    out = []
    for a in brand.accents:
        name = brand.prefix + a.product.lower()
        if name not in declared and _named(a.product, "colors.md Product Accents", lost) and not (dark and a.night == a.light):
            out.append(Token("color", name, a.night if dark else a.light, "color", "color", a.product.lower(), "colors.md"))
    return out if not dark or brand.dark_selectors else []


def _glued(brand):
    """Rows with more cells than their table has headings. Two rows ended up on
    one line, or a | in a text is not escaped, and nobody reads the rest."""
    out = []
    for name in sorted(n for n in brand.files if n.endswith(".md") and not n.startswith("reference/")):
        for table in markdown.tables(brand.text(name)):
            for row in table.rows:
                cells = [c for c in row if not c.startswith("<!--")]
                if len(cells) > len(table.header):
                    out.append('%s: the row "%s" has %d cells under %d headings, so its end is not read' % (name, row[0], len(cells), len(table.header)))
    return out


def _undeclared(brand, dark):
    """The dark values of the variants table that no dark token holds: the page
    would keep the light colour at night."""
    held = {colour.parse(t.value).hex for t in dark if t.type == "color"}
    return ["colors.md %s: %s is %s in the dark theme, but no dark CSS block declares it" % (VARIANTS, v.role, v.dark)
            for v in brand.variants if v.dark not in held | {v.light}]


def _type(brand, skipped, lost):
    text = brand.text("typography.md")
    out = []
    for body in markdown.fences(text):
        for role, stack in re.findall(r"^\s*--font-([\w-]+)\s*:\s*([^;]+);", css.split_comments(body)[0], re.M):
            out.append(Token("type", brand.prefix + "font-" + role, css.one_line(stack), "fontFamily", "fontFamily", role, "typography.md"))
    for table in markdown.tables_under(text, "Type Scale"):
        for level, size in table.pairs("level", "size"):
            if _usable(level, size, cssvalues.as_size, "typography.md Type Scale", skipped, lost):
                out.append(Token("type", brand.prefix + "text-" + level, cssvalues.as_size(size), "dimension", "fontSize", level, "typography.md"))
        for level, height in table.pairs("level", "line height"):
            if _NAME.fullmatch(level) and re.fullmatch(r"\d*\.?\d+", height):
                out.append(Token("type", brand.prefix + "leading-" + level, height, "number", "lineHeight", level, "typography.md"))
    return out


def _named(name, where, lost):
    """Whether CSS can hold the name; one it cannot is said."""
    if _NAME.fullmatch(name):
        return True
    lost.append("%s: \"%s\" is no token name; use letters, digits and hyphens (write 2.5 as 2-5)" % (where, name))
    return False


def _usable(name, value, read, where, skipped, lost):
    """Whether a row names a token and a CSS value; a row that does not is said."""
    if not name or not value or not _named(name, where, lost):
        return False
    if read(value) is None:
        skipped.append("%s: %s is \"%s\", which is not one CSS value" % (where, name, value))
        return False
    return True


def _scale(brand, name, heading, group, read, skipped, lost, column="value"):
    out = []
    for table in markdown.tables_under(brand.text(name), heading):
        for token, value in table.pairs(("token", "name"), column):
            if _usable(token, value, read, "%s %s" % (name, heading), skipped, lost):
                # spacing steps are named xs, sm; the other tables write the group in the name
                full = "space-" + token if group == "space" and not token.startswith("space-") else token
                key = full[len(group) + 1:] if full.startswith(group + "-") else full
                out.append(Token(group, brand.prefix + full, read(value), "shadow" if group == "shadow" else "dimension", group, key, name))
    return out


def _motion(brand, skipped, lost):
    out = []
    for table in markdown.tables_under(brand.text("components.md"), "Motion Tokens"):
        for token, value in table.pairs(("token", "name"), "value"):
            if _usable(token, value, cssvalues.as_motion, "components.md Motion Tokens", skipped, lost):
                shown, kind = cssvalues.as_motion(value)
                out.append(Token("motion", brand.prefix + token, shown, kind, "motion", token, "components.md"))
    return out


def _layout(brand, skipped, lost):
    out = []

    def add(key, value):
        out.append(Token("layout", brand.prefix + key, value, "dimension", "layout", key, "layout.md"))

    text = brand.text("layout.md")
    for table in markdown.tables_under(text, "Containers"):
        for token, value in table.pairs("token", "value"):
            wanted = {"container": ("container-max", r"(%s)\s+max-width\b.*"), "gutter": ("gutter", r"(%s)(?:\s*\(.*\))?")}.get(token)
            m = re.fullmatch(wanted[1] % cssvalues.LENGTH, value) if wanted else None
            if m:
                add(wanted[0], m.group(1))
            elif wanted:
                skipped.append("layout.md Containers: %s is \"%s\", which is not one CSS value" % (token, value))
    for table in markdown.tables_under(text, "Breakpoints"):
        for i, (width,) in enumerate(table.pairs(("breakpoint", "value", "width"))):
            m = re.fullmatch(r"(\d+\.?\d*)(px|em|rem)", width)
            if not m:
                skipped.append("layout.md Breakpoints: \"%s\" is not one width" % width)
                continue
            # a Token column names each breakpoint; without one, the width does
            named = table.pairs("token")[i][0] if table.column("token") is not None else ""
            named = named or (m.group(1) if m.group(2) == "px" else width)
            if not _named(named, "layout.md Breakpoints", lost):
                continue
            add(named if named.startswith("breakpoint-") else "breakpoint-" + named, width)
    return out


# ---- two serialisations of the one list -----------------------------------------------------------

def css_text(brand, derived):
    lines = ["/* %s design tokens, generated from .brand/*.md (canonical)." % brand.name,
             "   Regenerate via: %s" % COMMAND,
             "   Import this file and reference the variables; never hard-code brand values. */",
             "", ":root {"]
    section = None
    for t in derived.light:
        if t.section != section:
            lines += ([""] if section else []) + ["  /* %s */" % t.section]
            section = t.section
        lines.append("  %s: %s;" % (t.name, t.value))
    lines.append("}")
    # the dark tokens, under each of the brand's own dark selectors
    for selector in brand.dark_selectors if derived.dark else []:
        levels = re.sub(r"( \})+$", "", selector).split(" { ")
        lines += [""] + ["  " * i + level + " {" for i, level in enumerate(levels)]
        lines += ["  " * len(levels) + "%s: %s;" % (t.name, t.value) for t in derived.dark]
        lines += ["  " * i + "}" for i in reversed(range(len(levels)))]
    return "\n".join(lines) + "\n"


def json_text(brand, derived):
    doc = {"$description": "Machine view of the resolved %s brand, generated from .brand/*.md (canonical) by %s. Shape follows the W3C design-tokens "
                           "draft: groups of { $value, $type }. The dark group holds the dark-theme overrides." % (brand.name, COMMAND)}
    doc.update(_grouped(derived.light))
    if derived.dark:
        doc["dark"] = _grouped(derived.dark)
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def _grouped(tokens):
    out = {}
    for group in _GROUPS:
        members = {t.key: {"$value": t.value, "$type": t.type} for t in tokens if t.group == group}
        if members:
            out[group] = members
    return out


# ---- comparing the committed files with the derivation --------------------------------------------

def differences(brand, derived):
    """One line per row the files cannot carry, per committed token that differs
    from the markdown, in either file, per token a component contract cites that the brand lacks
    or puts words in though it carries none, and per contrast pair whose row is not true."""
    here = _css_values(brand.text("tokens.css"), brand.dark_selectors)
    want = _css_values(css_text(brand, derived), brand.dark_selectors)
    out = _diff("css", here, want)
    try:
        committed = json.loads(brand.text("tokens.json") or "{}")
    except ValueError as why:
        raise BrandError("tokens.json is not valid JSON: %s" % why) from why
    out += _diff("json", _json_values(committed), _json_values(json.loads(json_text(brand, derived))))
    return ["LOST " + line for line in derived.lost] + out + _unknown_in_contracts(brand, derived) + _faint_words(brand, derived) + _untrue_pairs(brand)


def _css_values(text, dark_selectors):
    """{name: (shown, canonical)}, a dark token's name led by [dark]."""
    out = {}
    for block in css.parse(text).blocks:
        lead = "" if block.chain == ":root" else "[dark]" if dark_selectors == [block.chain] else "[%s]" % block.chain
        for d in block.declarations:
            if d.name.startswith("--"):
                out[lead + d.name] = (css.one_line(d.value), cssvalues.canonical(d.value))
    return out


def _json_values(node, trail=()):
    if not isinstance(node, dict):
        return {}
    if "$value" in node:
        value = node["$value"]
        shown = json.dumps(value, ensure_ascii=False) if isinstance(value, list) else css.one_line(str(value))
        return {".".join(trail): (shown, cssvalues.canonical(value, node.get("$type")))}
    out = {}
    for key, child in node.items():
        if not key.startswith("$"):
            out.update(_json_values(child, trail + (key,)))
    return out


def _diff(kind, committed, derived):
    absent = ("(absent)", None)
    return ["DIFF %s %s committed: %s derived: %s" % (kind, name, committed.get(name, absent)[0], derived.get(name, absent)[0])
            for name in list(committed) + [n for n in derived if n not in committed]
            if committed.get(name, absent)[1] != derived.get(name, absent)[1]]


def _unknown_in_contracts(brand, derived):
    """A contract sends an agent only to values the brand chose. A name such as
    --check in prose is no token: only the brand's own prefix counts. A token
    with an opacity is written "--acme-primary @ 10%"."""
    known = {t.name for t in derived.light + derived.dark}
    out = []
    for path in sorted(p for p in brand.files if p.startswith("components/")):
        cited = set(re.findall(r"(?<![\w-])(--[A-Za-z][\w-]*)", brand.text(path)))
        out += ["UNKNOWN %s %s is not a token the brand defines" % (path, name) for name in sorted(cited - known) if brand.owns(name)]
    return out


def _faint_words(brand, derived):
    """A state that puts words in a colour every pairing calls decorative. Many
    rows rightly cite such a colour, for a fill or a border, so a row counts
    when it cites the token and says "Success text" or "words in Success", and
    neither says nor cites a shade of it made for text."""
    faint = {}
    for theme, values in (("light", derived.light), ("dark", derived.dark)):
        for t in values:
            read = colour.parse(t.value)
            kinds = {p.kind for p in brand.pairings if read and p.foreground == read.hex}
            if kinds == {"decorative"}:
                faint.setdefault(t.name, theme)
    out = []
    for path in sorted(p for p in brand.files if p.startswith("components/")):
        for state, change, cited in (row for table in markdown.tables_under(brand.text(path), "States") for row in table.pairs("state", "what changes", "tokens")):
            for name in re.findall(r"--[\w-]+", cited):
                role = re.escape(name[len(brand.prefix):].replace("-", " ").capitalize())
                if name in faint and name + "-text" not in cited and re.search(r"\b(?:[Ww]ords|[Tt]ext) in %s\b(?! \()|\b%s (?:words|text)\b" % (role, role), change):
                    out.append("WORDS %s %s: %s is decorative on every %s background colors.md pairs it with, so it carries no words" % (path, state, name, faint[name]))
    return out


def _untrue_pairs(brand):
    """A pair the brand calls readable has to be: the pages that use it are held
    to its class. A stated ratio may be rounded or cut at its last digit."""
    out = []
    for p in brand.pairings:
        ratio = colour.contrast(p.foreground, p.background)
        shown = "PAIR colors.md Contrast Pairings: %s on %s is %.2f:1" % (p.foreground, p.background, ratio)
        floor = brand.floors.get(p.kind, 0)
        if ratio < floor:
            out.append("%s, and %s text needs %.1f:1" % (shown, p.kind, floor))
        stated = re.match(r"~?\s*(\d+(?:\.(\d+))?)(?::1)?(?![\w.])", p.stated)
        if stated and abs(float(stated.group(1)) - ratio) >= 10 ** -len(stated.group(2) or ""):
            out.append("%s, and the row states %s" % (shown, p.stated))
    return out


def drift(brand):
    """What a check says when tokens.css no longer follows the markdown."""
    if "tokens.css" not in brand.files:
        return []
    try:
        derived = derive(brand)
    except BrandError as why:
        return ["token drift not checked: %s" % why]
    out = []
    for tokens, theme, values in ((derived.light, "", brand.tokens[0]), (derived.dark, " (dark theme)", brand.tokens[1])):
        for t in tokens:
            if t.name in values and cssvalues.canonical(values[t.name]) != cssvalues.canonical(t.value):
                out.append("tokens.css %s: %s does not match %s: %s%s" % (t.name, css.one_line(values[t.name]), t.source, t.value, theme))
    return out

#!/usr/bin/env bash
# Spec: a brand filled in from petals' templates is a brand petals' scripts
# read, whatever its token prefix. The fixture (test/fixtures/brand-template)
# is the seven templates filled in for larch, a fictional brand whose prefix
# is --larch-. The templates must write the headings, table columns and CSS
# blocks the scripts parse; petals tokens must derive every token from
# them; petals check must judge a page by them; and petals review's index must use
# the brand's own prefix. A brand that declares no single prefix gets no
# token-drift comparison, said aloud, and no guessed prefix; everything else
# is still judged. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
FX=test/fixtures/brand-template/.brand

P=$(mktemp -d)
mkdir -p "$P/fakebin" "$P/proj/drafts"
printf '#!/bin/sh\nfor a in "$@"; do mv "$a" "%s/.t-$(basename "$a")"; done\n' "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
cleanup() { (cd "$P/proj" && PATH="$P/fakebin:$PATH" "$PETALS" review --stop >/dev/null 2>&1); rm -rf "$P"; }
trap cleanup EXIT

# 1. the fixture is the templates filled in: every heading, table header and
#    CSS custom property a template writes is in the filled file
python3 -I - petals/templates "$FX" <<'PY'
import os, re, sys
tdir, fdir = sys.argv[1:3]
PH = re.compile(r"\{\{[A-Z0-9_]+\}\}")
fails = 0

def norm(line):
    s = line.strip()
    if s.startswith("|"):
        return "|".join(c.strip() for c in s.strip("|").split("|"))
    return " ".join(s.split())

def asked(text, filled):
    """The template without the sections it marks as Optional and the filled
    file leaves out."""
    return re.sub(r"^(## [^\n]*)\n\n<!-- Optional:.*?(?=^## |\Z)", lambda m: m.group(0) if m.group(1) in filled.split("\n") else "", text, flags=re.M | re.S)

def structure(text):
    lines = text.split("\n")
    out, fence = [], False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            if re.match(r"\s*--[^:]+:", line):
                out.append(norm(line))
            continue
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if re.match(r"#{1,6}\s", line):
            out.append(norm(line))
        elif line.lstrip().startswith("|") and re.fullmatch(r"\s*\|[\s:|-]+\|\s*", nxt):
            out.append(norm(line))
    return out

def pattern(line):
    return re.compile(".+?".join(re.escape(p) for p in PH.split(line)) + "$")

def ok(cond, msg, detail=()):
    global fails
    print(("ok - " if cond else "not ok - ") + msg)
    for d in detail:
        print("# " + d)
    if not cond:
        fails += 1

for name in ["DESIGN.md", "colors.md", "components.md", "identity.md", "layout.md", "typography.md", "voice.md"]:
    tmpl = open(os.path.join(tdir, name), encoding="utf-8").read()
    filled = open(os.path.join(fdir, name), encoding="utf-8").read()
    have = structure(filled)
    missing = [s for s in structure(asked(tmpl, filled)) if not any(pattern(s).match(h) for h in have)]
    ok(not missing, "templates/%s: the filled file has every heading, table header and CSS property it writes" % name,
       ["missing: " + m for m in missing])
    ok("\u2014" not in tmpl, "templates/%s carries no em dash" % name)
    ok(not PH.search(filled), "the filled %s leaves no placeholder" % name, PH.findall(filled))

colors = open(os.path.join(tdir, "colors.md"), encoding="utf-8").read()
props = [l.strip() for b in re.findall(r"```css\n(.*?)```", colors, flags=re.S) for l in b.split("\n") if l.strip().startswith("--")]
ok(props and all(p.startswith("--{{PREFIX}}-") for p in props),
   "templates/colors.md declares every custom property under the brand's {{PREFIX}}",
   [p for p in props if not p.startswith("--{{PREFIX}}-")])
ok(re.search(r'^\[data-theme="dark"\] \{', colors, flags=re.M) is not None,
   'templates/colors.md writes the dark theme as a [data-theme="dark"] block')
sys.exit(fails)
PY
fails=$((fails + $?))

# 2. petals tokens derives the brand: every colour in light and dark, the
#    fonts, spacing, layout, radius, strokes, shadows and motion
cp -R "$FX" "$P/larch"
out=$("$PETALS" tokens "$P/larch" 2>&1); rc=$?
is "petals tokens derives the larch brand" "$rc" 0
[ "$rc" -eq 0 ] || printf '%s\n' "$out" | sed 's/^/# /'
css=$(cat "$P/larch/tokens.css" 2>/dev/null)
python3 -I - "$FX/colors.md" "$P/larch/tokens.css" "$P/larch/tokens.json" <<'PY'
import json, re, sys
md, css_path, json_path = sys.argv[1:4]
fails = 0
def blocks(text, sel):
    return dict(m for b in re.findall(sel + r"\s*\{(.*?)\}", text, flags=re.S)
                for m in re.findall(r"(--[\w-]+)\s*:\s*(#[0-9A-Fa-f]{6})\s*;", b))
src = "".join(re.findall(r"```css\n(.*?)```", open(md, encoding="utf-8").read(), flags=re.S))
try:
    css = open(css_path, encoding="utf-8").read()
    doc = json.load(open(json_path, encoding="utf-8"))
except (OSError, ValueError):
    css, doc = "", {}
for theme, sel in (("light", r":root"), ("dark", r'\[data-theme="dark"\]')):
    want, got = blocks(src, sel), blocks(css, sel)
    missing = ["%s: %s" % kv for kv in want.items() if got.get(kv[0]) != kv[1]]
    ok = bool(want) and not missing
    print(("ok - " if ok else "not ok - ") + "every %s colour colors.md declares is a token with its value (%d)" % (theme, len(want)))
    for m in missing:
        print("# missing " + m)
    fails += 0 if ok else 1
ok = doc.get("color", {}).get("primary", {}).get("$value") == "#2F6B4F" and doc.get("dark", {}).get("color", {}).get("primary", {}).get("$value") == "#7FC29B"
print(("ok - " if ok else "not ok - ") + "tokens.json carries the colours in both themes")
fails += 0 if ok else 1
sys.exit(fails)
PY
fails=$((fails + $?))
t "the heading font is a token" "--larch-font-heading: 'Fraunces', Georgia, serif;" "$css"
t "the body font is a token" "--larch-font-body: 'Inter', system-ui, sans-serif;" "$css"
t "the code font is a token" "--larch-font-code: 'Space Mono', ui-monospace, monospace;" "$css"
t "a spacing step is a token" '--larch-space-sm: 16px;' "$css"
t "the container width is a token" '--larch-container-max: 1120px;' "$css"
t "the gutter is a token" '--larch-gutter: 24px;' "$css"
t "a named breakpoint is a token" '--larch-breakpoint-wide: 1024px;' "$css"
t "a radius is a token" '--larch-radius-sm: 4px;' "$css"
t "a stroke is a token" '--larch-stroke-hairline: 1px;' "$css"
t "a shadow recipe is a token" '--larch-shadow-lift: 0 4px 16px rgba\(31, 42, 36, 0\.12\);' "$css"
t "the easing is a token" '--larch-ease: cubic-bezier\(0\.2, 0, 0, 1\);' "$css"
t "a duration is a token" '--larch-dur-micro: 0\.15s;' "$css"
t "the header names the brand from identity.md" '^/\* larch design tokens' "$css"
absent "no token carries plotplot's prefix" '--pp-' "$css"
out=$("$PETALS" tokens "$P/larch" --check 2>&1); rc=$?
is "--check passes after deriving" "$rc" 0

# 3. petals check judges a page by the larch brand: palette, documented contrast
#    pairs and the faces' weights and styles
cat > "$P/probe.css" <<'CSS'
.ok { color: #1F2A24; background: #F6F3EA; }
.off { color: #123456; }
.moss { color: #628C6C; background: #F6F3EA; }
.warn { color: #9A6A12; background: #F6F3EA; }
.heavy { font-family: var(--larch-font-heading); font-weight: 800; }
.slant { font-family: 'Inter', sans-serif; font-style: italic; }
.fine { font-family: var(--larch-font-heading); font-weight: 600; }
CSS
out=$("$PETALS" check "$P/probe.css" --brand "$FX" 2>&1); rc=$?
is "the probe page fails the check" "$rc" 1
n "an on-palette reading pair passes" 'line 1:' "$out"
t "an off-palette hex is an error" 'ERROR \[color\] line 2: #123456 is not in the palette' "$out"
t "a documented decorative pair set as words is an error" 'ERROR \[color\] line 3: #628C6C on #F6F3EA .*documented decorative-only pair' "$out"
n "a documented large pair at 4.26:1 meets its minimum" 'line 4:' "$out"
t "a weight the heading face does not ship is an error" 'ERROR \[typography\] line 5: "Fraunces" has no weight 800' "$out"
t "an italic the body face does not ship is an error" 'ERROR \[typography\] line 6: "Inter" has no italic' "$out"
n "a weight the face ships passes" 'line 7:' "$out"

# 4. petals check's [tokens] warnings compare tokens.css with the markdown under
#    the brand's prefix
printf '.x { color: #1F2A24; background: #F6F3EA; }\n' > "$P/clean.css"
out=$("$PETALS" check "$P/clean.css" --brand "$P/larch" 2>&1)
t "tokens in step with the markdown pass" '^Result: PASS' "$out"
n "tokens in step with the markdown raise no [tokens] warning" '\[tokens\]' "$out"
cp -R "$P/larch" "$P/stale"
subst "$P/stale/tokens.css" '--larch-primary: #2F6B4F;' '--larch-primary: #2F6B50;'
subst "$P/stale/tokens.css" "--larch-font-heading: 'Fraunces'" "--larch-font-heading: 'Inter'"
out=$("$PETALS" check "$P/clean.css" --brand "$P/stale" 2>&1)
t "a stale colour token is named under the brand's prefix" 'WARNING \[tokens\] tokens.css --larch-primary: #2F6B50 does not match colors.md: #2F6B4F' "$out"
t "a stale font token is named under the brand's prefix" 'WARNING \[tokens\] tokens.css --larch-font-heading: [^ ]Inter., Georgia, serif does not match typography.md: .Fraunces., Georgia, serif' "$out"

# 5. a brand that declares no single prefix: petals tokens refuses it; the
#    check skips only the token-drift comparison, says why, and judges the rest
cp -R "$P/larch" "$P/mixed"
subst "$P/mixed/colors.md" '--larch-info: #3B6A8A;' '--color-info: #3B6A8A;'
out=$("$PETALS" tokens "$P/mixed" 2>&1); rc=$?
is "petals tokens exits 4 when colors.md mixes prefixes" "$rc" 4
t "it names the prefixes it found" 'petals tokens: .*--larch-.*--color-' "$out"
out=$("$PETALS" check "$P/clean.css" --brand "$P/mixed" 2>&1); rc=$?
is "petals check still passes a clean page when colors.md mixes prefixes" "$rc" 0
t "petals check says the token drift was not checked, and why" 'WARNING \[tokens\] token drift not checked: .*--larch-.*--color-' "$out"
out=$("$PETALS" check "$P/probe.css" --brand "$P/mixed" 2>&1); rc=$?
is "petals check still judges the rest of the brand when colors.md mixes prefixes" "$rc" 1

# 6. petals review's index page is styled with the brand's own tokens
cp -R "$P/larch" "$P/proj/.brand"
printf '<!doctype html><title>plan</title><h1>The plan</h1>\n' > "$P/proj/drafts/plan.html"
out=$(cd "$P/proj" && PATH="$P/fakebin:$PATH" "$PETALS" review drafts/plan.html --no-open 2>&1); rc=$?
is "petals review starts on the larch brand" "$rc" 0
index=$(cat "$P/proj/.petals-review/index.html" 2>/dev/null)
t "the index uses the brand's prefix" 'var\(--larch-bg\)' "$index"
absent "the index carries no other prefix" 'var\(--pp-' "$index"
undefined=$(printf '%s\n' "$index" | grep -oE 'var\(--[a-z0-9-]+\)' | sed -E 's/var\((.*)\)/\1/' | sort -u | while read -r v; do grep -q -e "^  $v:" "$P/proj/.brand/tokens.css" || echo "$v"; done)
if [ -n "$index" ] && [ -z "$undefined" ]; then pass "every token the index uses is one the brand defines"
else echo "not ok - every token the index uses is one the brand defines"; printf '# undefined: %s\n' $undefined; fails=$((fails+1)); fi
out=$("$PETALS" check "$P/proj/.petals-review/index.html" --brand "$P/proj/.brand" 2>&1)
t "the index passes petals check against the larch brand" '^Result: PASS' "$out"

# 5. a family of two products, its layers filled in from templates/products/
fill() { sed -e "s/{{PRODUCT_NAME}}/$2/" -e 's/{{PRODUCT_CANONICAL_TERM}}/week plan/' -e 's/{{PRODUCT_AVOIDED_SYNONYMS}}/weekly schedule/' \
  -e 's/{{PRODUCT_FORBIDDEN_TERM}}/crush it/' -e 's/{{[A-Z_]*}}/not specified/' "petals/templates/products/$1"; }
cp -R "$FX" "$P/family"
for product in nara kori; do
  mkdir -p "$P/family/products/$product"
  for f in identity.md voice.md; do fill $f $product > "$P/family/products/$product/$f"; done
done
printf '<p style="color: #2E6E8E">Your weekly schedule will crush it.</p>\n' > "$P/page.html"
nara=$("$PETALS" check "$P/page.html" --brand "$P/family" --product nara 2>&1)
t "another product's accent is warned about by name" "WARNING \\[color\\] line 1: #2E6E8E is kori's product accent" "$nara"
t "the layer's forbidden term is an error" 'ERROR \[voice\] line 1: "crush it"' "$nara"
t "the layer's terminology is a warning" 'WARNING \[voice\] line 1: .*week plan' "$nara"
kori=$("$PETALS" check "$P/page.html" --brand "$P/family" --product kori 2>&1)
n "a product's own accent passes" 'product accent' "$kori"
"$PETALS" check "$P/page.html" --brand "$P/family" >/dev/null 2>&1; is "with two layers and none chosen, the check asks" "$?" 2
"$PETALS" check "$P/page.html" --brand "$P/family" --product nora >/dev/null 2>&1; is "a product the brand does not have is refused, never judged" "$?" 2
t "each product's accent is a token" '--larch-kori: #2E6E8E;' "$css"

finish

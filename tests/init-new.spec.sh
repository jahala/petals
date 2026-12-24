#!/usr/bin/env bash
# Spec: petals system --write turns a direction and a brief into a whole brand:
# the files an extracted brand has, each generated line marked, what nobody
# decided left as "undecided", and a receipt. petals' own commands accept it
# unchanged (#5). Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
FX=test/fixtures/directions
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
export XDG_STATE_HOME="$P/state"

for req in "$FX"/*.request.json; do
  base=$(basename "$req" .request.json); D="$P/$base"; mkdir "$D"
  "$PETALS" system "$req" --brief "$FX/fernway.brief.json" --write "$D/.brand" >/dev/null 2>"$D/err"; is "$base: the brand is written" "$?" 0
  is "$base: it has the files an extracted brand has, and a receipt" "$(cd "$D/.brand" && find . -type f | LC_ALL=C sort | tr '\n' ' ')" \
    "./DESIGN.md ./colors.md ./components.md ./identity.md ./layout.md ./receipt.md ./tokens.css ./tokens.json ./typography.md ./voice.md "
  out=$("$PETALS" tokens "$D/.brand" --check 2>&1); is "$base: its tokens and contrast pairs agree with the markdown" "$?" 0
  absent "$base: no value is skipped" '^SKIP' "$out"
  absent "$base: no blank of the form is left" '\{\{' "$(cat "$D"/.brand/*.md)"
  absent "$base: no em dash" '—' "$(cat "$D"/.brand/*)"
  # a page that uses every token the way the brand says passes the brand's own check
  python3 -I - "$D" <<'PY'
import json, re, sys
d = sys.argv[1]
css = open(d + "/.brand/tokens.css").read()
p = re.search(r"--(\w+)-primary:", css).group(1)
fonts = re.search(r"```html\n(.*?)```", open(d + "/.brand/typography.md").read(), re.S).group(1)
rules = "html{font-synthesis:none}body{color:var(--%s-text);background:var(--%s-bg);font-family:var(--%s-font-body)}" % (p, p, p)
rules += "h1{font-family:var(--%s-font-heading);font-weight:%s}" % (p, re.search(r"\| h1 \|[^|]+\|[^|]+\| (\d+)", open(d + "/.brand/typography.md").read()).group(1))
rules += "".join(".b%d{color:var(--%s-%s);background:var(--%s-%s)}" % (i, p, f, p, b) for i, (f, b) in enumerate((("on-primary", "primary"), ("text-soft", "surface"), ("error", "bg"), ("info", "surface"))))
rules += "".join(".s%d{box-shadow:var(--%s)}" % (i, n) for i, n in enumerate(re.findall(r"--(\w+-shadow-\w+):", css)))
open(d + "/page.html", "w").write("<!doctype html><html lang=en><head><title>Plan</title>%s<style>%s\n%s</style></head><body><h1>Plan a walk</h1></body></html>" % (fonts, css, rules))
PY
  out=$("$PETALS" check "$D/page.html" --brand "$D/.brand" 2>&1); code=$?
  if [ "$base" = seeded-exact ]; then t "$base: text on a fill that can only carry large type is asked to be large" 'Result: ' "$out"
  else is "$base: a page built from its tokens passes its own check" "$code" 0; fi
  absent "$base: no warning either" '^(WARNING|petals: )' "$out"
done

D="$P/hue-only/.brand"
t "a generated line says so" '^\| Primary \| #[0-9A-F]{6} .*\| <!-- generated -->$' "$(cat "$D/colors.md")"
t "every scale is there" '^  --fernway-space-3xl: 64px;$' "$(cat "$D/tokens.css")"
t "and the breakpoints" '^  --fernway-breakpoint-wide: 1024px;$' "$(cat "$D/tokens.css")"
t "the owner's own seed is not marked" '^  --quince-primary: #F2B705;$' "$(cat "$P/seeded-exact/.brand/colors.md")"
absent "nor in the palette table" '^\| Primary \| #F2B705 \| rgb.*generated' "$(cat "$P/seeded-exact/.brand/colors.md")"
"$PETALS" system "$FX/hue-only.request.json" --write "$P/bare" >/dev/null 2>&1; is "a brand without a brief is written" "$?" 0
t "a label with nothing under it says undecided" '^undecided$' "$(grep -A2 'Primary Attributes' "$P/bare/DESIGN.md")"
absent "a breakpoint petals does not use has no row" '^\| Wide \|' "$(cat "$P/bare/DESIGN.md")"
t "a table without rows says undecided instead" '^undecided$' "$(grep -A2 '^## Terminology' "$P/bare/voice.md")"
absent "and its header goes" '^\| Use \| Not' "$(cat "$P/bare/voice.md")"
is "every line with a colour or a size petals chose is marked" "$(python3 -I -c '
import re, sys
print(sum(1 for n in ("colors", "typography", "layout", "components") for l in open(sys.argv[1] + "/" + n + ".md").read().split("\n")
          if re.search(r"#[0-9A-F]{6}|\d(?:px|rem|s)\b", l) and "generated" not in l and "<link" not in l and not l.startswith("Classes:")))' "$D")" 0
n=$(cat "$D/typography.md" "$D/layout.md" "$D/components.md" | grep -c undecided); is "nothing a system decides is left undecided" "$n" 0
t "the brief is the owner's word, so it carries no mark" '^\| Audience \| People who walk alone in the hills \|$' "$(cat "$D/identity.md")"
t "what nobody decided says undecided" '^\| Tagline \| undecided \|$' "$(cat "$D/identity.md")"
t "the receipt keeps the brief" 'People who walk alone in the hills' "$(cat "$D/receipt.md")"
t "and the request" '"loudness": "quiet"' "$(cat "$D/receipt.md")"
t "and the pairs to look at" 'error and warning' "$(cat "$D/receipt.md")"
printf 'We conquer the hill.\n' > "$P/copy.md"
t "a term the brief rules out is held" 'conquer.*walk' "$("$PETALS" check "$P/copy.md" --brand "$D" 2>&1)"

"$PETALS" system "$FX/hue-only.request.json" --brief "$FX/fernway.brief.json" --write "$D" >/dev/null 2>"$P/err"; is "a brand that exists is never written over" "$?" 2
t "and it says so" 'already' "$(cat "$P/err")"
printf '{"audience": "x", "colour": "red"}' > "$P/bad.json"
"$PETALS" system "$FX/hue-only.request.json" --brief "$P/bad.json" --write "$P/new" >/dev/null 2>"$P/err"; is "a brief with an unknown field exits 2" "$?" 2
t "and names it" 'colour' "$(cat "$P/err")"
[ ! -e "$P/new" ]; ok "and nothing is written"
# ---- what the owner said stays said ----
python3 -I - "$FX" "$P" <<'PY'
import json, sys
fx, p = sys.argv[1:]
r = json.load(open(fx + "/high-contrast.request.json"))
r.update(idea="A lamp in a window at four in the morning.", text="large")
json.dump(r, open(p + "/said.json", "w"))
json.dump({"avoid": [{"term": "optimise"}], "never": ["Never look like a bank"]}, open(p + "/said.brief.json", "w"))
PY
S="$P/said"; "$PETALS" system "$P/said.json" --brief "$P/said.brief.json" --write "$S/.brand" >/dev/null 2>&1; is "an idea, larger text, and an avoided word without a replacement are taken" "$?" 0
holds "that brand is there to look at" [ -f "$S/.brand/colors.md" ]
all=$(cat "$S"/.brand/*.md 2>/dev/null)
t "DESIGN.md opens with the idea" '^A lamp in a window at four in the morning\.$' "$all"
t "what must never be is the owner's, unmarked" '^- Never look like a bank$' "$all"
t "nobody's replacement is undecided" '\| optimise \| undecided \| undecided \|$' "$all"
t "larger text is larger" 'text-body: 1\.125rem' "$(cat "$S/.brand/tokens.css" 2>/dev/null)"
t "the largest heading fits a phone through its token" 'text-h1: clamp\([0-9.]+rem, [0-9.]+vw, [0-9.]+rem\)' "$(cat "$S/.brand/tokens.css" 2>/dev/null)"
t "who turns the lights out is said" 'data-theme="dark"` on `<html>` turns the dark theme on\. Follow the device' "$all"
said=$(python3 -B -I - "$FX" "$P" "$PETALS" <<'PY'
# at every loudness and both text sizes, the page title stays above a section's
import json, os, re, subprocess, sys
fx, p, petals = sys.argv[1:]
for loud in ("quiet", "balanced", "loud"):
    for size in ("standard", "large"):
        r = json.load(open(fx + "/hue-only.request.json"))
        r.update(loudness=loud, text=size)
        at = "%s/steps-%s-%s" % (p, loud, size)
        json.dump(r, open(at + ".json", "w"))
        subprocess.run([petals, "system", at + ".json", "--write", at + "/.brand"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        css = open(at + "/.brand/tokens.css").read()
        phone, h2 = (float(re.search(form, css).group(1)) for form in (r"text-h1: clamp\(([0-9.]+)rem", r"text-h2: ([0-9.]+)rem"))
        if not phone > h2:
            print(loud, size, phone, h2)
print("done")
PY
)
is "on a phone the page title is larger than a section's, at every loudness" "$said" done
printf '<!doctype html><html lang="en"><title>x</title><p>We optimise your day</p></html>\n' > "$S/page.html"
out=$("$PETALS" check "$S/page.html" --brand "$S/.brand" 2>&1)
t "the check names the word" '"optimise" is a forbidden term\. Say it another way' "$out"; n "and never offers undecided as advice" 'undecided' "$out"
t "a brand made for high contrast says so" 'Body text meets 7:1' "$all"
soft=$(sed -nE 's/.*-text-soft: (#[0-9A-F]{6});.*/\1/p' "$S/.brand/tokens.css" 2>/dev/null | head -1)
python3 -B - petals/lib "$S/.brand" "$soft" <<'PY'
# soft text made lighter, to between 4.5 and 7, with every row and ratio true
import glob, re, sys
sys.path.insert(0, sys.argv[1])
from petals import colour
at, soft = sys.argv[2:]
text = open(at + "/colors.md").read()
grounds = re.findall(r"%s on [\w ]+ (#[0-9A-F]{6}) \|" % soft, text)
new = next(h for h in ("#%02X%02X%02X" % (n, n, n) for n in range(60, 200)) if min(colour.contrast(h, g) for g in grounds) < 5.6)
def row(m):
    return "%s on %s | %.2f |" % (new, m.group(1), colour.contrast(new, m.group(2)))
text = re.sub(soft + r" on ([\w ]+ (#[0-9A-F]{6})) \| [0-9.]+ \|", row, text).replace(soft, new)
open(at + "/colors.md", "w").write(text)
PY
"$PETALS" tokens "$S/.brand" >/dev/null 2>&1
out=$("$PETALS" tokens "$S/.brand" --check 2>&1); is "and a later colour under 7:1 fails it, though it passes 4.5" "$?" 1
t "with the brand's own floor named" 'reading text needs 7\.0:1' "$out"
finish

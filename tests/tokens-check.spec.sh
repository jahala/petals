#!/usr/bin/env bash
# Spec: petals tokens derives tokens.css and tokens.json from the brand's
# markdown, and --check exits 1 listing each token where the committed files
# and the markdown disagree. Known case: plotplot v1.9.0, whose
# committed tokens were hand-edited; every difference --check reports there
# must be one recorded, with its reason, in
# test/fixtures/tokens/v1.9.0-known-differences.txt. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
KNOWN=test/fixtures/tokens/v1.9.0-known-differences.txt
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
cp -R test/fixtures/brand-plotplot-v1.9.0/.brand "$P/v19"

# 1. the known case: every difference is a recorded hand edit, and none is missed
out=$("$PETALS" tokens "$P/v19" --check 2>&1); rc=$?
[ "$rc" -eq 1 ]; ok "v1.9.0: --check exits 1 on hand-edited tokens" "(rc $rc)"
reported=$(printf '%s\n' "$out" | grep -oE '^DIFF [a-z]+ [^ ]+' | sort -u)
recorded=$(grep -oE '^DIFF [a-z]+ [^ ]+' "$KNOWN" 2>/dev/null | sort -u)
[ -n "$reported" ] && [ "$reported" = "$recorded" ]; ok "v1.9.0: every reported difference is recorded with a reason, and every recorded one is reported"
absent "v1.9.0: no difference without a reason in the record" '^DIFF [^#]*$' "$(cat "$KNOWN" 2>/dev/null)"
cmp -s test/fixtures/brand-plotplot-v1.9.0/.brand/tokens.css "$P/v19/tokens.css"; ok "--check writes nothing"

# 2. derive, then check: a fresh derivation matches itself, once colors.md's
# dark block declares the band its variants table already has (#127)
out=$("$PETALS" tokens "$P/v19" --check 2>/dev/null)
t "v1.9.0: the dark value the CSS block forgot is named" '^LOST .*: Band is #211A12 in the dark theme' "$out"
is "v1.9.0: and it is the only one" "$(grep -c '^LOST' <<< "$out")" 1
subst "$P/v19/colors.md" '  --pp-umbel: #5F6A18;' '  --pp-bg-band: #211A12;
  --pp-umbel: #5F6A18;'
"$PETALS" tokens "$P/v19" >/dev/null 2>&1
out=$("$PETALS" tokens "$P/v19" --check 2>&1); rc=$?
[ "$rc" -eq 0 ]; ok "freshly derived tokens pass --check" "$out"

# 3. the derivation reads the brand's own declarations
css=$(cat "$P/v19/tokens.css")
t "colour tokens come from colors.md's CSS blocks" '--pp-petals: #CC6A37;' "$css"
t "dark overrides come from colors.md's dark block" '--pp-umbel: #5F6A18;' "$(awk '/data-theme="dark"/,/}/' "$P/v19/tokens.css")"
t "the terminal colours keep the brand's names" '--pp-term-bg: #1C1610;' "$css"
t "a stroke token carries its width only" '--pp-stroke-hairline: 1px;' "$css"
t "a shadow token is the recipe without backticks" '--pp-shadow-lift: 0 2px 4px rgba\(58, 39, 24, 0\.05\)' "$css"
absent "no table header becomes a token" '--pp-(space-)?[Tt]oken' "$css"
absent "no row label becomes a colour token" '--pp-(find|shape|build|ship):' "$css"
absent "no prose value becomes a token" '→|over 0\.' "$css"
absent "the generated files carry no em dash" '—' "$css$(cat "$P/v19/tokens.json")"
# 4. one model feeds both files: every CSS token has its JSON twin with the same value
python3 -I - "$P/v19/tokens.css" "$P/v19/tokens.json" <<'PY' | sed 's/^/# /'
import json, re, sys
css = re.sub(r'/\*.*?\*/', '', open(sys.argv[1]).read(), flags=re.S)
root = dict(re.findall(r'(--pp-[\w-]+)\s*:\s*([^;]+);', css.split('[data-theme')[0]))
vals = set()
def walk(x):
    if isinstance(x, dict):
        if '$value' in x: vals.add(json.dumps(x['$value']) if not isinstance(x['$value'], str) else x['$value'])
        else: [walk(v) for k, v in x.items() if not k.startswith('$')]
walk(json.load(open(sys.argv[2])))
missing = [k for k, v in root.items() if ' '.join(v.split()) not in vals]
print("missing-in-json:", len(missing), missing[:5])
sys.exit(1 if missing else 0)
PY
[ "${PIPESTATUS[0]}" -eq 0 ]; ok "every :root token has its value in tokens.json"

# 5. a markdown change the tokens did not follow is caught by name
subst "$P/v19/colors.md" '--pp-petals: #CC6A37;' '--pp-petals: #CC6A38;'
subst "$P/v19/colors.md" '| petals | #CC6A37 |' '| petals | #CC6A38 |'
out=$("$PETALS" tokens "$P/v19" --check 2>&1); rc=$?
[ "$rc" -eq 1 ]; ok "a stale token fails --check" "(rc $rc)"
t "the stale token is named with both values" 'DIFF css --pp-petals .*#CC6A37.*#CC6A38' "$out"
# 6. breakpoints take their names from a Token column when the table has one
cp -R test/fixtures/brand-plotplot-v1.9.0/.brand "$P/named"
python3 -I - "$P/named/layout.md" <<'PY'
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
s = s.replace("| Breakpoint | What changes |\n|------------|--------------|\n| 880px |", "| Breakpoint | Token | What changes |\n|------------|-------|--------------|\n| 880px | breakpoint-stack |")
s = s.replace("| 520px | Dense", "| 520px | breakpoint-dense | Dense")
open(p, "w", encoding="utf-8").write(s)
PY
"$PETALS" tokens "$P/named" >/dev/null 2>&1
t "a Token column names the breakpoint" '--pp-breakpoint-stack: 880px;' "$(cat "$P/named/tokens.css")"
t "a Token column names the second breakpoint" '--pp-breakpoint-dense: 520px;' "$(cat "$P/named/tokens.css")"

# 7. a contrast pair the brand calls readable has to be (#103)
cp -R test/fixtures/brand-template/.brand "$P/pair"; "$PETALS" tokens "$P/pair" >/dev/null 2>&1
"$PETALS" tokens "$P/pair" --check >/dev/null 2>&1; is "a brand whose pairs are true passes" "$?" 0
subst "$P/pair/colors.md" '#F6F3EA | 2.65 | decorative' '#F6F3EA | 2.95 | reading'
out=$("$PETALS" tokens "$P/pair" --check 2>/dev/null); is "a pair that misses its class fails --check" "$?" 1
t "with the ratio it has and the one it needs" '^PAIR .*#C98A1B on #F6F3EA is 2\.65:1, and reading text needs 4\.5:1' "$out"
t "and a stated ratio that is not the measured one" '^PAIR .*is 2\.65:1, and the row states 2\.95' "$out"

# 8. a row the tokens cannot carry is said by both commands, and is no match (#125, #127)
cp -R test/fixtures/brand-template/.brand "$P/lost"
printf '\n## Breakpoints\n\n| Breakpoint | Token | What changes |\n|---|---|---|\n| 380px | small phone | x |\n' > "$P/lost/layout.md"
python3 -I - "$P/lost/colors.md" <<'PY'
import re, sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
s, n = re.subn(r"\n[^\n]*--larch-accent: #E0A83A[^\n]*", "", s); assert n == 1
open(p, "w", encoding="utf-8").write(s)
PY
out=$("$PETALS" tokens "$P/lost" 2>&1)
t "petals tokens names a row whose name CSS cannot hold" '^LOST layout\.md Breakpoints: "small phone" is no token name' "$out"
t "and a dark value no dark block declares" '^LOST colors\.md Light / Dark Mode Variants: Accent is #E0A83A in the dark theme' "$out"
absent "nothing with a space in its name is written" 'small phone' "$(cat "$P/lost/tokens.css" "$P/lost/tokens.json")"
out=$("$PETALS" tokens "$P/lost" --check 2>/dev/null); is "--check fails on both" "$?" 1
is "and names each once" "$(grep -c '^LOST ' <<< "$out")" 2
absent "and does not call them a match" 'tokens match' "$out"

# 9. two rows on one line: the second was read by nobody, and nothing said so (#148)
cp -R test/fixtures/brand-template/.brand "$P/glued"
python3 -I - "$P/glued/colors.md" <<'PY'
import re, sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read(); head, tail = s.split("## Contrast Pairings", 1)
tail, n = re.subn(r"(\|[^\n]*? on [^\n]*\|)\n(\|[^\n]*? on )", r"\1\2", tail, count=1); assert n == 1
open(p, "w", encoding="utf-8").write(head + "## Contrast Pairings" + tail)
PY
out=$("$PETALS" tokens "$P/glued" 2>&1)
t "two rows on one line are named" '^LOST colors\.md: the row "[^"]+" has [0-9]+ cells under [0-9]+ headings' "$out"
finish

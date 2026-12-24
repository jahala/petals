#!/usr/bin/env bash
# Spec for petals/scripts/petals tokens
# Run from the repo root: bash tests/export-tokens.spec.sh
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh


# Runs against a scratch copy of the frozen fixture brand, so the spec never
# writes into the repository; the scratch folder is removed on exit.
SCRATCH=$(mktemp -d); trap 'rm -rf "$SCRATCH"' EXIT
cp -R test/fixtures/brand-plotplot-v2.0.0/.brand "$SCRATCH/.brand"
BRAND="$SCRATCH/.brand"

# Test a: Script runs successfully
OUT=$("$PETALS" tokens "$BRAND" 2>&1); RC=$?
t "script exits 0" '0' "$RC"

# Test b: tokens.css contains expected CSS variables
CSS=$(cat "$BRAND/tokens.css")
t "tokens.css has --pp-primary" '--pp-primary:' "$CSS"
t "tokens.css has --pp-accent" '--pp-accent:' "$CSS"

# Test c: tokens.json is valid JSON
if python3 -c "import json; json.load(open('$BRAND/tokens.json'))" 2>/dev/null; then
  pass "tokens.json is valid JSON"
else
  fail "tokens.json is valid JSON"
fi

# Test d: CSS comment header contains brand name (from identity.md Brand Name field)
BRAND_NAME=$(awk -F'|' '/Brand Name/ {gsub(/^[[:space:]]+|[[:space:]]+$/,"",$3); print $3; exit}' "$BRAND/identity.md")
t "CSS header has brand name \"$BRAND_NAME\"" "$BRAND_NAME" "$(head -3 "$BRAND/tokens.css")"

# Test e: No hex values in tokens.css outside the colors.md palette
PALETTE_HEXES=$(grep -ohE '#[0-9A-Fa-f]{6}' "$BRAND/colors.md" | tr 'a-f' 'A-F' | sort -u)
EXTRA=$(grep -ohE '#[0-9A-Fa-f]{6}' "$BRAND/tokens.css" | tr 'a-f' 'A-F' | sort -u | while read h; do echo "$PALETTE_HEXES" | grep -qF "$h" || echo "$h"; done)
t "no hex in tokens.css outside palette" '' "$EXTRA"

# Test f: Missing brand directory → exit non-zero with error message
OUT_MISSING=$("$PETALS" tokens /nonexistent/brand/dir/99999 2>&1); RC_MISSING=$?
t "missing brand dir exit non-zero" '[1-9]' "$RC_MISSING"
t "missing brand dir says there is no brand" 'no brand at' "$OUT_MISSING"

finish

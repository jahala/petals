#!/usr/bin/env bash
# Spec: petals check flags a rule that asks a face for a weight or style it does
# not have, so the browser fakes it, unless font-synthesis: none covers the
# page; petals fix-typography writes that override. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
BRAND=test/fixtures/brand-plotplot-v1.9.0/.brand
FX=test/fixtures/typography

out=$("$PETALS" check "$FX/reference-product-v1.7.0.html" --brand "$BRAND" --product petals 2>&1)
t "v1.7.0 page: the heading face is asked for a weight it lacks" 'ERROR \[typography\] line [0-9]+: .*"Protest Riot" has no weight 520' "$out"
out=$("$PETALS" check "$FX/reference-product-v1.9.0.html" --brand "$BRAND" --product petals 2>&1)
n "v1.9.0 page: font-synthesis none covers it" 'has no (weight|italic)' "$out"

PROBE=$(mktemp -d); trap 'rm -rf "$PROBE"' EXIT
cat > "$PROBE/rules.css" <<'CSS'
/* a stray } and { in a comment must not become a selector */
.a { font-family: "Hanken Grotesk"; font-weight: 800; }
.b { font-family: "Hanken Grotesk"; font-weight: 600; }
.c { font-family: var(--pp-font-heading); font-style: italic; }
h2 { font-family: var(--font-heading); }
.d {
  font-family: 'Protest Riot', Georgia, serif;
  font-weight: 400;
}
@media (min-width: 880px) { .e { font-family: "JetBrains Mono"; font-weight: bold; } }
CSS
out=$("$PETALS" check "$PROBE/rules.css" --brand "$BRAND" --product petals 2>&1)
n "a comment's braces do not become a rule" 'line 1:.*has no' "$out"
t "a weight the face lacks is an error" 'ERROR \[typography\] line 2: "Hanken Grotesk" has no weight 800' "$out"
n "a weight the face has passes" 'line 3:.*has no' "$out"
t "italic on a face without italic is an error" 'ERROR \[typography\] line 4: "Protest Riot" has no italic' "$out"
t "a heading's default bold on a one-weight face is an error" 'ERROR \[typography\] line 5: "Protest Riot" has no weight 700' "$out"
n "a multi-line rule with a weight the face has passes" 'line 6:.*has no' "$out"
n "bold inside @media on a face with 700 passes" 'line 10:.*has no' "$out"

cp "$FX/reference-product-v1.7.0.html" "$PROBE/page.html"
"$PETALS" fix-typography "$PROBE/page.html" >/dev/null 2>&1
out=$("$PETALS" check "$PROBE/page.html" --brand "$BRAND" --product petals 2>&1)
n "after the fixer the faux findings are gone" 'has no (weight|italic)' "$out"
"$PETALS" fix-typography "$PROBE/page.html" >/dev/null 2>&1
t "the fixer is idempotent" '^1$' "$(grep -c 'font-synthesis:none' "$PROBE/page.html")"
finish

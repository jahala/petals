#!/usr/bin/env bash
# Spec: a report says which brand and product it judged by, and petals never
# guesses one (#46), and "no brand" or "no file" is exit 3, not a verdict (#84).
# Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
R="$P/repo"; mkdir -p "$R/.brand/products/nara" "$R/.brand/products/kori"
cp test/fixtures/brand-template/.brand/*.md "$R/.brand/"
echo '# nara' > "$R/.brand/products/nara/voice.md"; echo '# kori' > "$R/.brand/products/kori/voice.md"
echo '<p>Plans that hold.</p>' > "$R/page.html"
rc_file() { printf 'brand:\n  source: x\n  version: v1.0.0\n%s' "$1" > "$R/.petalsrc"; }
judged() { (cd "$R" && "$PETALS" check page.html "$@" 2>&1); }

rc_file ''
out=$(judged); is "several layers and none chosen: exit 2" "$?" 2
t "the refusal names the layers" 'kori, nara' "$out"
t "--product is named as the source" '^petals check: judged by larch v1\.0\.0 .*product nara \(--product\)' "$(judged --product nara)"
rc_file '  product: kori
'
t ".petalsrc is named as the source" 'product kori \(\.petalsrc\)' "$(judged)"
t "the SARIF run says the same" '"product":"kori"' "$(judged --format sarif | tr -d ' \n')"
rc_file '  product: -
'
out=$(judged); is "product: - judges by the umbrella alone" "$?" 0
absent "and names no layer" 'product (kori|nara)' "$out"
rc_file '  product: nora
'
out=$(judged); is "a product the brand does not have: exit 2" "$?" 2
t "the refusal lists the products there are" 'nora.*kori, nara' "$out"
out=$("$PETALS" check "$R/page.html" --brand test/fixtures/brand-template/.brand 2>&1)
is "another brand folder is not asked for this project's product" "$?" 0

judged_nothing=$("$PETALS" check "$P/none.html" --brand "$R/.brand" --product - 2>&1); is "no such file: exit 3" "$?" 3
t "and it says so" 'none\.html' "$judged_nothing"
judged_nothing=$("$PETALS" check "$R/page.html" --brand "$P/nowhere" 2>&1); is "no brand: exit 3" "$?" 3
t "and it says so" 'no brand' "$judged_nothing"

# the gate reads the base's .petalsrc, which no change can answer for, so it
# judges by the umbrella and says so
g() { git -C "$R" -c user.name=t -c user.email=t@t "$@"; }
rc_file ''
g init -q -b main; g add -A; g commit -qm base
echo '<p style="color:#123456">x</p>' > "$R/page.html"
log=$(cd "$R" && "$PETALS" gate --format sarif 2>"$P/err"); is "the gate judges by the umbrella when none is chosen" "$?" 1
t "it says that none was chosen" 'none is chosen' "$(cat "$P/err")"
t "the log says so too" '"productFrom":"none chosen"' "$(printf '%s' "$log" | tr -d '\n' | sed 's/": "/":"/g')"
finish

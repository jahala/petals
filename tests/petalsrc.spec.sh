#!/usr/bin/env bash
# Spec: this repository's .petalsrc pins the plotplot umbrella and names petals
# as its product, and the pinned version is a tag the source publishes.
# Reaches GitHub through git ls-remote; exits 3 (unevaluable) when it cannot.
# Prints TAP. Run from the repo root: bash tests/petalsrc.spec.sh
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
field() { sed -nE "s/^[[:space:]]*$1:[[:space:]]*\"?([^\"#]*[^\"#[:space:]])\"?.*/\\1/p" .petalsrc | head -1; }
[ "$(field source)" = "https://github.com/jahala/plotplot.git" ]; ok "source is jahala/plotplot" "(got $(field source))"
[ "$(field product)" = "petals" ]; ok "product is petals"
git ls-files --error-unmatch .brand/products/petals/colors.md >/dev/null 2>&1; ok "the petals product layer is committed"
git check-ignore -q .brand/colors.md; ok "the umbrella's files are ignored"
# the pin names a tag the source publishes; being behind a newer tag is drift,
# reported by petals drift, never a failure of this repository's change
tags=$(git ls-remote --tags "$(field source)" 2>/dev/null) || { echo "unevaluable: the brand source is unreachable from here"; exit 3; }
[ -n "$tags" ] || { echo "unevaluable: the brand source answered with no tags"; exit 3; }
if printf '%s\n' "$tags" | grep -q "refs/tags/$(field version)\$"; then pass "the pinned version $(field version) is a tag the source publishes"
else fail "the pinned version $(field version) is a tag the source publishes"; fi
drift=$("$PETALS" drift 2>/dev/null) && true
case "$drift" in *'"status":"drift"'*) echo "# drift: $drift" ;; esac
finish

#!/usr/bin/env bash
# Spec: petals check reads hex colours only in colour positions.
# Anchors, ids, sources and text content are not colours. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
BRAND=test/fixtures/brand-plotplot-v1.9.0/.brand
PROBE=$(mktemp -d); trap 'rm -rf "$PROBE"' EXIT
cat > "$PROBE/page.html" <<'HTML'
<a href="#beds">the beds</a>
<div id="fed" class="#cab"><img src="#add"></div>
<p>Ticket #bad and #deed stay words.</p>
#bee in a paragraph that wraps onto its own line
<p style="color:#123456">styled</p>
<svg><rect fill="#abcdef"/></svg>
<style>
.y { background: url("data:image/svg+xml,%3Csvg fill='#badbad'/%3E"); mask: url(a.svg#fed); }
.x { color: #fedcba; }
</style>
HTML
out=$("$PETALS" check "$PROBE/page.html" --brand "$BRAND" --product petals 2>&1)
n "an href anchor is not a colour" 'line 1: #bed' "$out"
n "id, class and src values are not colours" 'line 2: #' "$out"
n "text content is not a colour" 'line 3: #' "$out"
n "wrapped text content is not a colour" 'line 4: #' "$out"
t "a style attribute colour is still judged" 'ERROR \[color\] line 5: #123456' "$out"
t "a fill attribute colour is still judged" 'ERROR \[color\] line 6: #abcdef' "$out"
t "a colour in a style block is still judged" 'ERROR \[color\] line 9: #fedcba' "$out"
n "a colour inside a data URI or a link is not judged" 'line 8: #' "$out"
finish

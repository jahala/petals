#!/usr/bin/env bash
# Spec: petals directions shows the owner three directions for one project,
# each as a page in its own tokens behind one plain index, and refuses three
# that are too alike or too close to a recent project. Writing the chosen one
# with petals system --write is what the history remembers (#5). Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
FX="$PWD/test/fixtures/directions"
P=$(mktemp -d); R="$P/proj"; mkdir -p "$R" "$P/fakebin" "$P/req"
printf '#!/bin/sh\nfor a in "$@"; do mv "$a" "%s/.t-$(basename "$a")"; done\n' "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
export PATH="$P/fakebin:$PATH" XDG_STATE_HOME="$P/state"
cleanup() { (cd "$R" && "$PETALS" review --stop >/dev/null 2>&1); rm -rf "$P"; }
trap cleanup EXIT
git -C "$R" init -q -b main
cp "$FX"/set/*.json "$P/req/"
go() { (cd "$R" && "$PETALS" directions "$@" --no-open 2>&1); }
# a copy of one request with a field changed: vary <from> <to> <python expression on r>
vary() { python3 -I -c 'import json,sys; r=json.load(open(sys.argv[1])); exec(sys.argv[3]); json.dump(r, open(sys.argv[2],"w"))' "$P/req/$1.json" "$P/req/$2.json" "$3"; }

out=$(go "$P/req/lantern.json" "$P/req/contour.json" "$P/req/dusk.json" --brief "$FX/fernway.brief.json"); is "three directions that differ are shown" "$?" 0
url=$(printf '%s' "$out" | grep -oE 'http://127\.0\.0\.1:[0-9]+/[^ ]*' | head -1)
t "it prints where to look" '^http://127' "$url"
t "and how to write the one the owner picks" 'petals system .*lantern\.json .*--write .*\.brand' "$out"
index=$(curl -fsS "$url")
for d in lantern contour dusk; do
  t "the index offers $d" "href=\"$d\\.html\"" "$index"
  page=$(curl -fsS "${url%/*}/$d.html"); printf '%s' "$page" > "$P/$d.html"
  t "$d says what the product does, in the owner's words" 'Plan a long walk so that' "$page"
  t "$d shows its own day and night" 'data-theme="dark"' "$page"
  "$PETALS" system "$P/req/$d.json" --write "$P/$d.brand" >/dev/null 2>&1
  out=$("$PETALS" check "$P/$d.html" --brand "$P/$d.brand" 2>&1); is "$d passes the check of the brand it shows" "$?" 0
  t "$d gives the check nothing to warn about" '^Result: PASS \(0 warning' "$out"
done
absent "the index takes no side: it wears none of the three" 'fernway-|fonts\.googleapis' "$index"
is "the project gets no brand before the owner picks" "$([ -e "$R/.brand" ] && echo yes || echo no)" no
is "nothing shows up for a commit" "$(git -C "$R" status --porcelain)" ""
(cd "$R" && "$PETALS" review --stop >/dev/null 2>&1)
if curl -fsS "$url" >/dev/null 2>&1; then fail "petals review --stop ends it, with no brand in the project"; else pass "petals review --stop ends it, with no brand in the project"; fi
[ ! -e "$R/.petals-review" ]; ok "and leaves nothing behind"

# ---- too alike ----
three() { go "$P/req/lantern.json" "$P/req/contour.json" "$P/req/$1.json"; }
vary dusk face 'r["faces"]["heading"]="Young Serif"'
out=$(three face); is "two directions with one heading face are refused" "$?" 1
t "with the reason" 'lantern and face .*Young Serif' "$out"
vary dusk hue 'r["key"]={"hue": 48}; r["loudness"]="loud"'
out=$(three hue); is "two with key colours a person may take for one are refused" "$?" 1
t "with the measure" 'lantern and hue .*key colour.*[0-9]' "$out"
vary contour recoloured 'r["key"]={"hue": 330}; r["faces"]["heading"]="Literata"'
out=$(three recoloured); is "one design in another colour is refused" "$?" 1
t "naming what has to differ" 'contour and recoloured .*(loudness|shape)' "$out"
[ ! -e "$R/.petals-review" ]; ok "a refusal shows nothing"
for d in lantern contour dusk; do vary "$d" "own-$d" 'r["key"]={"hex": "#2B59C3", "hold": "exact"}'; done
out=$(go "$P/req/own-lantern.json" "$P/req/own-contour.json" "$P/req/own-dusk.json"); is "the owner's own colour may be in all three" "$?" 0
for d in lantern contour dusk; do vary "$d" "set-$d" 'r["faces"]["heading"]="Inter"'; done
printf '{"fixed_face": "Inter"}' > "$P/fixed.json"
out=$(go "$P/req/set-lantern.json" "$P/req/set-contour.json" "$P/req/set-dusk.json" --brief "$P/fixed.json"); is "and so may the face the owner has settled on" "$?" 0
vary dusk other 'r["name"]="tarn"'
out=$(three other); is "directions for two projects exit 2" "$?" 2
t "and it says so" 'one project' "$out"

# ---- the history ----
H="$P/state/petals/directions.json"
"$PETALS" system "$P/req/lantern.json" --write "$P/again.brand" >/dev/null 2>&1
is "a project is remembered once" "$(python3 -I -c 'import json,sys; print(sum(x["name"]=="fernway" for x in json.load(open(sys.argv[1]))))' "$H")" 1
out=$(go "$P/req/lantern.json" "$P/req/contour.json" "$P/req/dusk.json"); is "a project is not held against itself" "$?" 0
for d in lantern contour dusk; do vary "$d" "new-$d" 'r["name"]="tarn"'; done
out=$(go "$P/req/new-lantern.json" "$P/req/new-contour.json" "$P/req/new-dusk.json"); is "a new project too close to a recent one is refused" "$?" 1
t "naming the project" 'new-lantern .*fernway' "$out"
for n in $(seq 1 25); do vary contour "p$n" "r['name']='p$n'"; "$PETALS" system "$P/req/p$n.json" --write "$P/p$n.brand" >/dev/null 2>&1; done
is "the history keeps the last twenty and drops the rest" "$(python3 -I -c 'import json,sys; h=json.load(open(sys.argv[1])); print(len(h), h[0]["name"], h[-1]["name"])' "$H")" "20 p6 p25"
printf 'not json' > "$H"
out=$(go "$P/req/lantern.json" "$P/req/contour.json" "$P/req/dusk.json"); is "a broken history is said, never read as empty" "$?" 3
t "with its path" 'directions\.json' "$out"
finish

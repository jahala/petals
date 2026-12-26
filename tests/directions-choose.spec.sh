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
# every variant of the three requests this spec needs, made in one go
python3 -I - "$P/req" <<'PY'
import copy, json, sys
at = sys.argv[1]
base = {n: json.load(open("%s/%s.json" % (at, n))) for n in ("lantern", "contour", "dusk")}
def vary(source, to, **changes):
    r = copy.deepcopy(base[source])
    r["faces"]["heading"] = changes.pop("face", r["faces"]["heading"])
    json.dump(dict(r, **changes), open("%s/%s.json" % (at, to), "w"))
vary("dusk", "face", face="Young Serif")
vary("dusk", "hue", key={"hue": 48}, loudness="loud")
vary("contour", "recoloured", key={"hue": 330}, face="Literata")
vary("dusk", "other", name="tarn")
vary("lantern", "white", key={"hue": 265}, face="Literata", density="compact", page={"day": "#F4F8FF"})
vary("lantern", "rose", key={"hue": 265}, face="Literata", density="compact", page={"day": "#F29CB0"})
vary("dusk", "melts", key={"hex": "#222A52"})
for n in base:
    vary(n, "own-" + n, key={"hex": "#2B59C3", "hold": "exact"})
    vary(n, "set-" + n, face="Inter")
    vary(n, "new-" + n, name="tarn")
PY

out=$(go "$P/req/lantern.json" "$P/req/contour.json" "$P/req/dusk.json" --brief "$FX/fernway.brief.json"); is "three directions that differ are shown" "$?" 0
url=$(printf '%s' "$out" | grep -oE 'http://127\.0\.0\.1:[0-9]+/[^ ]*' | head -1)
t "it prints where to look" '^http://127' "$url"
pick=$(printf '%s\n' "$out" | grep 'petals system .*lantern' | sed 's/^ *petals //')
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
out=$(three face); is "two directions with one heading face are refused" "$?" 1
t "with the reason" 'lantern and face .*Young Serif' "$out"
out=$(three hue); is "two with key colours a person may take for one are refused" "$?" 1
t "with the measure" 'lantern and hue .*key colour.*[0-9]' "$out"
out=$(three recoloured); is "one design in another colour is refused" "$?" 1
t "naming what has to differ" 'contour and recoloured .*(loudness|shape)' "$out"
out=$(three white); is "two pages near white are one page" "$?" 1
t "and it is named" 'lantern and white share page' "$out"
[ ! -e "$R/.petals-review" ]; ok "a refusal shows nothing"
out=$(three rose); is "a page of another colour makes another direction" "$?" 0
out=$(three melts); t "a main colour that melts into the page is named" '^LOOK melts: primary hardly shows on bg \(light\)' "$out"
out=$(go "$P/req/own-lantern.json" "$P/req/own-contour.json" "$P/req/own-dusk.json"); is "the owner's own colour may be in all three" "$?" 0
printf '{"fixed_face": "Inter"}' > "$P/fixed.json"
out=$(go "$P/req/set-lantern.json" "$P/req/set-contour.json" "$P/req/set-dusk.json" --brief "$P/fixed.json"); is "and so may the face the owner has settled on" "$?" 0
out=$(three other); is "directions for two projects exit 2" "$?" 2
t "and it says so" 'one project' "$out"

# ---- the history ----
H="$P/state/petals/directions.json"
"$PETALS" system "$P/req/lantern.json" --write "$P/again.brand" >/dev/null 2>&1
is "a project is remembered once" "$(python3 -I -c 'import json,sys; print(sum(x["name"]=="fernway" for x in json.load(open(sys.argv[1]))))' "$H")" 1
out=$(go "$P/req/lantern.json" "$P/req/contour.json" "$P/req/dusk.json"); is "a project is not held against itself" "$?" 0
out=$(go "$P/req/new-lantern.json" "$P/req/new-contour.json" "$P/req/new-dusk.json"); is "a new project too close to a recent one is refused" "$?" 1
t "naming the project" 'new-lantern .*fernway' "$out"
python3 -I -c 'import json,sys; h=json.load(open(sys.argv[1])); json.dump([dict(h[0], name="p%d" % i) for i in range(20)], open(sys.argv[1], "w"))' "$H"
"$PETALS" system "$P/req/new-dusk.json" --write "$P/tarn.brand" >/dev/null 2>&1
is "the history keeps the last twenty and drops the oldest" "$(python3 -I -c 'import json,sys; h=json.load(open(sys.argv[1])); print(len(h), h[0]["name"], h[-1]["name"])' "$H")" "20 p1 tarn"
printf '{"name": 3}' > "$P/req/broken.json"
t "a direction petals cannot read is named" 'petals directions: broken: ' "$(three broken)"
cp "$P/req/dusk.json" "$P/req/a dusk.json"
out=$(three "a dusk"); is "a file name that cannot be a page's name exits 2" "$?" 2
mkdir "$R/.brand"; out=$(three dusk); is "a project that has a brand gets no directions" "$?" 2; rmdir "$R/.brand"
t "because a brand that exists is only read" 'has a brand' "$out"
printf x > "$P/file"; out=$(XDG_STATE_HOME="$P/file" "$PETALS" system "$P/req/dusk.json" --write "$P/nostate.brand" 2>&1); is "a brand is written where no history can be kept" "$?" 0
t "and that is said" 'history' "$out"
(cd "$R" && eval "\"$PETALS\" $pick" >/dev/null 2>&1); is "the command petals printed for the owner's pick runs" "$?" 0
t "and makes it the project's brand" 'Young Serif' "$(cat "$R/.brand/typography.md" 2>/dev/null)"
trash "$R/.brand"
printf 'not json' > "$H"
out=$(go "$P/req/lantern.json" "$P/req/contour.json" "$P/req/dusk.json"); is "a broken history is said, never read as empty" "$?" 3
t "with its path" 'directions\.json' "$out"
# ---- what the owner needs to know to choose ----
python3 -I - "$P/req" "$FX/fernway.brief.json" <<'PY'
import json, sys
at = sys.argv[1]
for n, idea in (("lantern", "A light carried along the path"), ("contour", "The map itself"), ("dusk", "The hour to turn back")):
    r = json.load(open("%s/%s.json" % (at, n))); r["idea"] = idea; json.dump(r, open("%s/idea-%s.json" % (at, n), "w"))
b = json.load(open(sys.argv[2])); b["sample"]["headline"] = "Walk far, and be home by dark"
json.dump(b, open(at + "/words.json", "w"))
PY
XDG_STATE_HOME="$P/fresh"; export XDG_STATE_HOME
out=$(go "$P/req/idea-lantern.json" "$P/req/idea-contour.json" "$P/req/idea-dusk.json" --brief "$P/req/words.json"); is "directions with an idea and a headline are shown" "$?" 0
board=$(cat "$R/.petals-review/directions/index.html" 2>/dev/null)
t "the board says the idea behind each one" 'A light carried along the path' "$board"
t "the page opens with the headline, not the job" '<h1>Walk far, and be home by dark</h1>' "$(cat "$R/.petals-review/directions/idea-dusk.html" 2>/dev/null)"
t "colours a person may mix up are named before the choice" '^LOOK idea-[a-z]+: [a-z-]+ and [a-z-]+ \((light|dark)\) may be taken' "$out"
# two projects made at the same time never see each other's directions
"$PETALS" system "$P/req/face.json" --write "$P/first.brand" >/dev/null 2>&1
python3 -I -c 'import json,sys; r=json.load(open(sys.argv[1])); r["name"]="tarn"; json.dump(r,open(sys.argv[2],"w"))' "$P/req/face.json" "$P/req/twin.json"
out=$("$PETALS" system "$P/req/twin.json" --write "$P/second.brand" 2>&1); is "the owner's choice is still written" "$?" 0
t "with a word about the project it resembles" '^LOOK tarn sets headings in Young Serif, as the recent project fernway does' "$out"
finish

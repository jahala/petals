#!/usr/bin/env bash
# Spec: petals controls writes a brand's first controls as real code, with a
# contract for each that names its home, states and tokens, and shows every
# state a contract names on one page (#6). Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
FX="$PWD/test/fixtures/directions"
P=$(mktemp -d); R="$P/fernway"; mkdir -p "$P/fakebin"
printf '#!/bin/sh\nfor a in "$@"; do mv "$a" "%s/.t-$(basename "$a")"; done\n' "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
export PATH="$P/fakebin:$PATH" XDG_STATE_HOME="$P/state"
cleanup() { for d in "$P"/*/.petals-review; do [ -d "$d" ] && (cd "$d/.." && "$PETALS" review --stop >/dev/null 2>&1); done; rm -rf "$P"; }
trap cleanup EXIT
in_() { (cd "$P/$1" && shift && "$PETALS" "$@" 2>&1); }

# ---- brands that differ: colours that carry words and colours that cannot, every shape and density ----
for req in "$FX/set/lantern.json" "$FX/set/contour.json" "$FX/seeded-exact.request.json" "$FX/high-contrast.request.json" "$FX/bounded.request.json"; do
  b=$(basename "$req" .json); b=${b%.request}; [ "$b" = lantern ] && b=fernway
  mkdir "$P/$b"; git -C "$P/$b" init -q -b main
  "$PETALS" system "$req" --write "$P/$b/.brand" >/dev/null 2>&1
  out=$(in_ "$b" controls --write src/controls.css); is "$b: the controls are written" "$?" 0
  [ "$b" = fernway ] && wrote=$out
  out=$(in_ "$b" tokens --check); is "$b: its contracts cite only tokens the brand has" "$?" 0
  out=$(in_ "$b" check src/controls.css); t "$b: the stylesheet passes the brand's check with nothing to look at" '^Result: PASS \(0 warning' "$out"
  out=$(in_ "$b" controls --no-open); is "$b: no contract promises a state nobody draws" "$?" 0
  out=$(in_ "$b" check .petals-review/controls/index.html); t "$b: so does the page of every state" '^Result: PASS \(0 warning' "$out"
done
is "eleven contracts" "$(LC_ALL=C ls "$R/.brand/components" | tr '\n' ' ')" "button.md checkbox.md field.md input.md link.md list.md radio.md select.md status.md textarea.md toggle.md "

# ---- a contract, its stylesheet and its page say the same ----
sized=$(awk '/^\.check, \.radio, \.toggle [{]/ { on = 1 } on && /(width|height): 1\.5em/ { n++ } /^[}]/ { on = 0 } END { print n + 0 }' "$R/src/controls.css")
is "a tick box is a target of 24 pixels" "$sized" 2
last=$(grep -nE '^\.input(\[aria-invalid="true"\])?(:focus-visible)? \{.*border-color' "$R/src/controls.css" | tail -1)
t "a wrong field stays marked while it has the focus" 'aria-invalid="true"\]:focus-visible \{.*--fernway-error' "$last"
t "a contract names the home it was given" '\| src/controls\.css \| \.check \| input\[type=checkbox\]' "$(cat "$R/.brand/components/checkbox.md")"
said=$(python3 -B - "$R" petals/lib <<'PY'
import re, sys
sys.path.insert(0, sys.argv[2])
from petals import markdown
root = sys.argv[1]
sheet, page = (open(root + p, encoding="utf-8").read() for p in ("/src/controls.css", "/.petals-review/controls/index.html"))
for name in ("button", "input", "textarea", "select", "checkbox", "radio", "toggle", "link", "field", "list", "status"):
    text = open("%s/.brand/components/%s.md" % (root, name), encoding="utf-8").read()
    (table,) = markdown.tables_under(text, "States")
    shown = [re.findall(r"<p(?: id=\"[^\"]+\")?>([^<]+)</p></div>", s) for s in re.findall(r"<section><h2>%s</h2>(.*?)</section>" % name.capitalize(), page, re.S)]
    promised = [row[0].capitalize() for row in table.rows]
    if shown != [promised, promised]:
        print("%s promises %s, the page shows %s" % (name, promised, shown))
    for token in re.findall(r"--[\w-]+", " ".join(row[2] for row in table.rows)):
        if "var(%s)" % token not in sheet:
            print("%s cites %s, which the stylesheet never uses" % (name, token))
PY
)
is "the page shows every state each contract names, by day and by night" "$said" ""
page=$(cat "$R/.petals-review/controls/index.html")
t "a state the reader causes is held still by a class" 'class="btn is-focus-visible"' "$page"
t "and drawn by the rule for the real one" '\.btn:focus-visible,[[:space:]]*\.btn\.is-focus-visible' "$page"
absent "the stylesheet itself carries no such class" '\.is-' "$(cat "$R/src/controls.css")"

# ---- a missing state is visible ----
cp "$R/src/controls.css" "$P/whole.css"
python3 -I - "$R/src/controls.css" <<'PY'
import re, sys
s = open(sys.argv[1]).read()
s, n = re.subn(r"\.check:focus-visible, ", "", s)
assert n == 1
open(sys.argv[1], "w").write(s)
PY
out=$(in_ fernway controls --no-open); is "a state nobody draws fails" "$?" 1
t "and is named" '^MISSING checkbox: its contract names focus visible' "$out"
t "and the page says so in its place" 'class="lost">Focus visible: the stylesheet has no rule' "$(cat "$R/.petals-review/controls/index.html")"
cp "$P/whole.css" "$R/src/controls.css"

# ---- the contracts hold the pages built next ----
printf '<!doctype html><html lang="en"><title>x</title><button>Save</button></html>\n' > "$R/raw.html"
printf '<!doctype html><html lang="en"><title>x</title><button class="btn">Save</button><label class="choice"><input type="checkbox" role="switch" class="toggle"> Rain</label><label class="choice"><input type="checkbox" class="check"> Wind</label></html>\n' > "$R/uses.html"
out=$(in_ fernway check raw.html); t "a raw button is sent to the control's home" 'raw <button> rebuilds a component\. Use \.btn, \.btn-second, \.btn-small from src/controls\.css' "$out"
out=$(in_ fernway check uses.html); n "the classes pass, a toggle and a checkbox alike" 'rebuilds a component' "$out"
printf '<!doctype html><html lang="en"><title>x</title><label for="a">Name</label><input class="input" id="a"><table><tr><td>1</td></tr></table><input type="checkbox" class="toggle" aria-label="Rain"></html>\n' > "$R/bare.html"
out=$(in_ fernway check bare.html); t "a bare label is sent to the form parts" 'raw <label> rebuilds a component\. Use \.field, \.label' "$out"
t "a bare table to the list" 'raw <table> rebuilds a component\. Use \.list' "$out"
t "and a toggle that is not read out as a switch is an error" 'ERROR \[reuse\] .*\.toggle without role=switch' "$out"

# ---- a part whose rule is gone is visible too ----
python3 -I - "$R/src/controls.css" <<'PY'
import re, sys
s = open(sys.argv[1]).read()
s, n = re.subn(r"(?m)^\.problem \{.*\n|, \.problem(?= \{)", "", s)
assert n == 2
open(sys.argv[1], "w").write(s)
PY
out=$(in_ fernway controls --no-open); is "a part nobody draws fails" "$?" 1
t "and is named with its state" '^MISSING field: its contract names problem' "$out"
cp "$P/whole.css" "$R/src/controls.css"

# ---- a brand with button rules of its own is told so ----
absent "a generated brand has none beside the controls" '^LOOK' "$wrote"
mkdir "$P/own"; cp -R "$P/fernway/.brand" "$P/own/.brand"; trash "$P/own/.brand/components"
subst "$P/own/.brand/components.md" '| Button (primary) | Primary fill, On primary text, radius-sm, weight 600 | <!-- generated -->' '| Button (primary) | Primary fill, weight 700; hover deepens the fill |'
out=$(in_ own controls --write src/controls.css); is "the controls are still written" "$?" 0
t "with the rule to compare them with" '^LOOK Button \(primary\): Primary fill, weight 700; hover deepens the fill' "$out"
absent "and no rule petals made itself" '^LOOK (Card|Focus)' "$out"

# ---- they are the project's from then on ----
echo '/* ours */' >> "$R/src/controls.css"
in_ fernway controls --write src/controls.css >/dev/null; is "a stylesheet that exists is never written over" "$?" 2
in_ fernway controls --write src/other.css >/dev/null; is "nor is a contract" "$?" 2
t "the project's own change stays" 'ours' "$(cat "$R/src/controls.css")"
[ ! -e "$R/src/other.css" ]; ok "and a refusal writes nothing"
# a real brand, extracted: it calls one role by another name, and lacks some of what the controls need
mkdir "$P/real"; cp -R test/fixtures/brand-plotplot-v1.11.0/.brand "$P/real/.brand"
before=$(cd "$P/real" && find . | LC_ALL=C sort)
out=$(in_ real controls --write src/controls.css); is "a brand without the tokens the controls need gets none" "$?" 1
t "each missing token is named" '^MISSING --pp-on-primary' "$out"; t "all at once" '^MISSING --pp-ease' "$out"
is "and nothing is written" "$(cd "$P/real" && find . | LC_ALL=C sort)" "$before"
cp -R "$P/fernway/.brand" "$P/role.brand"; mkdir "$P/role"; mv "$P/role.brand" "$P/role/.brand"; trash "$P/role/.brand/components"
subst "$P/role/.brand/colors.md" 'fernway-text-soft' 'fernway-quiet'; printf '\n## Token Roles\n\n| Role | Token |\n|---|---|\n| text-soft | --fernway-quiet |\n' >> "$P/role/.brand/colors.md"
"$PETALS" tokens "$P/role/.brand" >/dev/null 2>&1
out=$(in_ role controls --write src/controls.css); is "a role under the brand's own name is used by that name" "$?" 0
t "in the stylesheet" 'solid var\(--fernway-quiet\)' "$(cat "$P/role/src/controls.css" 2>/dev/null)"
t "and in the contracts" '--fernway-quiet' "$(cat "$P/role/.brand/components/input.md" 2>/dev/null)"
mkdir "$P/none"; git -C "$P/none" init -q -b main
in_ none controls --write a.css >/dev/null; is "without a brand there is nothing to build from" "$?" 3
finish

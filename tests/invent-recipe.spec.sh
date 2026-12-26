#!/usr/bin/env bash
# Spec: a project with no brand gets one from written instructions that agents
# without the lead's knowledge follow (/petals init --new, D-19). The recipe
# asks few questions, its commands run in the order they stand, the draw is
# chance and says so, and the design guide names no colour, so that nothing in
# it can become a house style. Prints TAP. Run from the repo root.
# shellcheck disable=SC2016  # the backticks are literal markdown
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
DOC="$PWD/petals/references/invent.md"; GUIDE="$PWD/petals/references/design.md"; FX="$PWD/test/fixtures"
P=$(mktemp -d); R="$P/proj"; mkdir -p "$R" "$P/fakebin"
printf '#!/bin/sh\nfor a in "$@"; do mv "$a" "%s/.t-$(basename "$a")"; done\n' "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
ln -s "$PETALS" "$P/fakebin/petals"
export PATH="$P/fakebin:$PATH"
cleanup() { (cd "$R" && petals review --stop >/dev/null 2>&1); rm -rf "$P"; }
trap cleanup EXIT
git -C "$R" init -q -b main; mkdir "$R/designs"; echo "Who comes: walkers." > "$R/designs/brief.md"
mkdir "$R/designs/material"; echo "| view.jpg | The path |" > "$R/designs/material/README.md"; echo x > "$R/designs/material/view.jpg"

# ---- the questions ----
asked() { awk -v from="$1" 'index($0, from)==1{on=1; next} on && /^[0-9]+\. /{n++; next} on && n && /^[^ ]/{exit} END{print n+0}' "$DOC"; }
one=$(asked "Round one"); two=$(asked "Round two")
holds "round one asks one to three questions ($one)" [ "$one" -ge 1 ] && holds "it asks no more" [ "$one" -le 3 ]
holds "round two asks one to three questions ($two)" [ "$two" -ge 1 ] && holds "it asks no more" [ "$two" -le 3 ]
is "there are two rounds at most" "$(grep -c '^Round ' "$DOC")" 2

# ---- the design guide ----
guide=$(cat "$GUIDE")
absent "the guide holds no colour value" '#[0-9A-Fa-f]{3,8}\b|(rgba?|hsla?|oklch|oklab)\(' "$guide"
is "and names no colour" "$(python3 -B - "$GUIDE" petals/lib <<'PY'
import re, sys
sys.path.insert(0, sys.argv[2])
from petals import colour
words = set(re.findall(r"[a-z]+", open(sys.argv[1], encoding="utf-8").read().lower()))
print(" ".join(sorted(words & set(colour.NAMED))))
PY
)" ""
t "it starts from the draw" '`draw\.txt`' "$guide"
t "and leaves a DESIGN.md behind" '`DESIGN\.md`' "$guide"

# ---- the commands, in order ----
design() { # what an agent leaves in its folder
  printf '<!doctype html><html lang="en"><title>%s</title><h1>%s</h1><img src="../material/view.jpg" alt="The path"></html>\n' "$1" "$1" | tee "$R/designs/$1/index.html" > "$R/designs/$1/second.html"
  echo 'body { margin: 0; }' > "$R/designs/$1/brand.css"
  echo "# $1" > "$R/designs/$1/DESIGN.md"; cp "$FX/logo/fern.svg" "$R/designs/$1/mark.svg"; }
ran=0
while IFS= read -r line; do
  line=${line//<picked>/two}
  case "$line" in
    "petals review --stop") ;;
    "petals review "*) for w in one two three; do design "$w"; done; line="$line --no-open" ;;
    "petals tokens"*) [ -f "$R/.brand/colors.md" ] || cp -R "$FX/brands/fernway/." "$R/.brand/" ;;
    "petals marks --use "*) line="$line --font $FX/logo/heading.ttf" ;;
  esac
  out=$(cd "$R" && bash -c "$line" 2>&1); ok "runs as written: ${line%% --no-open*}" "$out"
  case "$line" in "petals review designs"*) shown=$out ;; esac
  ran=$((ran+1))
done < <(python3 -I -c 'import re, sys; print("".join(re.findall(r"```bash\n(.*?)```", open(sys.argv[1], encoding="utf-8").read(), re.S)), end="")' "$DOC")
holds "the recipe has commands to run ($ran)" [ "$ran" -ge 6 ]
t "the owner is shown the designs before there is a brand" 'http://127\.0\.0\.1:' "$shown"
for w in one three; do holds "$w is put away" [ ! -e "$R/designs/$w" ]; done
holds "the picked design stays beside the brand" [ -f "$R/.brand/reference/index.html" ]
holds "with the draw it started from" [ -s "$R/.brand/reference/draw.txt" ]
holds "and the owner's own words" [ -s "$R/.brand/reference/brief.md" ]
holds "its pages still find the project's own pictures" [ -s "$R/.brand/reference/$(grep -o '\.\./[^"]*' "$R/.brand/reference/index.html")" ]
t "the designers are told of those pictures" 'designs/material' "$(awk '/^## 3/{on=1} /^## 4/{on=0} on && /^>/' "$DOC")"
holds "and gives the brand its mark" [ -f "$R/.brand/assets/fernway-mark.svg" ]
[ ! -e "$R/.petals-review" ]; ok "no review is left behind"

# ---- the draw ----
a=$(petals draw); b=$(petals draw)
t "a draw says it is chance" '[Bb]y chance' "$a"
holds "two draws differ" [ "$a" != "$b" ]

# ---- the way in ----
skill=$(cat petals/SKILL.md)
t "SKILL.md offers it when there is no brand" '/petals init --new' "$skill"
t "and says where it is written" 'references/invent\.md' "$skill"
finish

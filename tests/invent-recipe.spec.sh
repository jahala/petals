#!/usr/bin/env bash
# Spec: the recipe an agent follows to invent a brand (/petals init --new) can
# be followed as written. Its questions stay few, its examples build, its
# choices are the ones petals takes, and its commands, run in the order they
# stand, end in a whole brand with a logo (#5). Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
DOC="$PWD/petals/references/invent.md"; FX="$PWD/test/fixtures"
P=$(mktemp -d); R="$P/proj"; mkdir -p "$R" "$P/fakebin" "$P/drafts"
printf '#!/bin/sh\nfor a in "$@"; do mv "$a" "%s/.t-$(basename "$a")"; done\n' "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
ln -s "$PETALS" "$P/fakebin/petals"
export PATH="$P/fakebin:$PATH" XDG_STATE_HOME="$P/state"
cleanup() { (cd "$R" && petals review --stop >/dev/null 2>&1); rm -rf "$P"; }
trap cleanup EXIT
git -C "$R" init -q -b main

# ---- the questions ----
asked() { awk -v from="$1" 'index($0, from)==1{on=1; next} on && /^[0-9]+\. /{n++; next} on && n && /^[^ ]/{exit} END{print n+0}' "$DOC"; }
one=$(asked "Round one"); two=$(asked "Round two")
holds "round one asks one to three questions ($one)" [ "$one" -ge 1 ] && holds "it asks no more" [ "$one" -le 3 ]
holds "round two asks one to three questions ($two)" [ "$two" -ge 1 ] && holds "it asks no more" [ "$two" -le 3 ]
is "there are two rounds at most" "$(grep -c '^Round ' "$DOC")" 2

# ---- the examples ----
python3 -I - "$DOC" "$P/drafts" <<'PY'
import re, sys
doc = open(sys.argv[1], encoding="utf-8").read()
for name, body in zip(("brief", "request"), re.findall(r"```json\n(.*?)```", doc, re.S)):
    open("%s/%s.json" % (sys.argv[2], name), "w", encoding="utf-8").write(body)
open(sys.argv[2] + "/commands", "w").write("".join(re.findall(r"```bash\n(.*?)```", doc, re.S)))
PY
out=$(petals system "$P/drafts/request.json" --brief "$P/drafts/brief.json" --write "$P/example" 2>&1); is "its example brief and direction build a brand" "$?" 0
id=$(cat "$P/example/identity.md")
t "an answer is kept in the owner's words" 'Mission \| Tell a beekeeper which hive to open today' "$id"
t "a question nobody answered is undecided" 'Tagline \| undecided \|$' "$id"
absent "and nothing generated stands in for it" 'undecided.*<!-- generated -->' "$id"
said=$(python3 -B - "$DOC" petals/lib <<'PY'
import re, sys
sys.path.insert(0, sys.argv[2])
from petals import brand_writer, new_brand
doc = open(sys.argv[1], encoding="utf-8").read()
for field, choices in new_brand.CHOICES.items():
    row = re.search(r"^\| `%s` \| (.*) \|$" % field, doc, re.M)
    told = [w for w in re.findall(r"`([a-z]+)`", row.group(1))] if row else []
    if told != choices:
        print("%s: told %s, petals takes %s" % (field, told, choices))
for field in list(new_brand.FIELDS) + list(new_brand.OPTIONAL) + list(brand_writer.BRIEF) + list(brand_writer.FOR_THE_CHOICE) + list(brand_writer.SAMPLE):
    if '"%s"' % field not in doc and "`%s`" % field not in doc:
        print("%s is never mentioned" % field)
PY
)
is "it tells every choice petals takes, and no other" "$said" ""

# ---- the commands, in order ----
set_="$FX/directions/set"; logos="$FX/logo"; ran=0
while IFS= read -r line; do
  line=${line//brief.json/$FX/directions/fernway.brief.json}
  case "$line" in
    "petals directions "*) line="$line --no-open"; line=${line/<one>/$set_/lantern}; line=${line/<two>/$set_/contour}; line=${line/<three>/$set_/dusk} ;;
    "petals controls") line="$line --no-open" ;;
    "petals system "*) line=${line/<picked>/$set_/lantern} ;;
    "petals marks --use "*) line="${line/<picked>/$logos/fern} --font $logos/heading.ttf" ;;
    "petals marks "*) line="$line --font $logos/heading.ttf --no-open"; line=${line/<one>/$logos/waymark}; line=${line/<two>/$logos/fern}; line=${line/<three>/$logos/stamp} ;;
  esac
  out=$(cd "$R" && bash -c "$line" 2>&1); ok "runs as written: ${line%% /*}" "$out"
  ran=$((ran+1))
done < "$P/drafts/commands"
holds "the recipe has its eight commands ($ran)" [ "$ran" -eq 8 ]
holds "they end in a brand" [ -f "$R/.brand/tokens.css" ]
holds "with controls" [ -f "$R/src/controls.css" ]
holds "with a logo" [ -f "$R/.brand/assets/fernway-mark.svg" ]
[ ! -e "$R/.petals-review" ]; ok "and leave no review behind"

# ---- the way in ----
skill=$(cat petals/SKILL.md)
t "SKILL.md offers it when there is no brand" '/petals init --new' "$skill"
t "and says where it is written" 'references/invent\.md' "$skill"
finish

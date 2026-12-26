#!/usr/bin/env bash
# Spec: petals marks measures the logos an agent draws for a brand that has
# none, shows the owner three, and makes the chosen one the brand's: the mark,
# its night version, its browser-tab tile, the name as outlines, and the rules
# in identity.md (#5). It refuses only what lets readers down. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
FX="$PWD/test/fixtures/logo"
P=$(mktemp -d); R="$P/proj"; B="$R/.brand"; mkdir -p "$R" "$P/fakebin" "$P/d"
printf '#!/bin/sh\nfor a in "$@"; do mv "$a" "%s/.t-$(basename "$a")"; done\n' "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
export PATH="$P/fakebin:$PATH"
cleanup() { (cd "$R" && "$PETALS" review --stop >/dev/null 2>&1); rm -rf "$P"; }
trap cleanup EXIT
git -C "$R" init -q -b main
cp -R test/fixtures/brands/fernway "$B"
before=$(LC_ALL=C ls -R "$B")
marks() { (cd "$R" && "$PETALS" marks "$@" 2>&1); }
# one drawing on a 24-unit square, beside two that pass
one() { printf '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">%s</svg>\n' "$1" > "$P/d/bad.svg"; marks --use "$P/d/bad.svg" --font "$FX/heading.ttf"; }
refused() { # <what> <pattern> <drawing>
  local out; out=$(one "$3"); is "$1 is refused" "$?" 1; t "$1: the report says so" "^REFUSED bad: .*$2" "$out"; }
line() { printf '<path d="M4 6h16M4 18L20 9" fill="none" stroke="%s" stroke-width="%s"/>' "$1" "$2"; }

# ---- what lets readers down ----
refused "a colour off the palette" '#FF0000 is not a colour of the brand' "$(line '#FF0000' 3)"
refused "a line too thin for a tab" '#8C6700 around .* thinner than a pixel' "$(line '#8C6700' 1.4)"
refused "a gap too thin for a tab" 'a gap around .* thinner than a pixel' '<path d="M3 3h8.4v18H3zM12.6 3H21v18h-8.4z" fill="#8C6700"/>'
refused "a gap between two lines on the mark's own ground" '#8C6700 around .* thinner' '<rect width="24" height="24" fill="#8C6700"/><path d="M6 6h5.5v12H6zM12.5 6H18v12h-5.5z" fill="#FEF9F5"/>'
refused "a mark too faint by day" 'is 1\.[0-9]:1 against the page by day' "$(line '#F4EFEB' 3)"
refused "a faint shape inside a strong one" '#3C6AD3 .* is 1\.[0-9]:1 against #8C6700 by day' '<rect x="2" y="2" width="20" height="20" fill="#8C6700"/><circle cx="12" cy="12" r="5" fill="#3C6AD3"/>'
refused "a faint shape on the mark's own ground, out to its edge" '#3C6AD3 .* is 1\.[0-9]:1 against #8C6700 by day' '<rect width="24" height="24" fill="#8C6700"/><path d="M0 24V12l12-8 12 8v12z" fill="#3C6AD3"/>'
refused "a drawing that runs out of its square" 'outside its square of 24' '<circle cx="20" cy="12" r="6" fill="#8C6700"/>'
refused "an embedded picture" 'it holds <image>' '<image href="data:image/png;base64,AAAA" width="24" height="24"/>'
refused "text that needs a font" 'it holds <text>' '<text x="2" y="20" fill="#8C6700">F</text>'
refused "a file from outside" 'it holds <use>' '<use href="other.svg#a"/>'
refused "a style sheet" 'it holds <style>' '<style>path{fill:red}</style>'
refused "a script on a shape" 'has onclick' '<circle cx="12" cy="12" r="8" fill="#8C6700" onclick="x()"/>'
refused "an empty drawing" 'draws nothing' ''
is "a refused drawing leaves the brand as it was" "$(LC_ALL=C ls -R "$B")" "$before"
# a colour the brand's night turns faint
cp -R "$B" "$P/dim"; subst "$P/dim/tokens.css" '--fernway-primary-text: #FABB00' '--fernway-primary-text: #3A2E10'
out=$(marks --use "$FX/waymark.svg" --brand "$P/dim" --font "$FX/heading.ttf"); is "a mark too faint by night is refused" "$?" 1
t "too faint by night: the report says so" 'against the page by night' "$out"
# style is the agent's and the owner's: thick, thin enough, sharp and round all pass
i=0
for good in "$(line '#8C6700' 2)" "$(line '#26201B' 6)" '<path d="M12 2l10 20H2z" fill="#3C6AD3"/>' '<circle cx="12" cy="12" r="12" fill="#8C6700"/>' \
  '<rect width="24" height="24" fill="#8C6700"/><path d="M0 24V12l12-8 12 8v12z" fill="#FEF9F5"/>'; do  # on its own ground, never beside the page (152)
  i=$((i+1)); cp -R "$B" "$P/style$i"; printf '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">%s</svg>\n' "$good" > "$P/d/good.svg"
  marks --use "$P/d/good.svg" --brand "$P/style$i" --font "$FX/heading.ttf" >/dev/null; is "a sound drawing passes whatever its style ($i)" "$?" 0
done

# ---- the owner chooses ----
three=("$FX/waymark.svg" "$FX/fern.svg" "$FX/stamp.svg")
marks "${three[@]:0:2}" --no-open >/dev/null; is "two drawings are no choice of three" "$?" 2
out=$(marks "${three[@]}" --font "$FX/heading.ttf" --no-open); is "three sound drawings are shown" "$?" 0
url=$(printf '%s' "$out" | grep -oE 'http://127\.0\.0\.1:[0-9]+/[^ ]*' | head -1)
t "it says how to keep the one the owner picks" 'petals marks --use .*fern\.svg' "$out"
board=$(curl -fsS "$url"); printf '%s' "$board" > "$P/board.html"
for m in waymark fern stamp; do
  for px in 16 32 64 128; do t "$m is shown at $px pixels" "src=\"$m-mark\\.svg\" width=\"$px\"" "$board"; done
  t "$m is shown by night" "src=\"$m-mark-night\\.svg\"" "$board"
  t "$m is shown in a browser tab" "class=\"tab\"><img src=\"$m-favicon\\.svg\" width=\"16\"" "$board"
done
t "each comes with its idea" 'A signpost: one post' "$board"
missing=""; for f in $(grep -oE 'src="[^"]+"' <<< "$board" | sort -u | cut -d'"' -f2); do curl -fsS "${url%/*}/$f" >/dev/null 2>&1 || missing="$missing $f"; done
is "every picture on the board is there" "$missing" ""
out=$("$PETALS" check "$P/board.html" --brand "$B" 2>&1); is "the board passes the brand's own check" "$?" 0
is "nothing is written before the owner picks" "$(LC_ALL=C ls -R "$B")" "$before"
(cd "$R" && "$PETALS" review --stop >/dev/null 2>&1)

# ---- a dark page with light panels: the name cannot be read on them in the page's text colour (148) ----
# fernway with its day turned over: the first value of each token is the day's
dusk() { cp -R "$B" "$1"; for v in 'bg: #FEF9F5=#26201B' 'text: #26201B=#FEF9F5' 'primary-text: #8C6700=#FABB00' 'accent: #3C6AD3=#7FA9FF'; do
  subst "$1/tokens.css" "--fernway-${v%=*};" "--fernway-${v%%:*}: ${v#*=};"; done; }
dusk "$P/dusk"; D="$P/dusk"
# the ink that also tells of errors is still the brand's ink
printf '\n## Token Roles\n\n| Role | Token |\n|---|---|\n| error | --fernway-bg |\n' >> "$D/colors.md"
sed 's/#8C6700/#FABB00/g; s/#3C6AD3/#7FA9FF/g' "$FX/fern.svg" > "$P/d/dusk.svg"
marks --use "$P/d/dusk.svg" --brand "$D" --font "$FX/heading.ttf" >/dev/null; is "a dark brand's mark is kept" "$?" 0
t "its name is in the page's text colour" 'fill="#FEF9F5"' "$(cat "$D/assets/fernway-wordmark.svg")"
t "and once more in the strongest words the brand pairs with its panels" 'fill="#26201B"' "$(cat "$D/assets/fernway-wordmark-on-surface.svg" 2>&1)"
t "by night the panels are dark, so there the words are light" 'fill="#F2EAE2"' "$(cat "$D/assets/fernway-wordmark-on-surface-night.svg" 2>&1)"
id=$(tr -d '`' < "$D/identity.md")
t "identity.md says where that one goes" 'assets/fernway-wordmark-on-surface\.svg .*--fernway-surface' "$id"
t "and what the mark does there" 'On --fernway-surface .*favicon' "$id"
marks --check --brand "$D" >/dev/null; is "petals marks --check holds it" "$?" 0
dusk "$P/mute"; subst "$P/mute/colors.md" '| Text #26201B on Surface #F4EFEB | 14.10 | reading |' '| Text #26201B on Surface #F4EFEB | 14.10 | decorative |'
subst "$P/mute/colors.md" '| Text (soft) #6B615A on Surface #F4EFEB | 5.28 | reading |' '| Text (soft) #6B615A on Surface #F4EFEB | 5.28 | decorative |'
subst "$P/mute/colors.md" '| Primary text #8C6700 on Surface #F4EFEB |' '| Primary text #8C6700 on Surface #FEF9F5 |'
subst "$P/mute/colors.md" '| Accent #3C6AD3 on Surface #F4EFEB | 4.39 | large |' '| Accent #3C6AD3 on Surface #F4EFEB | 4.39 | decorative |'
out=$(marks --use "$P/d/dusk.svg" --brand "$P/mute" --font "$FX/heading.ttf"); is "a brand that pairs no words with its panels is not served" "$?" 4
t "and is told what is missing" 'colors\.md pairs no words with --fernway-surface' "$out"

# ---- the chosen one becomes the brand's ----
out=$(marks --use "$FX/fern.svg" --font "$FX/heading.ttf"); is "the chosen mark is kept" "$?" 0
A="$B/assets"
is "with every file that follows from it" "$(LC_ALL=C ls "$A" | tr '\n' ' ')" "fernway-favicon-night.svg fernway-favicon.svg fernway-mark-night.svg fernway-mark.svg fernway-wordmark-night.svg fernway-wordmark.svg "
holds "the mark is the drawing, untouched" cmp -s "$FX/fern.svg" "$A/fernway-mark.svg"
night=$(cat "$A/fernway-mark-night.svg")
t "by night the word shade of the primary is the night one" '#FABB00' "$night"; t "by night the accent is the night accent" '#7FA9FF' "$night"
absent "and no day colour is left" '#8C6700|#3C6AD3' "$night"
t "the tile stands on the page's colour" '<rect [^>]*fill="#FEF9F5"' "$(cat "$A/fernway-favicon.svg")"
word=$(cat "$A/fernway-wordmark.svg")
t "the name is outlines in the text colour" '<path fill="#26201B" d="M' "$word"; absent "and needs no font" '<text|font-family' "$word"
t "a reader of the page hears the name" 'aria-label="fernway"' "$word"
id=$(cat "$B/identity.md")
t "identity.md says how small the mark may be" 'assets/fernway-mark\.svg .*16px' "$id"
t "how it is built" 'square of 32 units, in .--fernway-accent. and .--fernway-primary-text.' "$id"
t "what it shows" 'The idea: A frond' "$id"
t "what not to do with it" 'Never stretch' "$id"
t "and marks what petals chose" 'Never stretch.*<!-- generated -->' "$id"
"$PETALS" tokens "$B" --check >/dev/null 2>&1; is "the brand still agrees with itself" "$?" 0
marks --check >/dev/null; is "petals marks --check holds the files it made" "$?" 0
subst "$A/fernway-favicon-night.svg" '#FABB00' '#FABB01'
out=$(marks --check); is "a derived file edited by hand fails" "$?" 1
t "and is named" 'fernway-favicon-night\.svg is not derived' "$out"
marks >/dev/null; marks --check >/dev/null; is "petals marks makes it right again" "$?" 0
out=$(marks --use "$FX/stamp.svg" --font "$FX/heading.ttf"); is "a brand with a mark gets no second one" "$?" 2
holds "and its mark stays" cmp -s "$FX/fern.svg" "$A/fernway-mark.svg"
finish

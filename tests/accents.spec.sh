#!/usr/bin/env bash
# Spec: petals accents names the product accents people may take for one colour,
# in either theme, and lists colours that are still free; petals tokens points
# to it (#14, #95). Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
cp -R test/fixtures/brand-template/.brand "$P/.brand"; B="$P/.brand"
out=$("$PETALS" accents "$B"); is "a family with no look-alikes exits 0" "$?" 0
t "and says so" '^2 product accents\. No two measure closer than 20' "$out"
absent "petals tokens has nothing to add" 'LOOK' "$("$PETALS" tokens "$B" 2>&1)"

# two colours the owner called close on 2026-11-11, only the night values
subst "$B/colors.md" '| nara | #7A4E8C | #B58CC6 | paper |' '| nara | #7A4E8C | #3FC7CB | paper |'
subst "$B/colors.md" '| kori | #2E6E8E | | ink |' '| kori | #2E6E8E | #319ECD | ink |'
out=$("$PETALS" accents "$B"); is "a look-alike pair is for looking at, so it still exits 0" "$?" 0
t "the pair is named with its distance and theme" '^ +18\.7  nara and kori \(night\)$' "$out"
t "petals tokens points to the command" '^LOOK 1 pair' "$("$PETALS" tokens "$B" 2>&1)"

# free colours, from one part of the wheel
free=$("$PETALS" accents "$B" --hue 215-245 | grep -E '^  #')
t "a free colour comes with its nearest neighbour and its text colour" '^  #[0-9A-F]{6}  +[0-9.]+ from [a-z]+( \(may look the same\))?, (text|bg) on it reads [0-9.]+:1$' "$free"
"$PETALS" accents "$B" --hue blue >/dev/null 2>&1; is "a hue that is no range exits 2" "$?" 2
"$PETALS" accents "$P/none" >/dev/null 2>&1; is "no brand exits 3" "$?" 3
finish

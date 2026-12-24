#!/usr/bin/env bash
# Spec: scripts/sweep.sh, the last look before a release, passes only when real
# files were found and every one was judged. Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
git init -q "$P"
bash scripts/sweep.sh "$PETALS" "$P" >/dev/null; is "a sweep that found nothing fails" "$?" 1
echo '<p style="color:#ff0000">x</p>' > "$P/a.html"; git -C "$P" add a.html
out=$(bash scripts/sweep.sh "$PETALS" "$P"); is "a file with findings was judged" "$?:$out" "0:1 file(s), 0 not judged"
printf '#!/bin/sh\nexit 4\n' > "$P/broken"; chmod +x "$P/broken"
out=$(bash scripts/sweep.sh "$P/broken" "$P"); is "a petals that crashes fails the sweep" "$?" 1
t "and the file is named" 'not judged, exit 4 .*a\.html' "$out"
finish

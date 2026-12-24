#!/usr/bin/env bash
# Spec: petals vendor copies petals/ into another repository with a VERSION stamp
# (the petals commit, its tag when there is one, and a checksum per file), and
# --check fails when the copy is not exactly the version it names.
# Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
# a clean petals checkout at this commit, with this working tree's petals/ in it
git clone -q --no-hardlinks . "$P/src" 2>/dev/null
rsync -a --delete petals/ "$P/src/petals/"
git -C "$P/src" add -A petals && git -C "$P/src" -c user.name=t -c user.email=t@t commit -qm "petals under test" --allow-empty
want=$(git -C "$P/src" rev-parse HEAD)
mkdir -p "$P/umbrella"
out=$("$PETALS" vendor --from "$P/src" "$P/umbrella" 2>&1); rc=$?
[ "$rc" -eq 0 ]; ok "vendoring a clean checkout succeeds" "$out"
t "the stamp names the petals commit" "^petals [^ ]+ $want\$" "$(head -1 "$P/umbrella/petals/VERSION" 2>/dev/null)"
t "the copy holds the skill" 'SKILL.md' "$(ls "$P/umbrella/petals" 2>/dev/null)"
out=$("$PETALS" vendor --check "$P/umbrella" 2>&1); rc=$?
[ "$rc" -eq 0 ]; ok "an untouched copy passes --check" "$out"
t "--check names the version it verified" "matches petals .*${want:0:12}" "$out"
echo "# local edit" >> "$P/umbrella/petals/lib/petals/check.py"
out=$("$PETALS" vendor --check "$P/umbrella" 2>&1); rc=$?
[ "$rc" -eq 1 ]; ok "an edited file fails --check" "(rc $rc)"
t "the edited file is named" 'changed: lib/petals/check\.py' "$out"
"$PETALS" vendor --from "$P/src" "$P/umbrella" >/dev/null 2>&1
echo extra > "$P/umbrella/petals/extra.md"; rm "$P/umbrella/petals/references/voice-guide.md"
out=$("$PETALS" vendor --check "$P/umbrella" 2>&1)
t "an extra file is named" 'extra: extra.md' "$out"
t "a missing file is named" 'missing: references/voice-guide.md' "$out"
mkdir -p "$P/fakebin"; printf '#!/bin/sh\nfor a in "$@"; do echo "$a" >> "%s/trashed"; mv "$a" "%s/.t-$(basename "$a")"; done\n' "$P" "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
PATH="$P/fakebin:$PATH" "$PETALS" vendor --from "$P/src" "$P/umbrella" >/dev/null 2>&1
t "a file petals no longer ships goes to trash, never rm" 'extra\.md' "$(cat "$P/trashed" 2>/dev/null)"
[ ! -e "$P/umbrella/petals/extra.md" ] && [ -e "$P/umbrella/petals/references/voice-guide.md" ]; ok "vendoring again restores the exact copy"
echo dirty >> "$P/src/petals/SKILL.md"
out=$("$PETALS" vendor --from "$P/src" "$P/umbrella" 2>&1); rc=$?
[ "$rc" -eq 2 ]; ok "a dirty source is refused" "(rc $rc)"
t "the refusal says why" 'uncommitted changes' "$out"
finish

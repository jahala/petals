#!/usr/bin/env bash
# Spec: a fetch never overwrites a brand file the project commits. A tracked
# file under the target is canonical in that repository (petals' own product
# layer is), so the fetch keeps it byte for byte and names it on stderr.
# Untracked files are the fetched cache and are replaced as before. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
SRC="$PWD/test/fixtures/brand-repo-test-v1.1.0"
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
R="$P/proj"; mkdir -p "$R/.brand"
git -C "$R" init -q -b main
printf 'OURS\n' > "$R/.brand/colors.md"
git -C "$R" add .brand/colors.md && git -C "$R" -c user.name=t -c user.email=t@t commit -qm ours
printf 'OLD CACHE\n' > "$R/.brand/typography.md"
err=$("$PETALS" fetch "file://$SRC" --target "$R/.brand" 2>&1 >/dev/null); rc=$?
is "the fetch succeeds" "$rc" 0
[ "$(cat "$R/.brand/colors.md")" = "OURS" ]; ok "a committed brand file survives the fetch"
echo "$err" | grep -q 'colors.md'; ok "the kept file is named on stderr"
cmp -s "$SRC/.brand/typography.md" "$R/.brand/typography.md"; ok "an untracked cached file is replaced"
cmp -s "$SRC/.brand/voice.md" "$R/.brand/voice.md"; ok "files the project lacks are fetched"
[ -z "$(git -C "$R" status --porcelain -- .brand/colors.md)" ]; ok "git sees no change to the committed file"
finish

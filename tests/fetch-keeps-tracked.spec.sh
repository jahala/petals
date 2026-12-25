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
t "a mix of two brands is called one, with the way out" 'part of two brands.*git rm' "$err"
cmp -s "$SRC/.brand/typography.md" "$R/.brand/typography.md"; ok "an untracked cached file is replaced"
cmp -s "$SRC/.brand/voice.md" "$R/.brand/voice.md"; ok "files the project lacks are fetched"
[ -z "$(git -C "$R" status --porcelain -- .brand/colors.md)" ]; ok "git sees no change to the committed file"
# 2. a file the brand no longer has goes to the trash (#12); a product layer
#    the project commits, and work git would list as new, stay
mkdir -p "$P/fakebin" "$P/trash"
printf '#!/bin/sh\nfor a in "$@"; do mv "$a" "%s/trash/"; done\n' "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
Q="$P/cache"; mkdir -p "$Q/.brand/products/nara"
git -C "$Q" init -q -b main
printf '/.brand/*\n!/.brand/products/\n/.brand/products/*\n!/.brand/products/nara/\n' > "$Q/.gitignore"
echo ours > "$Q/.brand/products/nara/voice.md"
git -C "$Q" add .gitignore .brand && git -C "$Q" -c user.name=t -c user.email=t@t commit -qm layer
echo new > "$Q/.brand/products/nara/identity.md"
echo old > "$Q/.brand/motion.md"; echo id > "$Q/.brand/identity.md"
out=$(PATH="$P/fakebin:$PATH" "$PETALS" fetch "file://$SRC" --target "$Q/.brand" 2>/dev/null)
is "a fetch over a cache succeeds" "$?" 0
t "a project's own layer is no mix" '"mixed":\[\]' "$out"
[ ! -e "$Q/.brand/motion.md" ] && [ -e "$P/trash/motion.md" ]; ok "a file the brand dropped goes to the trash"
t "and is named" '"removed":\["motion.md"\]' "$out"
[ "$(cat "$Q/.brand/products/nara/voice.md")" = ours ]; ok "the project's own layer survives"
[ "$(cat "$Q/.brand/products/nara/identity.md")" = new ]; ok "new work in the layer survives"

# 3. the same brand through git: the latest tag, or the one --ref names
S="$P/source"; mkdir -p "$S"
git -C "$S" init -q -b main
for v in v1.1.0 v1.2.0; do
  rm -rf "$S/.brand"; cp -R "test/fixtures/brand-repo-test-$v/.brand" "$S/.brand"
  git -C "$S" add -A && git -C "$S" -c user.name=t -c user.email=t@t commit -qm "$v" && git -C "$S" tag "$v"
done
t "--ref fetches that version" '"strategy":"git","ref":"v1.1.0","version":"v1.1.0"' "$("$PETALS" fetch "$S" --ref v1.1.0 --target "$P/one" 2>&1)"
diff -r "$P/one" test/fixtures/brand-repo-test-v1.1.0/.brand >/dev/null; ok "every file of that version arrives"
finish

#!/usr/bin/env bash
# Spec: a brand source is data. .petalsrc arrives with a repository somebody
# else wrote, so its source can start no program, and a link in a brand folder
# brings in no file from outside it. Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
R="$P/project"; mkdir -p "$R/.brand"
cp test/fixtures/brand-template/.brand/*.md "$R/.brand/"
git init -q "$R"; git -C "$R" remote add origin "$R"
for source in "--upload-pack=touch $P/owned;" "ext::sh -c touch% $P/owned"; do
  printf 'brand:\n  source: "%s"\n  version: v1.0.0\n' "$source" > "$R/.petalsrc"
  (cd "$R" && "$PETALS" drift) >/dev/null 2>&1; is "petals drift cannot reach ${source%% *}" "$?" 2
  (cd "$R" && "$PETALS" fetch -- "$source") >/dev/null 2>&1; is "neither can petals fetch" "$?" 2
done
[ ! -e "$P/owned" ]; ok "and no command ran"

S="$P/source"; mkdir -p "$S"; cp -R "$R/.brand" "$S/.brand"; echo private > "$P/secret"
ln -s "$P/secret" "$S/.brand/notes.md"; ln -s "$P" "$S/.brand/assets"
out=$("$PETALS" fetch "$S" --target "$P/out" 2>&1); is "a brand with links is fetched" "$?" 0
[ -f "$P/out/colors.md" ] && [ ! -e "$P/out/notes.md" ] && [ ! -e "$P/out/assets" ]; ok "without what the links point to"
t "a link to a file is named" 'notes\.md is a link' "$out"
t "and a link to a folder" 'assets is a link' "$out"

mkdir -p "$P/linked"; ln -s "$S/.brand" "$P/linked/.brand"
"$PETALS" fetch "$P/linked" --target "$P/out2" >/dev/null 2>&1; is "a brand folder that is itself a link out is no brand" "$?" 1
[ ! -e "$P/out2/colors.md" ]; ok "and nothing in it is copied"

# the other way round: a link the project carries leads no fetched file out
mkdir -p "$P/home" "$P/assets-source/.brand/assets"; cp "$R/.brand/"*.md "$P/assets-source/.brand/"; echo x > "$P/assets-source/.brand/assets/run.sh"
ln -s "$P/home" "$R/.brand/assets"
"$PETALS" fetch "$P/assets-source" --target "$R/.brand" >/dev/null 2>&1; is "a fetch through a link is refused" "$?" 2
[ -z "$(ls "$P/home")" ]; ok "and nothing is written outside the brand folder"
finish

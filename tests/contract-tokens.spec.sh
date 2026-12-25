#!/usr/bin/env bash
# Spec: a component contract cites only tokens the brand defines. A contract
# naming a token tokens.css does not have would send an agent to build with a
# value nobody chose, so petals tokens --check fails on it, naming the file
# and the token. The blank forms petals ships cite only real tokens. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
cp -R test/fixtures/brand-plotplot-v1.15.0/.brand "$P/b"
"$PETALS" tokens "$P/b" >/dev/null 2>&1 || { echo "not ok - the fixture brand derives its tokens"; exit 1; }
mkdir -p "$P/b/components/families"
printf '# Button: contract\n\n| Use | Token |\n|-----|-------|\n| fill | --pp-primary |\n| radius | --pp-radius-md |\n' > "$P/b/components/button.md"
"$PETALS" tokens "$P/b" --check >/dev/null 2>&1; rc=$?
is "a contract citing only real tokens passes --check" "$rc" 0
printf '# Toggle: contract\n\n| Use | Token |\n|-----|-------|\n| ring | --pp-focus-ring |\n' > "$P/b/components/families/toggles.md"
out=$("$PETALS" tokens "$P/b" --check 2>&1); rc=$?
is "a contract citing an unknown token fails --check" "$rc" 1
t "the unknown token is named with its contract" 'UNKNOWN components/families/toggles\.md --pp-focus-ring' "$out"
printf '# Note\n\nRun petals tokens --check after editing; --format sarif also works.\n' > "$P/b/components/families/toggles.md"
"$PETALS" tokens "$P/b" --check >/dev/null 2>&1; rc=$?
is "a command-line flag in a contract's prose is not read as a token" "$rc" 0
rm -rf "$P/b/components"; mkdir -p "$P/b/components"
cp petals/templates/components/component.md petals/templates/components/family.md "$P/b/components/"
out=$("$PETALS" tokens "$P/b" --check 2>&1); rc=$?
is "the blank contract forms cite only real tokens" "$rc" 0
[ "$rc" = 0 ] || printf '%s\n' "$out" | sed 's/^/# /'
finish

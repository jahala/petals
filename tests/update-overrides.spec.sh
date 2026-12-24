#!/usr/bin/env bash
# Spec: an update, as petals/references/update.md runs it: fetch the new
# version, put the project's overrides back, derive the tokens. The override
# survives, and everything else follows the brand. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
S="$P/source"; R="$P/project"; mkdir -p "$S" "$R"
c() { git -C "$1" -c user.name=t -c user.email=t@t "${@:2}"; }
cp -R test/fixtures/brand-template/.brand "$S/.brand"
c "$S" init -q -b main; c "$S" add -A; c "$S" commit -qm one; c "$S" tag v1.0.0
printf 'brand:\n  source: %s\n  version: v1.0.0\n  overrides:\n    colors.primary: "#123456"\n    typography.body: null\n' "$S" > "$R/.petalsrc"
mkdir "$R/.brand"
p() { (cd "$R" && "$PETALS" "$@" 2>&1); }
p fetch "$S" --ref v1.0.0 >/dev/null; p overrides >/dev/null; p tokens >/dev/null
t "the override is in the tokens" '--larch-primary: #123456;' "$(cat "$R/.brand/tokens.css")"
t "its contrast pairs state the measured ratio" '#123456 on [A-Za-z ]+#F6F3EA \| 11\.46 \|' "$(cat "$R/.brand/colors.md")"

# the brand moves on: another accent, another version
subst "$S/.brand/colors.md" '#C98A1B' '#D09A2B'
subst "$S/.brand/colors.md" '| 5.04 |' '| 5.89 |'
subst "$S/.brand/colors.md" '| 2.65 |' '| 2.27 |'
subst "$S/.brand/identity.md" 'v1.0.0' 'v1.1.0'
c "$S" commit -qam two; c "$S" tag v1.1.0
drift=$(p drift); is "petals drift sees the new version" "$?" 1
t "and names it" 'v1\.1\.0' "$drift"
fetched=$(p fetch "$S"); is "the new version is fetched" "$?" 0
t "the latest tag, without being told" '"version":"v1\.1\.0"' "$fetched"
done_=$(p overrides); is "the overrides go back" "$?" 0
t "the set one is applied" '"applied":\["colors.primary"\]' "$done_"
t "the null one is named as inherited" 'typography.body.*inherits' "$done_"
p tokens >/dev/null
css=$(cat "$R/.brand/tokens.css")
t "the override survives the update" '--larch-primary: #123456;' "$css"
t "the brand's new accent arrives" '--larch-accent: #D09A2B;' "$css"
absent "the old accent is gone" '#C98A1B' "$css"
p tokens --check >/dev/null; is "the tokens agree with the markdown" "$?" 0
finish

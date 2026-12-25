#!/usr/bin/env bash
# Spec: petals overrides applies .petalsrc's overrides to the brand folder, and
# says of each key whether it was applied or why not (issue #11). Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
apply() { # apply <brand fixture> <overrides, as YAML lines>
  rm -rf "$P/proj"; mkdir -p "$P/proj/below"; cp -R "test/fixtures/$1/.brand" "$P/proj/.brand"
  printf 'brand:\n  source: x\n  version: v1.0.0\n  overrides:%b\n' "$2" > "$P/proj/.petalsrc"
  out=$(cd "$P/proj/below" && "$PETALS" overrides 2>&1); rc=$?
}
same() { diff -r "test/fixtures/$1/.brand" "$P/proj/.brand" > /dev/null; }

apply brand-repo-test-v1.1.0 '\n    colors.primary: "#FF0000"'
is "a colour override exits 0" "$rc" 0
t "it is reported as applied" '"applied":\["colors.primary"\]' "$out"
t "the table has the new value" '#FF0000' "$(grep '| Primary |' "$P/proj/.brand/colors.md" | head -1)"

apply brand-plotplot-v1.15.0 '\n    colors.primary: "#AA0000"'
t "the family brand's colour is overridden" '"applied":\["colors.primary"\]' "$out"
t "its CSS block has the new value, which the tokens derive from" '--pp-primary: *#AA0000' "$(cat "$P/proj/.brand/colors.md")"
"$PETALS" tokens "$P/proj/.brand" > /dev/null 2>&1
t "the derived tokens have it too" '--pp-primary: #AA0000;' "$(cat "$P/proj/.brand/tokens.css")"

apply brand-plotplot-v1.15.0 '\n    typography.headings: "Larken"'
t "a family override is applied" '"applied":\["typography.headings"\]' "$out"
t "the heading stack starts with the new family" "--font-heading: *'Larken'" "$(cat "$P/proj/.brand/typography.md")"

# the files a page builder reads restate the brand's colours and faces, so they follow
apply brand-template '\n    colors.accent: "#D0912A"\n    typography.heading: "Larken"'
t "both overrides are applied" '"applied":\["colors.accent","typography.heading"\]' "$out"
t "DESIGN.md has the project's accent" '^\| Accent \| #D0912A ' "$(cat "$P/proj/.brand/DESIGN.md")"
absent "and no longer the brand's" '#C98A1B' "$(cat "$P/proj/.brand/DESIGN.md")"
t "DESIGN.md has the project's heading face" '^\| h1 \| Larken ' "$(cat "$P/proj/.brand/DESIGN.md")"
absent "and no longer the brand's face" 'Fraunces' "$(cat "$P/proj/.brand/DESIGN.md")"
t "a face another role has stays where it is" '^\| body \| Inter ' "$(cat "$P/proj/.brand/DESIGN.md")"

apply brand-plotplot-v1.15.0 '\n    voice.terms: [{"term":"turbocharge","reason":"empty","use_instead":"work together"}]'
t "a forbidden term is added" '^\| turbocharge \| empty \| work together \|$' "$(cat "$P/proj/.brand/voice.md")"
printf '<p>Find turbocharge here.</p>\n' > "$P/proj/page.html"
t "the check then finds it" 'ERROR \[voice\].*turbocharge' "$(cd "$P/proj" && "$PETALS" check page.html --product - 2>&1)"

# what cannot be applied, or is there already, is skipped with a reason, and nothing changes
apply brand-repo-test-v1.1.0 '\n    colors.primary: null'
is "a null override exits 0" "$rc" 0
t "it is skipped, with the reason" '"key":"colors.primary","reason":"null' "$out"
holds "the brand is unchanged" same brand-repo-test-v1.1.0
apply brand-plotplot-v1.15.0 '\n    colors.nosuch: "#FF0000"\n    layout.width: 9px'
t "a role the brand does not have is skipped" '"key":"colors.nosuch","reason":"colors.md declares no' "$out"
t "an unknown key is skipped" '"key":"layout.width","reason":"no such override' "$out"
t "neither is reported as applied" '"applied":\[\]' "$out"
holds "the brand is unchanged by them" same brand-plotplot-v1.15.0

apply brand-plotplot-v1.15.0 '\n    voice.terms: [{"term":"Unlock","reason":"vague","use_instead":"open"}]'
t "a term the brand forbids already is skipped" '"key":"voice.terms","reason":"voice.md forbids these' "$out"

apply brand-repo-test-v1.1.0 ' {}'
is "an empty overrides map exits 0" "$rc" 0
finish

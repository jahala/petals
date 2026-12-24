#!/usr/bin/env bash
# Spec: a project that had findings before petals came can still be guarded
# (issue #24). With "gate: known: pass" in the base's .petalsrc, a finding the
# page already had before the change is a note; one more is an error. The page
# as it was is the record, so what is fixed cannot come back and no file has to
# be kept. Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
R="$P/repo"; mkdir -p "$R"
g() { git -C "$R" -c user.name=t -c user.email=t@t "$@"; }
gate() { (cd "$R" && "$PETALS" gate --format text "$@" 2>&1); }
page() { printf '<!doctype html><html lang="en"><title>x</title>\n'; printf '%s\n' "$@"; echo '</html>'; }
one='<p style="color:#ff0000">One</p>'; two='<p style="color:#00ff00">Two</p>'; three='<a href="#">Three</a>'; four='<p style="color:#0000ff">Four</p>'
g init -q -b main
cp -R test/fixtures/brand-template/.brand "$R/.brand"
page "$one" "$two" "$three" > "$R/old.html"
printf 'stages:\n  mockup:\n    - drafts/**\n' > "$R/.petalsrc"
g add -A && g commit -qm "petals arrives in a project with findings"
echo '<p>Fine.</p>' >> "$R/old.html"

out=$(gate); is "without the setting a touched page answers for all it has" "$?" 1
printf 'gate:\n  known: pass\n' > "$R/.petalsrc"
out=$(gate); is "a change cannot give itself the setting" "$?" 1
g add .petalsrc && g commit -qm "guard what is new"

out=$(gate); is "three findings the page had before let the change through" "$?" 0
is "each is on the record as a note" "$(grep -c '^NOTE .*Allowed: there before this change' <<<"$out")" 3
page "$four" "$one" "$two" "$three" > "$R/old.html"
out=$(gate); is "a fourth is refused" "$?" 1
t "and it is the new one, though it moved the others down" 'ERROR \[color\] line 2: #0000ff' "$out"
is "alone" "$(grep -c '^ERROR' <<<"$out")" 1
page "$one" "$one" "$two" "$three" > "$R/old.html"
out=$(gate); is "one more of a finding it had is refused too" "$(grep -c '^ERROR' <<<"$out")" 1
g add -A
out=$(cd "$R" && "$PETALS" guard pre-commit 2>&1); is "the commit hook holds the same line" "$?" 1
is "with one refusal" "$(grep -c '^petals: old.html' <<<"$out")" 1

page "$one" "$two" > "$R/old.html"
gate >/dev/null; is "a change that fixes one passes" "$?" 0
g add -A && g commit -qm "fix one"
page "$one" "$two" "$three" > "$R/old.html"
out=$(gate); is "and what was fixed cannot come back" "$?" 1
t "it is named" 'ERROR \[content\] line 4: href="#"' "$out"

page "$one" "$two" > "$R/old.html"
g mv old.html moved.html && g commit -qm "move the page"
out=$(gate --base main~1); is "a page that only moved keeps its record" "$?" 0
g switch -q -c work
page "$one" "$two" "$four" > "$R/moved.html"; g add -A && g commit -qm "work"
g switch -q main; page "$one" > "$R/moved.html"; g add -A && g commit -qm "main fixes another"; g switch -q work
out=$(gate --base main); is "a branch answers for what it added, not for what main fixed since" "$(grep -c '^ERROR' <<<"$out")" 1
t "which is the fourth" 'ERROR .*#0000ff' "$out"

printf 'stages:\n  mockup:\n    - drafts/**\ngate:\n  known: pass\n' > "$R/.petalsrc"; mkdir "$R/drafts"; page "$three" > "$R/drafts/a.html"; g add -A && g commit -qm "a draft"
g mv drafts/a.html live.html
out=$(gate); is "a draft that becomes a real page answers for what a draft may have" "$?" 1

printf 'gate:\n  known: maybe\n' > "$R/.petalsrc"; g add -A && g commit -qm "a typo"
echo '<p>x</p>' >> "$R/moved.html"
out=$(gate); is "a setting petals does not know is refused" "$?" 2
t "and the message says what it takes" 'gate: known: .*pass.*block' "$out"
finish

#!/usr/bin/env bash
# Spec: the kill test for invented brands (tests/kill-test/rubric.md). Two
# projects had no brand; agents gave each one, and other agents built three
# pages for each. Every page passes the check, and a search that shares no code
# with petals finds nothing outside the brand's tokens and no raw control. Then
# each fault is planted in a page of both projects: the search sees it, which
# proves the search, and so does the check. Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
search() { python3 -I tests/kill-test/search.py "$@"; }

for b in morningloaf holdfast; do
  for page in landing list form; do
    "$PETALS" check "tests/kill-test/$b/$page.html" --brand "tests/kill-test/$b/.brand" >/dev/null 2>&1; is "$b's $page passes the check" "$?" 0
  done
done
out=$(search tests/kill-test/morningloaf tests/kill-test/holdfast 2>&1); is "the search reads all six pages and is content" "$?" 0
is "with nothing outside the tokens and no raw control" "$out" ""

# <name> <what is planted> <what the search says> <what the check says>
plant() {
  for b in morningloaf holdfast; do
    at="$P/$1/$b"; mkdir -p "$at"; for part in .brand src list.html; do cp -R "tests/kill-test/$b/$part" "$at/$part"; done
    python3 -I - "$at/list.html" "$2" <<'PY'
import sys
name, planted = sys.argv[1:]
s = open(name, encoding="utf-8").read()
assert s.count("</body>") == 1
open(name, "w", encoding="utf-8").write(s.replace("</body>", planted + "</body>"))
PY
    t "the search finds $1 in $b" "$3" "$(search "$at" 2>&1)"
    t "and the check names it" "$4" "$("$PETALS" check "$at/list.html" --brand "$at/.brand" 2>&1)"
  done
}
plant "a colour" '<style>.zz { color: #12AB9F; }</style>' 'colour #12AB9F' '#12AB9F is not in the palette'
plant "a font" '<style>.zz { font-family: Lobster, serif; }</style>' 'font-family: Lobster' 'ERROR \[typography\].*Lobster'
plant "a radius" '<style>.zz { border-radius: 7px; }</style>' 'border-radius: 7px' '\[surface\].*7px'
plant "a shadow" '<style>.zz { box-shadow: 0 9px 31px var(--zz, currentColor); }</style>' 'box-shadow: 0 9px 31px' 'box-shadow matches no shadow recipe'
plant "a raw button" '<button>Go</button>' 'raw line [0-9]+ <button' 'raw <button> rebuilds a component'
plant "a raw checkbox" '<label><input type="checkbox"> Rain</label>' 'raw line [0-9]+ <input' 'raw <input type=checkbox> rebuilds a component'
finish

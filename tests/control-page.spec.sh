#!/usr/bin/env bash
# Spec: a hand-built control page with one known violation per rule fails on
# every rule petals check declares. The rule list comes from the SARIF driver, so
# a rule added without a violation on the control page fails here. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
PAGE=test/fixtures/control/control.html
BRAND=test/fixtures/brand-plotplot-v1.9.0/.brand
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
# the frozen brand plus what it lacks: a component contract, so the reuse rule has
# one to break, a bold cut of the heading face that headings are not set in, and
# the one width that face has
cp -R "$BRAND" "$P/brand" && cp -R test/fixtures/control/components "$P/brand/components"
subst "$P/brand/typography.md" '| Body | Hanken Grotesk | 400, 500, 600, 700 | normal |' '| Body | Hanken Grotesk | 400, 500, 600, 700 | normal |
| Posters | Protest Riot | 700 | normal |'
subst "$P/brand/typography.md" '| Role | Font Family | Weight | Style |' '| Role | Font Family | Weight | Style | Width |'
subst "$P/brand/typography.md" '| Headings | Protest Riot | 400 | normal |' '| Headings | Protest Riot | 400 | normal | 100% |'
subst "$P/brand/typography.md" '| Posters | Protest Riot | 700 | normal |' '| Posters | Protest Riot | 700 | normal | 100% |'
"$PETALS" check "$PAGE" --brand "$P/brand" --product petals --format sarif > "$P/log.sarif"; rc=$?
python3 -I - "$P/log.sarif" "$rc" <<'PY'
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); rc = int(sys.argv[2])
run = d["runs"][0]
declared = sorted(r["id"] for r in run["tool"]["driver"]["rules"])
fired = {r["ruleId"] for r in run["results"]}
fails = 0
for rid in declared:
    hit = rid in fired
    print(("ok - " if hit else "not ok - ") + "the control page trips " + rid)
    fails += not hit
ok = rc != 0
print(("ok - " if ok else "not ok - ") + "the control page fails the check"); fails += not ok
sys.exit(fails)
PY
fails=$((fails + $?))
finish

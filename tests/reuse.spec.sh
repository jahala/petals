#!/usr/bin/env bash
# Spec: the check reads the brand's component contracts and flags a control
# rebuilt by hand. Outside a component's home, a raw element its Covers column
# names, without the contract's class, is an error that names the home. The
# home itself, a use with the class, a capitalised component (<Button>) and
# quoted markup are fine. Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
F=test/fixtures/reuse

out=$("$PETALS" check "$F/src/page.html" --brand "$F/brand" --product petals 2>&1); rc=$?
t "a raw button outside its home is an error naming the home" 'ERROR \[reuse\] line 3: a raw <button> rebuilds a component\. Use \.btn from src/components/button\.html \(components/button\.md\)\.' "$out"
t "a raw checkbox outside its home is an error naming the home" 'ERROR \[reuse\] line 5: a raw <input type=checkbox> rebuilds a component\. Use \.check from src/components/checkbox\.html \(components/checkbox\.md\)\.' "$out"
n "a use with the contract's class is fine" 'line (2|4): a raw' "$out"
n "an element no contract covers is fine" 'line 6: a raw' "$out"
n "a capitalised component is the component in use" 'line 7: a raw' "$out"
n "quoted markup is not a control" 'line 8: a raw' "$out"
t "the summary counts reuse" '^Reuse: +2 error\(s\)' "$out"
[ "$rc" = 1 ]; ok "rebuilt controls fail the check" "(rc $rc)"

# ---- a component's homes, in a project of its own so that paths resolve -------------------------
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
cp -R "$F/brand" "$P/.brand"; mkdir -p "$P/web/ui" "$P/kit"
contract() { printf '# %s: contract\n\n## Home\n\n| File | Class | Covers |\n|------|-------|--------|\n%s\n' "$1" "$2" > "$P/.brand/components/$1.md"; }
contract button "$(printf '| web/ui/button.tsx | `Button` | `button` |\n| kit/kit.css | `btn` | `button` |')"
contract field "$(printf '| web/ui/field.tsx | `Field` | `input` |\n| kit/kit.css | `field` | `input` |')"
contract checkbox "$(printf '| web/ui/checkbox.tsx | `Checkbox` | `input[type=checkbox]` |\n| kit/kit.css | `check` | |')"
contract menu-button '| web/ui/menu-button.tsx | `menu-btn` | `button` |'
judge() { printf '%s\n' "$2" > "$P/$1"; "$PETALS" check "$P/$1" --product petals 2>&1; }

out=$(judge page.html '<button class="btn primary" type="submit">Resolve</button>')
absent "the second home's class is a use of the component" '\[reuse\]' "$out"
out=$(judge page.html '<button class="Button" type="submit">Resolve</button>')
absent "and so is the first home's" '\[reuse\]' "$out"
out=$(judge page.html '<input type="checkbox" class="check" id="a">')
absent "a home whose row covers nothing still gives its class" '\[reuse\]' "$out"
out=$(judge page.html '<button type="submit">Resolve</button>')
t "a raw one is still a rebuild, and the message names every home" \
  'a raw <button> rebuilds a component\. Use Button from web/ui/button\.tsx or btn from kit/kit\.css \(components/button\.md\), or menu-btn from web/ui/menu-button\.tsx \(components/menu-button\.md\)\.' "$out"
is "once" "$(printf '%s\n' "$out" | grep -c 'ERROR \[reuse\]')" 1
out=$(judge page.html '<input type="checkbox" class="field" id="a">')
t "the most specific contract answers, so a field's class on a checkbox is no use of the checkbox" 'raw <input type=checkbox> .*Use Checkbox from' "$out"
absent "and it names only the contract that answers" 'Field' "$out"
out=$(judge page.html '<button class="menu-btn" type="button">More</button>')
absent "two components may cover one element: the class of either is a use" '\[reuse\]' "$out"
out=$(judge web/ui/button.tsx 'export const Button = (p) => <button type="button" {...p} />;')
absent "a file that is one home builds what the component covers, whatever its other homes are" '\[reuse\]' "$out"
out=$(judge web/ui/checkbox.tsx 'export const Checkbox = (p) => <input type="checkbox" {...p} />;')
absent "also when a wider contract covers the element" '\[reuse\]' "$out"
out=$(judge web/ui/other.tsx 'export const Other = (p) => <button type="button" {...p} />;')
t "a file that is no home may not" 'ERROR \[reuse\]' "$out"

out=$("$PETALS" check "$F/src/page.html" --brand "$F/brand" --product petals --format sarif 2>&1)
t "SARIF names the rule reuse/rebuilt-component" '"ruleId": *"reuse/rebuilt-component"' "$out"

out=$("$PETALS" check "$F/src/page.html" --brand test/fixtures/brand-plotplot-v1.11.0/.brand --product petals 2>&1)
n "a brand without contracts flags no rebuild" '\[reuse\]' "$out"
t "and the summary says there are no contracts" '^Reuse: +no contracts' "$out"
finish

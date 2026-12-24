#!/usr/bin/env bash
# Spec: the edit-time hook in references/guardrails.md, run as the guide prints
# it. It hands findings to the agent, says when petals could not judge (#105),
# and is silent on a clean page. Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
awk '/^#!\/bin\/sh/{on=1} /^```/{on=0} on' petals/references/guardrails.md > "$P/hook.sh"
cp -R test/fixtures/brand-template/.brand "$P/.brand"
PATH=$PWD/petals/bin:$PATH; export PATH
edit() { printf '{"tool_input":{"file_path":"%s"}}' "$P/$1" | sh "$P/hook.sh" 2>&1; }
echo '<p>Plans</p>' > "$P/good.html"; out=$(edit good.html); is "a clean page is let through in silence" "$?:$out" "0:"
echo '<p style="color:#ff0000">Plans</p>' > "$P/bad.html"; out=$(edit bad.html); is "a finding stops the agent" "$?" 2
t "with the finding" 'ERROR \[color\] line 1: #ff0000' "$out"
out=$(edit notes.txt); is "a file that is no page is left alone" "$?:$out" "0:"
mv "$P/.brand" "$P/away"; out=$(edit bad.html); is "a page petals could not judge stops the agent" "$?" 2
t "and it says the page was not judged" 'did not judge .*bad\.html.*no brand' "$out"
finish

#!/usr/bin/env bash
# Spec: the workflows stay inside GitHub's terms for Actions: they only test and
# publish this repository's own code, never on a timer, and no run is left
# hanging or doing work nobody waits for. Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
judge() { # judge <file>: what is wrong with this workflow, a line each
  code=$(sed 's/^ *#.*//' "$1")
  jobs=$(grep -cE '^ +runs-on:' <<<"$code"); limits=$(grep -cE '^    timeout-minutes: ([1-9]|1[0-9]|20)$' <<<"$code")
  [ "$jobs" -gt 0 ] || echo "no job found"
  [ "$jobs" -eq "$limits" ] || echo "a job has no timeout-minutes of at most 20"
  grep -qE '^ *(schedule|- cron|repository_dispatch|workflow_run|issues|issue_comment):' <<<"$code" && echo "runs on a timer or on something other than a change to the code"
  grep -qE '^concurrency:' <<<"$code" || echo "a newer push does not cancel the older run"
  grep -qE '^permissions:' <<<"$code" || echo "does not say which permissions it needs"
  grep -E '^ *-? *uses:' <<<"$code" | grep -vqE '@[0-9a-f]{40}( |$)' && echo "an action is not pinned to a commit"
  return 0
}
for file in .github/workflows/*; do is "$(basename "$file")" "$(judge "$file")" ""; done

# each rule fails when it is broken
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
broken() { sed "$2" .github/workflows/ci.yml > "$P/w.yml"; t "$1 is caught" "$3" "$(judge "$P/w.yml")"; }
broken "a timer" 's/^  pull_request:/  schedule:/' 'timer'
broken "a job without a limit" '/timeout-minutes/d' 'timeout'
broken "a run nobody waits for" '/^concurrency/d' 'cancel'
broken "a missing permission block" '/^permissions/d' 'permissions'
broken "an action by tag" 's/@[0-9a-f]\{40\}/@v6/' 'not pinned'
finish

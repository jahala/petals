#!/usr/bin/env bash
# Spec: every shell script here is free of shellcheck errors, and the specs
# share one set of helpers and edit files the same way on macOS and Linux.
# Prints TAP. Run from the repo root: bash tests/shellcheck.spec.sh
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
command -v shellcheck >/dev/null || { echo "shellcheck is not installed"; exit 127; }
scripts=(scripts/*.sh tests/*.sh tests/lib/*.sh tests/book/*.sh)
out=$(printf '%s\0' "${scripts[@]}" | xargs -0 -n 8 -P 4 shellcheck -S error -f gcc 2>&1); rc=$?
is "${#scripts[@]} shell scripts have no shellcheck errors" "$out$([ "$rc" -eq 0 ] || echo " (exit $rc)")" ""

specs=(tests/*.spec.sh tests/book/*.spec.sh)
# sed -i takes its arguments differently on macOS and Linux, so a test that
# edits a file with it passes on one and silently edits nothing on the other
is "no spec edits a file with sed -i" "$(grep -nE '(^|[^-a-z])sed -i' "${specs[@]}" | grep -vE '^tests/shellcheck|^[^:]+:[0-9]+:[[:space:]]*#')" ""
# one home for the helpers and for how a spec ends (issue #80)
is "every spec sources tests/lib/tap.sh" "$(grep -L '^\. tests/lib/tap\.sh$' "${specs[@]}")" ""
is "every spec ends with finish" "$(for s in "${specs[@]}"; do [ "$(tail -1 "$s")" = finish ] || echo "$s"; done)" ""
is "no spec defines a helper of its own over a shared one" "$(grep -nE '^(ok|pass|fail|holds|is|t|n|absent|finish|subst)\(\)' "${specs[@]}")" ""
# a crashed check must not read as "found nothing" (issue #87)
out=$(PETALS=/usr/bin/false; n "x" 'y' "$("$PETALS" check page.html 2>&1)")
is "an absence check fails when the check did not run" "$out" "not ok - x: the check did not finish"
finish

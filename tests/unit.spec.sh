#!/usr/bin/env bash
# Spec: the Python unit tests under tests/unit/. They hold the parts whose
# answers a page cannot show one by one: colour maths against independent
# references, the readers' hard cases, and the package's layers. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
out=$(PYTHONPATH=petals/lib:tests/unit python3 -B -m unittest discover -s tests/unit -v 2>&1); rc=$?
while IFS= read -r line; do
  case "$line" in
    *" ... ok") pass "${line% ... ok}" ;;
    *" ... FAIL" | *" ... ERROR") fail "${line% ... *}" ;;
  esac
done <<< "$out"
[ "$rc" -eq 0 ] || printf '%s\n' "$out" | sed -n '/^=====/,$p' | sed 's/^/# /'
is "the unit tests ran and passed" "$rc" 0
finish

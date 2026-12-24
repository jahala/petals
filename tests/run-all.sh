#!/usr/bin/env bash
# Run the specs, a few at a time, and print each one's TAP lines and time as it
# ends. Exits 1 when any spec fails.
#   bash tests/run-all.sh             every spec
#   bash tests/run-all.sh gate        the specs with "gate" in their name
#   JOBS=2 bash tests/run-all.sh      how many run at once (default 4)
cd "$(dirname "$0")/.." || exit 1
if [ "${1:-}" = --one ]; then
  start=$(date +%s)
  out=$(bash "$2" 2>&1); code=$?
  # one write, so two specs that end together do not mix their lines
  printf '%s\n# %s %ds\n' "$(printf '%s\n' "$out" | grep -E '^(ok|not ok|#) ?')$([ "$code" -eq 0 ] || printf '\nnot ok - %s exited %s\n%s' "$2" "$code" "$(printf '%s\n' "$out" | grep -vE '^ok ' | tail -8 | sed 's/^/# /')")" \
    "$2" "$(($(date +%s) - start))"
  exit "$((code != 0))"
fi
specs=(tests/*"${1:-}"*.spec.sh)
[ -f "${specs[0]}" ] || { echo "no spec matches \"$1\"" >&2; exit 2; }
start=$(date +%s)
printf '%s\0' "${specs[@]}" | xargs -0 -n 1 -P "${JOBS:-4}" bash tests/run-all.sh --one
rc=$?
echo "# ${#specs[@]} spec(s) in $(($(date +%s) - start))s: $([ "$rc" -eq 0 ] && echo "all pass" || echo "some fail")"
[ "$rc" -eq 0 ]

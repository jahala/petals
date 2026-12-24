#!/usr/bin/env bash
# sweep.sh <petals> <folder>...: run a built petals over the real UI files git
# tracks in these projects, before a release. Findings are fine. A file petals
# could not judge fails the sweep, and so does a sweep that found no files.
set -uo pipefail
PETALS="${1:?usage: sweep.sh <petals> <folder>...}"; shift
BRAND="$(cd "$(dirname "$0")/.." && pwd)/test/fixtures/brand-template/.brand"
export PETALS BRAND
seen=$(for folder in "$@"; do
  git -C "$folder" ls-files -z -- '*.html' '*.css' '*.scss' '*.jsx' '*.tsx' '*.vue' '*.svelte' '*.astro' |
    (cd "$folder" && xargs -0 -n 1 -P 6 bash -c '[ -f "$0" ] || exit 0; "$PETALS" check "$0" --brand "$BRAND" --product - >/dev/null 2>&1; echo "$? $PWD/$0"')
done)
total=$(grep -c . <<<"$seen"); unjudged=$(grep -vE '^[01] |^$' <<<"$seen")
[ -z "$unjudged" ] || printf 'not judged, exit %s\n' "$unjudged"
echo "$total file(s), $(grep -c . <<<"$unjudged") not judged"
[ "$total" -gt 0 ] && [ -z "$unjudged" ]

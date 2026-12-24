#!/usr/bin/env bash
# Spec: the README tells the truth. Its "Try it" command runs from a clone and
# prints exactly the output shown under it, its version is petals --version,
# and it passes petals' own check. Prints TAP. Run from the repo root.
# After a deliberate change to the check's output: bash tests/readme.spec.sh --write
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
BRAND=test/fixtures/brand-plotplot-v1.11.0/.brand
# the Nth fenced block of the "## Try it" section
block() { awk -v want="$1" '/^## /{s=($0=="## Try it")} s && /^```/{n++; next} s && n==2*want-1' README.md; }

cmd=$(block 1 | grep -v '^git clone')
shown=$(block 2)
holds "the Try it section has a command" [ -n "$cmd" ]
holds "the Try it section shows its output" [ -n "$shown" ]
real=$(bash -c "$cmd" 2>&1)
if [ "${1:-}" = "--write" ]; then
  # after a deliberate change to the check's output: put the real run under the command
  python3 -I scripts/write-readme-output.py "$real"
  echo "wrote the Try it output in README.md"; exit 0
fi
holds "the command prints exactly what the README shows" [ "$real" = "$shown" ]
[ "$real" = "$shown" ] || diff <(echo "$shown") <(echo "$real") | sed 's/^/# /'
ver=$(bash petals/bin/petals --version | awk '{print $NF}')
holds "the README's version is petals --version ($ver)" grep -q "^Version $ver " README.md
out=$("$PETALS" check README.md --brand "$BRAND" --product petals 2>&1)
holds "the README passes petals check" grep -q '^Result: PASS' <<<"$out"
echo "$out" | grep -E '^(ERROR|WARNING)' | sed 's/^/# /'
finish

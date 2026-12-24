#!/usr/bin/env bash
# Spec: petals drift compares the version .petalsrc pins with the source's own
# and gives each state its own exit code. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
mkdir -p "$P/proj/below"
FIXTURES=$PWD/test/fixtures
drift() { # drift <pinned version> <source> [folder to call from]
  printf 'brand:\n  source: %s\n  version: %s\n' "$2" "$1" > "$P/proj/.petalsrc"
  out=$(cd "$P/proj/${3:-.}" && "$PETALS" drift 2>&1); rc=$?
}

drift v1.1.0 "$FIXTURES/brand-repo-test-v1.2.0"
is "v1.1.0 against v1.2.0 exits 1" "$rc" 1
t "it says drift" '"status":"drift"' "$out"
t "it names the local version" '"local_version":"v1\.1\.0"' "$out"
t "it names the central version" '"central_version":"v1\.2\.0"' "$out"

drift v1.1.0 "$FIXTURES/brand-repo-test-v1.1.0"
is "the same version exits 0" "$rc" 0
t "it says current" '"status":"current"' "$out"

drift v1.3.0 "$FIXTURES/brand-repo-test-v1.2.0"
is "a version ahead of the source exits 4" "$rc" 4
t "it says ahead" '"status":"ahead"' "$out"

drift v1.10.0 "$FIXTURES/brand-repo-test-v1.2.0"
is "v1.10.0 is newer than v1.2.0" "$rc" 4

drift v1.1.0 /nonexistent/path/99999
is "a source that is not there exits 2" "$rc" 2
t "it says the source cannot be reached" 'Cannot reach brand source' "$out"

cp -R "$FIXTURES/brand-repo-test-v1.2.0" "$P/central"
drift v1.1.0 ../central below
is "a relative source is read from the project's root, wherever the caller is" "$rc" 1

printf 'brand:\n  version: v1.9.0\n' > "$P/proj/.petalsrc"
out=$(cd "$P/proj" && "$PETALS" drift 2>&1); rc=$?
is "a .petalsrc without a source exits 3" "$rc" 3
t "it says what to run" 'petals init --from' "$out"
finish

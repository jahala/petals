#!/usr/bin/env bash
# Spec: petals fetch without a source brings the brand and the version that
# .petalsrc pins (issue #156). Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
S="$P/source"; R="$P/project"; mkdir -p "$S" "$R/below"
g() { git -C "$S" -c user.name=t -c user.email=t@t "$@"; }
g init -q -b main
for v in v1.1.0 v1.2.0; do
  cp -R "test/fixtures/brand-repo-test-$v/.brand" "$S/"; g add .brand; g commit -qm "$v"; g tag "$v"
done
pin() { printf 'brand:\n' > "$R/.petalsrc"; printf '  %s\n' "$@" >> "$R/.petalsrc"; }
fetch() { out=$(cd "$R/${at:-.}" && "$PETALS" fetch "$@" 2>&1); rc=$?; }

pin "source: file://$S" "version: v1.1.0"
fetch; is "no source: the pinned one is fetched" "$rc" 0
t "at the pinned version, which it names" '"ref":"v1\.1\.0","version":"v1\.1\.0"' "$out"
t "and the files are that version's" 'v1\.1\.0' "$(cat "$R/.brand/identity.md")"
fetch --ref v1.2.0; t "--ref wins over the pinned version" '"ref":"v1\.2\.0"' "$out"
pin "source: https://brand.invalid/brand.git" "version: v1.1.0"
fetch "file://$S" --ref v1.2.0; t "a source on the command line wins" '"ref":"v1\.2\.0"' "$out"
pin "source: ../source" "version: v1.1.0"
at=below fetch; t "a relative source is read from the project's root" '"ref":"v1\.1\.0"' "$out"
pin "source: file://$S"
fetch; is "without a version it is the source's files as they are" "$rc" 0
t "and the version is named" '"version":"v1\.2\.0"' "$out"
pin "source: file://$S" "version: v9.9.9"
fetch; is "a version the source does not have is refused" "$rc" 2
t "and named" 'v9\.9\.9' "$out"

# a folder that is no git repository has one version, its own
F="$PWD/test/fixtures/brand-repo-test-v1.1.0"; cp -R "$F" "$P/plain"
pin "source: $P/plain" "version: v1.1.0"
fetch; is "a plain folder at the pinned version is fetched" "$rc" 0
pin "source: $P/plain" "version: v1.2.0"
fetch; is "a plain folder at another version is refused" "$rc" 2
t "with both versions named" 'v1\.1\.0.*v1\.2\.0|v1\.2\.0.*v1\.1\.0' "$out"

pin "version: v1.1.0"
fetch; is "no source anywhere is wrong usage" "$rc" 2
t "and it says where to name one" 'petalsrc' "$out"
finish

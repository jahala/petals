#!/usr/bin/env bash
# Spec: a petals release, planted by the plotplot stem, is a gate of
# `plotplot check` (issue #4). A scratch repository pins the file
# scripts/build-release.sh makes. The stem downloads only over https, so this
# puts the archive's files where the stem's own `place` does (plotplot,
# src/lock/judges.rs) and takes nothing from this checkout; the real `plotplot`
# then verifies the pin and judges. Needs `plotplot` on the PATH and says so
# where it is missing; tests/release.spec.sh holds the archive's contents
# everywhere. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
if ! command -v plotplot >/dev/null 2>&1; then echo "ok - # SKIP plotplot is not installed here"; finish; fi

P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
bash scripts/build-release.sh "$P/dist" >/dev/null || { echo "not ok - the build runs"; exit 1; }
v=$("$PETALS" --version | awk '{print $2}')
sha=$(cut -d' ' -f1 "$P/dist/petals-$v.tar.gz.sha256")

R="$P/repo"; bed="$R/.plotplot/beds/petals"; mkdir -p "$R/.plotplot/bin" "$bed/artifact"
g() { git -C "$R" -c user.name=t -c user.email=t@t -c core.hooksPath=/dev/null "$@"; }
g init -q -b main
cp -R test/fixtures/brand-plotplot-v1.9.0/.brand "$R/.brand"
printf 'brand:\n  version: v1.9.0\n' > "$R/.petalsrc"
printf '.plotplot/\n' > "$R/.gitignore"
{
  printf 'season = "2026.09"\n\n[judges.petals]\nversion = "%s"\n' "$v"
  for triple in aarch64-apple-darwin x86_64-apple-darwin aarch64-unknown-linux-musl x86_64-unknown-linux-musl; do
    printf '\n[judges.petals.platforms.%s]\nurl = "https://petals.invalid/petals-%s.tar.gz"\nsha256 = "%s"\n' "$triple" "$v" "$sha"
  done
} > "$R/garden.lock"
g add .brand .petalsrc .gitignore garden.lock && g commit -qm base

tar -xzf "$P/dist/petals-$v.tar.gz" -C "$bed/artifact"
cp "$bed/artifact/petals" "$R/.plotplot/bin/petals"
printf '%s\n' "$sha" > "$R/.plotplot/bin/petals.sha256"
[ ! -f "$bed/artifact/garden.json" ] || cp "$bed/artifact/garden.json" "$bed/garden.json"
is "the stem takes it for the release the lock pins" "$(cd "$R" && plotplot lock verify 2>&1)" "petals $v verified"

errors() { python3 -I -c 'import json, sys; print(" ".join(r["tool"]["driver"]["name"] + ":" + ",".join(sorted(x["ruleId"] for x in r["results"] if x["level"] == "error")) for r in json.load(open(sys.argv[1]))["runs"]))' "$1"; }
printf '<p style="color:#1C1610">x</p>\n' > "$R/page.html"
(cd "$R" && plotplot check --format sarif) > "$P/clean.sarif" 2>/dev/null; is "a colour of the brand passes the garden's check" "$?" 0
is "and petals did judge it" "$(errors "$P/clean.sarif")" "petals:"
printf '<p style="color:#3B82F6">x</p>\n' > "$R/page.html"
(cd "$R" && plotplot check --format sarif) > "$P/off.sarif" 2>/dev/null; is "an off-palette colour blocks it" "$?" 2
is "and the finding stands in the garden's one log" "$(errors "$P/off.sarif")" "petals:color/off-palette"
finish

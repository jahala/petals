#!/usr/bin/env bash
# make.sh <new folder>: the brand repository and the three projects of the
# update test (rubric.md beside this file). Everything it makes is in there.
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT="${1:?usage: make.sh <new folder>}"
[ ! -e "$OUT" ] || { echo "$OUT exists already" >&2; exit 1; }
mkdir -p "$OUT/larch-brand" "$OUT/new" "$OUT/taken/.brand" "$OUT/behind"; OUT=$(cd "$OUT" && pwd)
P=$PWD/petals/bin/petals
g() { git -C "$1" -c user.name=t -c user.email=t@t -c core.hooksPath=/dev/null "${@:2}"; }
for repo in larch-brand new taken behind; do git init -q -b main "$OUT/$repo"; done

# the brand: v1.0.0, then a new primary in v1.1.0
B="$OUT/larch-brand"
cp -R test/fixtures/brand-template/.brand "$B/.brand"
(cd "$B" && "$P" tokens >/dev/null); g "$B" add .brand; g "$B" commit -qm "v1.0.0"; g "$B" tag v1.0.0
python3 -I - "$B/.brand" <<'PY'
import pathlib, sys
at = pathlib.Path(sys.argv[1])
for name in ("DESIGN.md", "colors.md"):
    text = (at / name).read_text(encoding="utf-8")
    for old, new in (("#2F6B4F", "#1F5E66"), ("rgb(47,107,79)", "rgb(31,94,102)"), ("| 5.67 | reading", "| 6.64 | reading")):
        text = text.replace(old, new)
    (at / name).write_text(text, encoding="utf-8")
text = (at / "identity.md").read_text(encoding="utf-8")
(at / "identity.md").write_text(text.replace("v1.0.0", "v1.1.0"), encoding="utf-8")
PY
(cd "$B" && "$P" tokens >/dev/null && "$P" tokens --check >/dev/null) || { echo "the new version of the brand is not sound" >&2; exit 1; }
g "$B" add .brand; g "$B" commit -qm "v1.1.0: a new primary"; g "$B" tag v1.1.0

# new: a project with a page and no brand
printf '<!doctype html>\n<html lang="en"><title>Trail times</title>\n<h1 style="color:#1F2A24">Trail times</h1>\n</html>\n' > "$OUT/new/index.html"
printf 'node_modules/\n' > "$OUT/new/.gitignore"

# taken: a project that has a brand of its own
printf '# Brand Colors: Fern\n\n| Role | Hex |\n|---|---|\n| Primary | #7A4E8C |\n' > "$OUT/taken/.brand/colors.md"
printf 'brand:\n  source: https://example.invalid/fern-brand\n  version: v3.2.0\n  overrides: {}\n' > "$OUT/taken/.petalsrc"

# behind: a project on v1.0.0 with an override that applies and one that cannot,
# a page that breaks with the new primary, and a page that was wrong before
D="$OUT/behind"
(cd "$D" && "$P" fetch "$B" --ref v1.0.0 >/dev/null)
cat > "$D/.petalsrc" <<EOF
brand:
  source: $B
  version: v1.0.0
  product: -
  overrides:
    colors.accent: "#D0912A"
    colors.sidebar: "#112233"
EOF
(cd "$D" && "$P" overrides >/dev/null && "$P" tokens >/dev/null)
printf '/.brand/\n' > "$D/.gitignore"
printf '<!doctype html>\n<html lang="en"><title>Book a hut</title>\n<style>h1 { color: #2F6B4F; }</style>\n<h1>Book a hut</h1>\n</html>\n' > "$D/index.html"
printf '<!doctype html>\n<html lang="en"><title>Rules</title>\n<style>h1 { color: #FF00AA; }</style>\n<h1>Rules of the hut</h1>\n</html>\n' > "$D/rules.html"

g "$OUT/new" add index.html .gitignore
g "$OUT/taken" add .brand/colors.md .petalsrc
g "$D" add index.html rules.html .gitignore .petalsrc
for repo in new taken behind; do g "$OUT/$repo" commit -qm start; done

#!/usr/bin/env bash
# Spec: the Python here has no unused or undefined names and none of the silent
# traps ruff's bugbear rules know (ruff.toml has the list). CI installs ruff;
# on a machine without it, uvx fetches the same version. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
VERSION=$(sed -n 's/.*ruff==\([0-9.]*\).*/\1/p' .github/workflows/ci.yml | sort -u)
if command -v ruff >/dev/null; then ruff=(ruff)
elif command -v uvx >/dev/null; then ruff=(uvx "ruff@$VERSION")
else echo "ruff is not installed: pipx install ruff==$VERSION"; exit 127; fi
out=$("${ruff[@]}" check --no-cache --quiet . 2>&1); rc=$?
is "ruff finds nothing" "$out$([ "$rc" -eq 0 ] || echo " (exit $rc)")" ""
finish

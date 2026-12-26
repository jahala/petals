#!/usr/bin/env bash
# Spec: `petals review <page> [--note <text>]...` writes an index page in the
# brand, serves the project on a free local port from a detached server,
# opens it (not here: --no-open), and prints the stop command; re-running adds
# to the same index; `petals review --stop` ends the server and hands the
# review folder to trash, leaving nothing behind. Prints TAP.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d)
R="$P/proj"; mkdir -p "$R/drafts" "$P/fakebin"
printf '#!/bin/sh\nfor a in "$@"; do mv "$a" "%s/.t-$(basename "$a")"; done\n' "$P" > "$P/fakebin/trash"; chmod +x "$P/fakebin/trash"
export PATH="$P/fakebin:$PATH"
cleanup() { for d in "$R" "$P/bare"; do (cd "$d" 2>/dev/null && "$PETALS" review --stop >/dev/null 2>&1); done; rm -rf "$P"; }
trap cleanup EXIT
git -C "$R" init -q -b main
cp -R test/fixtures/brand-plotplot-v1.9.0/.brand "$R/.brand"
printf 'brand:\n  version: v1.9.0\n' > "$R/.petalsrc"
printf '<!doctype html><title>bed</title><h1>The bed page</h1>\n' > "$R/drafts/bed.html"
printf '<!doctype html><title>two</title><h1>Second</h1>\n' > "$R/drafts/two.html"
out=$(cd "$R" && "$PETALS" review drafts/bed.html --note "the new heading face" --no-open 2>&1); rc=$?
[ "$rc" -eq 0 ]; ok "review starts" "$out"
url=$(echo "$out" | grep -oE 'http://127\.0\.0\.1:[0-9]+/[^ ]*' | head -1)
t "it prints the index URL on 127.0.0.1" '^http://127\.0\.0\.1:[0-9]+/' "$url"
t "it prints the stop command" 'petals review --stop' "$out"
index=$(curl -fsS "$url" 2>/dev/null)
t "the index links the page" 'href="[^"]*drafts/bed\.html"' "$index"
t "the index says what to look for" 'the new heading face' "$index"
page=$(curl -fsS "${url%/.petals-review/*}/drafts/bed.html" 2>/dev/null)
t "the page itself is served" 'The bed page' "$page"
grep -qx '.petals-review/' "$R/.git/info/exclude"; ok "the review folder stays out of commits"
(cd "$R" && "$PETALS" review drafts/two.html --no-open >/dev/null 2>&1)
index=$(curl -fsS "$url" 2>/dev/null)
t "re-running adds to the same index on the same server" 'drafts/two\.html' "$index"
t "re-running keeps the first page" 'drafts/bed\.html' "$index"
# a browser asks for every picture at once, and a busy machine answers late:
# hold the server still, knock forty times, let it go, and count the answers
got=$(python3 -I - "$R/.petals-review/state.json" <<'PY'
import json, os, signal, socket, sys
state = json.load(open(sys.argv[1]))
os.kill(state["pid"], signal.SIGSTOP)
try:
    calls = [socket.socket() for _ in range(40)]
    for s in calls:
        s.setblocking(False)
        s.connect_ex(("127.0.0.1", state["port"]))
finally:
    os.kill(state["pid"], signal.SIGCONT)
answered = 0
for s in calls:
    s.settimeout(60)  # catches a hang only
    try:
        s.sendall(b"GET /drafts/bed.html HTTP/1.0\r\n\r\n")
        answered += s.recv(64).startswith(b"HTTP/1.0 200")
    except OSError:
        pass
    s.close()
print(answered)
PY
)
is "forty requests at once are all answered" "$got" 40

# a project without a brand has pages to choose between too
N="$P/bare"; mkdir -p "$N/designs/one"; git -C "$N" init -q -b main
printf '<!doctype html><title>one</title><h1>One</h1>\n' > "$N/designs/one/index.html"
out=$(cd "$N" && "$PETALS" review designs/one/index.html --note "the first" --no-open 2>&1); is "a project with no brand can show pages" "$?" 0
bare=$(curl -fsS "$(printf '%s' "$out" | grep -oE 'http://127\.0\.0\.1:[0-9]+/[^ ]*' | head -1)" 2>/dev/null)
t "its index links the page" 'designs/one/index\.html' "$bare"
absent "and asks for no brand" '\.brand|var\(' "$bare"
(cd "$N/designs" && "$PETALS" review --stop >/dev/null 2>&1); [ ! -e "$N/.petals-review" ]; ok "and it is stopped from anywhere inside"
out=$("$PETALS" check "$R/.petals-review/index.html" --brand "$R/.brand" --product - 2>&1)
t "the index page passes petals check against the brand" '^Result: PASS' "$out"
# the index loads the brand's own fonts, so its heading and body faces are the brand's
idx=$(cat "$R/.petals-review/index.html")
t "the index loads the brand's fonts the way typography.md says to" 'fonts.googleapis.com/css2\?family=Protest\+Riot' "$idx"
if echo "$out" | grep -q 'never loads it'; then echo "not ok - the index loads every family typography.md names"; echo "$out" | grep 'never loads' | sed 's/^/# /'; fails=$((fails+1)); else pass "the index loads every family typography.md names"; fi
(cd "$R" && "$PETALS" review --stop >/dev/null 2>&1)
curl -fsS "$url" >/dev/null 2>&1 && { fail "--stop ends the server"; } || pass "--stop ends the server"
[ ! -e "$R/.petals-review" ]; ok "--stop leaves no review folder behind"
# in a git worktree .git is a file; a first review there must still keep its folder out of commits
R2="$P/proj2"; mkdir -p "$R2"; cp -R "$R/.brand" "$R/.petalsrc" "$R/drafts" "$R2/"
git -C "$R2" init -q -b main && git -C "$R2" add -A && git -C "$R2" -c user.name=t -c user.email=t@t commit -qm base
git -C "$R2" worktree add -q "$P/wt" -b wt
[ -f "$P/wt/.git" ]; ok "the worktree probe is a worktree"
(cd "$P/wt" && "$PETALS" review drafts/bed.html --no-open >/dev/null 2>&1)
wtstatus=$(git -C "$P/wt" status --porcelain 2>&1)
(cd "$P/wt" && "$PETALS" review --stop >/dev/null 2>&1)
case "$wtstatus" in *petals-review*) echo "not ok - in a worktree the review folder stays out of commits"; echo "# $wtstatus"; fails=$((fails+1)) ;; *) pass "in a worktree the review folder stays out of commits" ;; esac
finish

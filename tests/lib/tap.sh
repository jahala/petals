# shellcheck shell=bash
# What every spec shares. Source it after the cd to the repository's root:
#   . tests/lib/tap.sh
#
#   ok <name> [detail]              passes when the command before it did
#   holds <name> <command...>       passes when the command does
#   is <name> <got> <wanted>        passes when the two are the same text
#   t <name> <pattern> <report>     passes when a line matches
#   n <name> <pattern> <report>     passes when none does, in a report from a
#                                   check that finished; a crashed one fails
#   absent <name> <pattern> <text>  the same for any other text, which must not be empty
#   finish                          the last line of every spec
PETALS=$PWD/petals/bin/petals
fails=0

pass() { echo "ok - $1"; }
fail() { echo "not ok - $1${2:+: $2}"; fails=$((fails+1)); }

ok() { local said=$?; if [ "$said" -eq 0 ]; then pass "$1"; else fail "$1" "${2:-}"; fi; }
holds() { local name=$1; shift; if "$@"; then pass "$name"; else fail "$name" "failed: $*"; fi; }
is() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "wanted $3, got $2"; fi; }
t() { if grep -qE -e "$2" <<< "$3"; then pass "$1"; else fail "$1" "wanted /$2/"; fi; }
absent() {
  if [ -z "$3" ]; then fail "$1" "there was nothing to search"
  elif grep -qE -e "$2" <<< "$3"; then fail "$1" "did not want /$2/"
  else pass "$1"; fi
}
n() { if grep -qE -e '^Result: |"\$schema":' <<< "$3"; then absent "$@"; else fail "$1" "the check did not finish"; fi; }
finish() { echo; echo "$fails failure(s)"; [ "$fails" -eq 0 ]; exit; }

# replace a text in a file; the text must be there
subst() { python3 -I -c 'import sys; p, a, b = sys.argv[1:]; s = open(p, encoding="utf-8").read(); assert a in s, a; open(p, "w", encoding="utf-8").write(s.replace(a, b))' "$1" "$2" "$3"; }

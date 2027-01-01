#!/usr/bin/env bash
# Spec: what petals cannot read is never a pass (issue #155). Text is UTF-8;
# the bytes decide, not the file's name. Prints TAP. Run from the repo root.
cd "$(dirname "$0")/.." || exit 1
. tests/lib/tap.sh
P=$(mktemp -d); trap 'rm -rf "$P"' EXIT
R="$P/project"; mkdir -p "$R"
cp -R test/fixtures/brand-plotplot-v2.0.0/.brand "$R/.brand"
printf 'brand:\n  product: petals\n' > "$R/.petalsrc"
python3 -I - "$R" <<'PY'
import os, random, struct, sys, zlib
at = sys.argv[1]
def put(name, data):
    with open(os.path.join(at, name), "wb") as f:
        f.write(data)
def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 64, 64, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress((b"\0" + b"\xff\0\xff" * 64) * 64)) + chunk(b"IEND", b"")
put("picture.png", png)
put("picture.css", png)
put("clip.mp4", random.Random(155).randbytes(4000) if hasattr(random.Random, "randbytes") else bytes(random.Random(155).getrandbits(8) for _ in range(4000)))
put("wide.css", ".a{color:#ff00ff}\n".encode("utf-16"))
put("wide-unmarked.css", ".a{color:#ff00ff}\n".encode("utf-16-le"))
put("latin.css", ".a::before{content:\"bl\u00e5b\u00e6r\"}\n".encode("latin-1"))
put("marked.css", ".a{color:#ff00ff}\n".encode("utf-8-sig"))
put("words.txt", "Supercharge your bl\u00e5b\u00e6r.\n".encode())
PY

for file in picture.png picture.css clip.mp4 wide.css wide-unmarked.css latin.css; do
  out=$(cd "$R" && "$PETALS" check "$file" 2>&1); is "$file gives exit 3" "$?" 3
  absent "$file gets no PASS" 'PASS' "$out"
  t "$file is named as no text petals can read" "$file is not UTF-8 text" "$out"
done
t "the message says what petals checks" 'the source of a picture' "$out"
out=$(cd "$R" && "$PETALS" check words.txt 2>&1); is "a text file is still judged" "$?" 1
t "and gets its voice check" 'ERROR \[voice\]' "$out"
out=$(cd "$R" && "$PETALS" check marked.css 2>&1); is "so is one that starts with a byte order mark" "$?" 1

# a command that writes a file back leaves one it cannot read alone
before=$(shasum "$R/latin.css")
(cd "$R" && "$PETALS" fix-typography latin.css) >/dev/null 2>&1; is "fix-typography refuses it" "$?" 3
is "and does not touch it" "$(shasum "$R/latin.css")" "$before"

# a brand petals cannot read judges nothing
cp -R "$R/.brand" "$P/brand"
printf '\n| bl\345b\346r | vague | berry |\n' >> "$P/brand/voice.md"
out=$(cd "$R" && "$PETALS" check words.txt --brand "$P/brand" 2>&1); is "a brand file that is not UTF-8 gives exit 3" "$?" 3
t "and is named" 'voice\.md is not UTF-8 text' "$out"
mkdir -p "$P/source"; mv "$P/brand" "$P/source/.brand"
out=$("$PETALS" fetch "$P/source" --target "$P/fetched" 2>&1); is "such a brand is not fetched" "$?" 1
[ ! -e "$P/fetched/colors.md" ]; ok "and nothing of it is copied"

# the gate and the commit hook
g() { git -C "$R" -c user.name=t -c user.email=t@t "$@"; }
g init -q -b main; g add .brand .petalsrc; g commit -qm base
mkdir "$P/away"; mv "$R"/*.css "$R"/*.png "$R/clip.mp4" "$R/words.txt" "$P/away/"
cp "$P/away/clip.mp4" "$R/video.ts"; cp "$P/away/picture.png" "$R/picture.png"
out=$(cd "$R" && "$PETALS" gate --format text 2>&1); is "the gate skips a clip and a picture: they are no UI files" "$?" 0
cp "$P/away/latin.css" "$R/latin.css"
out=$(cd "$R" && "$PETALS" gate --format text 2>&1); is "the gate does not pass a stylesheet it cannot read" "$?" 3
t "and names it" 'latin\.css is not UTF-8 text' "$out"
g add latin.css
out=$(cd "$R" && "$PETALS" guard pre-commit 2>&1); is "nor does the commit hook" "$?" 3
t "which names it too" 'latin\.css is not UTF-8 text' "$out"
mv "$R/latin.css" "$P/away/"; g add latin.css
printf 'const CSS = `.a{color:#ff00ff} /* bl\345 */`;\n' > "$R/sheet.ts"
out=$(cd "$R" && "$PETALS" gate --format text 2>&1); is "a program file with a stylesheet counts as one" "$?" 3
mv "$R/sheet.ts" "$P/away/"
printf '\nbl\345b\346r\n' >> "$R/.brand/voice.md"; g add .brand; g commit -qm brand
out=$(cd "$R" && "$PETALS" gate --format text 2>&1); is "nor does the gate judge by a brand it cannot read" "$?" 3
t "and it names the brand's file" 'voice\.md at HEAD is not UTF-8 text' "$out"
finish

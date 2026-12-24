"""The guides an agent follows name only commands and files that exist."""
import os
import re
import unittest

from petals import cli

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
KNOWN = {name for name, _, _ in cli.COMMANDS}


def guides():
    for at, _, names in os.walk(os.path.join(ROOT, "petals")):
        yield from (os.path.join(at, n) for n in names if n.endswith(".md"))
    yield from (os.path.join(ROOT, n) for n in ("README.md", "AGENTS.md", "docs/architecture.md", "docs/engineering.md"))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


class Guides(unittest.TestCase):
    def test_every_command_exists(self):
        wrong = []
        for path in guides():
            text = read(path)
            code = re.findall(r"`([^`\n]+)`", text) + [line for body in re.findall(r"```\w*\n(.*?)```", text, re.S) for line in body.split("\n")]
            for piece in code:
                m = re.match(r"\s*(?:\$ |- run: )?(?:\S*bin/)?petals\"? ([a-z][a-z-]*)", piece)
                if m and m.group(1) not in KNOWN:
                    wrong.append("%s: %s" % (os.path.relpath(path, ROOT), piece.strip()))
        self.assertEqual(wrong, [])

    def test_every_script_and_file_exists(self):
        wrong = []
        for path in guides():
            for name in re.findall(r"`(?:bash |python3 )?((?:petals|scripts|tests|docs|references|templates)/[\w./-]+\.\w+)[^`\n]*`", read(path)):
                homes = (os.path.join(ROOT, name), os.path.join(ROOT, "petals", name))
                if not any(map(os.path.exists, homes)):
                    wrong.append("%s: %s" % (os.path.relpath(path, ROOT), name))
        self.assertEqual(wrong, [])


if __name__ == "__main__":
    unittest.main()

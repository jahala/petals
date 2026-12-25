"""The package's shape: which module may import which. docs/architecture.md
draws the same layers; this test is what holds them."""
import ast
import os
import unittest

import petals

HERE = os.path.dirname(petals.__file__)

# From the ground up. A module imports from layers below its own, never from
# its own layer or above.
LAYERS = (
    ("colour", "markdown", "files", "git", "drawing", "outlines"),
    ("css",),
    ("cssvalues", "utilities", "templates"),
    ("brand", "page", "findings"),
    ("themes", "tokens", "project", "logo", "fonts"),
    ("rules",),
    ("check", "marks", "new_brand", "overrides", "fetch", "vendor", "skill_lint", "fix_typography", "report", "accents", "spread", "controls"),
    ("gate", "drift", "review", "brand_writer"),
    ("specimen",),
    ("cli",),
)
# Modules that read or write files, run programs or open sockets. Everything
# else turns values into values.
EFFECTS = {"brand", "files", "git", "project", "marks", "review", "fetch", "vendor", "skill_lint", "gate", "fonts", "cli"}
IO_MODULES = {"os", "filecmp", "subprocess", "shutil", "socket", "tempfile", "tarfile", "webbrowser", "signal", "urllib"}


def modules():
    for at, _, names in os.walk(HERE):
        for name in sorted(names):
            if name.endswith(".py") and name != "__init__.py":
                path = os.path.join(at, name)
                inside = os.path.relpath(path, HERE)[:-3].replace(os.sep, ".")
                with open(path, encoding="utf-8") as f:
                    yield inside, ast.parse(f.read())


def imports(tree, inside):
    """(petals modules, outside modules) a file imports, at any depth in it."""
    own, outside = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            outside.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            if not node.level:
                outside.add(node.module.split(".")[0])
            elif node.module:
                own.add(node.module.split(".")[0])
            else:
                own.update(a.name for a in node.names if not a.name.startswith("_"))
    return {m for m in own if m != inside.split(".")[-1] or "." in inside}, outside


class Layers(unittest.TestCase):
    level = {name: i for i, layer in enumerate(LAYERS) for name in layer}

    def test_every_module_has_a_layer(self):
        for inside, _ in modules():
            self.assertIn(inside.split(".")[0], self.level, "place %s in LAYERS and in docs/architecture.md" % inside)

    def test_imports_point_down(self):
        for inside, tree in modules():
            home = inside.split(".")[0]
            for name in imports(tree, inside)[0]:
                if home == "rules" and name in ("Subject",):
                    continue
                self.assertLess(self.level[name], self.level[home], "%s imports %s, which is not below it" % (inside, name))

    def test_only_the_edge_touches_the_machine(self):
        for inside, tree in modules():
            home = inside.split(".")[0]
            if home not in EFFECTS:
                self.assertFalse(imports(tree, inside)[1] & IO_MODULES, "%s is meant to compute only" % inside)

    def test_a_name_is_given_once(self):
        """A second definition silently replaces the first for every reader."""
        for inside, tree in modules():
            for scope in [tree] + [n for n in tree.body if isinstance(n, ast.ClassDef)]:
                names = [t.id for n in scope.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)]
                names += [n.name for n in scope.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
                self.assertEqual({x for x in names if names.count(x) > 1}, set(), inside)

    def test_nothing_outside_the_standard_library(self):
        known = {"argparse", "ast", "base64", "bisect", "collections", "filecmp", "fnmatch", "functools", "hashlib", "html", "io", "itertools", "json", "math", "os", "re", "struct", "urllib", "xml",
                 "shutil", "signal", "socket", "subprocess", "sys", "tarfile", "tempfile", "time", "unicodedata", "webbrowser"}
        for inside, tree in modules():
            self.assertLessEqual(imports(tree, inside)[1], known, inside)

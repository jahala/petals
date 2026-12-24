"""The larch brand from test/fixtures/brand-template, in memory, for the tests
here: brand() changes its files, judge() runs the check on a page by it."""
import os

from petals import check
from petals.brand import Brand, read_folder

FILES = read_folder(os.path.join(os.path.dirname(__file__), "../../test/fixtures/brand-template/.brand"))


def brand(edits=(), files=(), product=""):
    """edits: (file, old, new), each old text present. files: {name: text} added."""
    out = dict(FILES)
    for name, old, new in edits:
        assert old in out[name], "%s does not hold %r" % (name, old)
        out[name] = out[name].replace(old, new)
    out.update(files)
    return Brand(out, product)


def judge(name, text, by=None, **more):
    """The findings, as "level rule line", in order."""
    return ["%s %s %d" % (f.level, f.rule, f.line) for f in findings(name, text, by, **more)]


def findings(name, text, by=None, **more):
    return check.judge(name, text, by or brand(), **more)[0]

"""Which project a file belongs to."""
import os
import tempfile
import unittest

from petals import project


class Root(unittest.TestCase):
    def test_a_repository_never_takes_the_brand_around_it(self):  # 152
        with tempfile.TemporaryDirectory() as top:
            top = os.path.realpath(top)
            for path in ("outer/.git", "outer/.brand", "outer/app/src", "outer/kept/inner/.git", "outer/kept/inner/src", "outer/kept/own/.git", "outer/kept/own/.brand"):
                os.makedirs(os.path.join(top, path))
            os.makedirs(os.path.join(top, "outer/kept/tree/src"))
            with open(os.path.join(top, "outer/kept/tree/.git"), "w") as f:  # a worktree has a file there
                f.write("gitdir: elsewhere\n")
            for start, root in (("outer/app/src", "outer"), ("outer/kept", "outer"), ("outer/kept/own", "outer/kept/own"), ("outer/kept/inner/src", None), ("outer/kept/tree/src", None)):
                self.assertEqual(project.find_root(os.path.join(top, start)), root and os.path.join(top, root), start)


if __name__ == "__main__":
    unittest.main()

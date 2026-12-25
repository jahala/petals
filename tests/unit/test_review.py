"""The review server ends by itself. Each case runs the real one."""
import os
import shutil
import tempfile
import time
import unittest
import urllib.request
import warnings

from petals import review


class Server(unittest.TestCase):  # 129
    def setUp(self):
        warnings.simplefilter("ignore", ResourceWarning)  # the server outlives its Popen on purpose
        self.root = os.path.realpath(tempfile.mkdtemp())
        self.idle, self.states = review.IDLE, []

    def tearDown(self):
        review.IDLE = self.idle
        for state in self.states:
            if review._alive(state):
                os.kill(state["pid"], 15)
        shutil.rmtree(self.root, ignore_errors=True)

    def show(self):
        url = review.show(self.root, "x", {"index.html": "<p>here</p>"})
        self.states.append(review._load(os.path.join(self.root, review.FOLDER)))
        return url, self.states[-1]

    def ends(self, state):
        for _ in range(600):  # a limit that only catches a hang
            if not review._alive(state):
                return True
            time.sleep(0.1)
        return False

    def test_it_ends_when_nobody_has_asked_for_a_page(self):
        review.IDLE = 0.5
        _, first = self.show()
        self.assertTrue(self.ends(first))
        review.IDLE = self.idle
        url, second = self.show()  # and opening the review again starts a new one
        self.assertNotEqual(first["pid"], second["pid"])
        with urllib.request.urlopen(url) as page:
            self.assertEqual(page.read(), b"<p>here</p>")

    def test_it_ends_when_its_folder_is_gone(self):
        review.LOOK = 0.2
        _, state = self.show()
        shutil.rmtree(self.root)
        self.assertTrue(self.ends(state))


if __name__ == "__main__":
    unittest.main()

"""Where a brand's address leads, and what a failed fetch says."""
import unittest

from petals import fetch


class Address(unittest.TestCase):
    def test_a_bare_host_is_https(self):
        self.assertEqual(fetch.address("github.com/company/brand"), "https://github.com/company/brand")

    def test_a_full_address_stays(self):
        for source in ("https://github.com/company/brand.git", "git@github.com:company/brand.git", "ssh://git@host/brand", "file:///srv/brand", "/srv/brand", "../brand"):
            self.assertEqual(fetch.address(source), source)


class Unreachable(unittest.TestCase):
    def test_it_says_what_git_said_first(self):
        said = "fatal: '/x' does not appear to be a git repository\nfatal: Could not read from remote repository.\n\nPlease make sure you have the correct access rights\nand the repository exists."
        why = fetch._unreachable("/x", said)
        self.assertEqual(str(why), "cannot reach /x: '/x' does not appear to be a git repository")


if __name__ == "__main__":
    unittest.main()

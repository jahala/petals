"""Setting a word as outlines. The widths are HarfBuzz's own, measured once on
the two fixture fonts (test/fixtures/logo/SOURCES.md)."""
import os
import unittest

from petals import outlines

FONTS = os.path.join(os.path.dirname(__file__), "..", "..", "test", "fixtures", "logo")


def font(name):
    with open(os.path.join(FONTS, name), "rb") as f:
        return f.read()


class Words(unittest.TestCase):
    def test_a_word_is_as_wide_as_a_browser_sets_it(self):
        for name, text, width, height in (("heading.ttf", "Fernway", 4311, 977.9), ("heading.ttf", "AVfjell", 3323, 1014),
                                          ("old-kerning.ttf", "AVfjell", 3313, 1014), ("old-kerning.ttf", "Fernway", 4473, 977.9)):
            word = outlines.word(font(name), text)
            self.assertAlmostEqual(word.width, width, delta=0.2, msg="%s in %s" % (text, name))
            self.assertAlmostEqual(word.height, height, delta=0.2)

    def test_a_missing_letter_is_named(self):
        with self.assertRaisesRegex(outlines.CannotSet, "no letter ø"):
            outlines.word(font("heading.ttf"), "Fernwayø")

    def test_a_file_that_is_no_font_is_refused(self):
        with self.assertRaises(outlines.CannotSet):
            outlines.word(b"wOF2" + bytes(64), "a")

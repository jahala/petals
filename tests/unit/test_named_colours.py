"""A colour written as a word is a colour, only where CSS takes one."""
import unittest

from larch import brand
from petals import colour
from test_rules import css, judge


class Named(unittest.TestCase):
    def test_a_word_is_its_hex(self):
        self.assertEqual((colour.parse("RebeccaPurple").hex, colour.parse("red").hex), ("#663399", "#FF0000"))

    def test_a_named_colour_off_the_palette(self):
        for rule in ("color:red", "background:red", "border:1px solid red", "border-left-color:red", "--mine:red",
                     "background-image:linear-gradient(red, var(--larch-bg))", "fill:red"):
            self.assertIn("error color/off-palette 1", css(".a{%s}" % rule), rule)

    def test_in_markup_and_script(self):
        self.assertIn("error color/off-palette 1", judge("p.html", '<svg><path fill="red"/></svg>'))
        self.assertIn("error color/off-palette 1", judge("p.jsx", 'const a = <p style={{ color: "red" }}>x</p>;'))

    def test_a_word_elsewhere_is_not_a_colour(self):
        for rule in ("font-family:Tan,serif", "animation:red 1s", "grid-area:red", "background:url(red.png)", "color:var(--red)",
                     "transition:color 1s", "color:currentcolor", "background:transparent", "content:'red'"):
            self.assertNotIn("error color/off-palette 1", css(".a{%s}" % rule), rule)
        self.assertEqual(judge("p.html", "<p title='red' class='red'>red</p>"), [])

    def test_a_word_for_a_palette_colour_passes(self):
        by = brand([("colors.md", "| Accent | #C98A1B |", "| Card | #FFFFFF |\n| Accent | #C98A1B |")])
        self.assertEqual(css(".a{border-color:white}", by=by), [])


if __name__ == "__main__":
    unittest.main()

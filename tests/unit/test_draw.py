"""The chance a new brand starts from: every kind of ground and surface can come
up, nothing is favoured, and the draw names no colour (D-18). "Nearly black" and
"nearly white" say how light it is."""
import random
import unittest
from collections import Counter

from petals import colour, draw

DRAWS = [draw.draw(random.Random(n)) for n in range(4000)]


class Draw(unittest.TestCase):
    def test_a_draw_is_whole(self):
        for d in DRAWS[:200]:
            self.assertEqual(len(d.grounds), 3)
            self.assertEqual(len({g.light for g in d.grounds}), 3)
            self.assertEqual(len(set(d.letters)), 3)
            self.assertEqual(len(set(d.surfaces)), 2)

    def test_nothing_is_favoured(self):
        first = Counter(d.grounds[0].light for d in DRAWS)
        self.assertEqual(set(first), set(draw.LIGHT))
        for light, n in first.items():
            self.assertAlmostEqual(n / len(DRAWS), 1 / len(draw.LIGHT), delta=0.03, msg=light)
        sixths = Counter(d.grounds[0].hue // 60 for d in DRAWS)
        self.assertEqual(set(sixths), set(range(6)))
        for part, n in sixths.items():
            self.assertAlmostEqual(n / len(DRAWS), 1 / 6, delta=0.03, msg=part)
        kinds = Counter(s for d in DRAWS for s in d.surfaces)
        for kind in draw.SURFACES:
            self.assertAlmostEqual(kinds[kind] / len(DRAWS), 2 / len(draw.SURFACES), delta=0.04, msg=kind)

    def test_the_same_chance_gives_the_same_words(self):
        self.assertEqual(draw.text(draw.draw(random.Random(7))), draw.text(draw.draw(random.Random(7))))

    def test_it_names_no_colour(self):
        said = " ".join(draw.text(d) for d in DRAWS[:500]).lower()
        self.assertNotRegex(said, r"#[0-9a-f]{3,8}\b")
        self.assertEqual(sorted(set(said.replace(",", " ").split()) & (set(colour.NAMED) - {"black", "white"})), [])


if __name__ == "__main__":
    unittest.main()

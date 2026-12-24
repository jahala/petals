"""Product accents: the pairs that may look alike, and the colours still free."""
import unittest

from larch import brand

from petals import accents, colour

ROW = "| nara | #7A4E8C | #B58CC6 | paper |"


def family(*rows):
    return brand([("colors.md", ROW, "\n".join(rows))])


class Alike(unittest.TestCase):
    def test_a_pair_the_owner_called_close(self):
        (pair,) = accents.alike(family("| one | #E95AB4 | #7A4E8C | ink |", "| two | #B1257C | #46DBCD | ink |"))
        self.assertEqual((pair.products, pair.theme), (("one", "two"), "light"))
        self.assertIn("one and two (light)", accents.text(family("| one | #E95AB4 | | ink |", "| two | #B1257C | | ink |")))

    def test_the_night_values_count_too(self):
        found = accents.alike(family("| one | #185ACD | #E95AB4 | ink |", "| two | #94208F | #B1257C | ink |"))
        self.assertEqual([p.theme for p in found if p.products == ("one", "two")], ["night"])

    def test_a_shared_accent_is_no_mistake(self):
        self.assertEqual(accents.alike(family("| one | #E95AB4 | | ink |", "| two | #E95AB4 | | ink |")), [])


class Free(unittest.TestCase):
    def test_each_is_a_colour_of_its_own(self):
        by = family(ROW)
        found = accents.free(by)
        self.assertGreater(len(found), 4)
        for i, one in enumerate(found):
            self.assertGreaterEqual(one.ratio, colour.READING)
            for a in by.accents:
                self.assertGreaterEqual(round(colour.apart(one.hex, a.light), 6), round(one.apart, 6))
            for other in found[i + 1:]:
                self.assertGreaterEqual(colour.apart(one.hex, other.hex), colour.ALIKE)

    def test_only_the_hues_asked_for(self):
        for one in accents.free(family(ROW), range(215, 246, 5)):
            blue = colour.rgb(one.hex)
            self.assertEqual(max(blue), blue[2], one)

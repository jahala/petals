"""Colour maths, held to references written out here rather than to itself."""
import itertools
import math
import random
import unittest
from fractions import Fraction

from petals import colour


def reference_oklch(L, C, h):
    """CSS Color 4's own route, OKLab to LMS to XYZ to linear sRGB, which shares
    no matrix with colour.py. The gamma-encoded channels, 0 to 255, unrounded."""
    a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    lms = [(L + 0.3963377773761749 * a + 0.2158037573099136 * b) ** 3,
           (L - 0.1055613458156586 * a - 0.0638541728258133 * b) ** 3,
           (L - 0.0894841775298119 * a - 1.2914855480194092 * b) ** 3]
    xyz = [sum(m * v for m, v in zip(row, lms)) for row in (
        (1.2268798758459243, -0.5578149944602171, 0.2813910456659647),
        (-0.0405757452148008, 1.1122868032803170, -0.0717110580655164),
        (-0.0763729366746601, -0.4214933324022432, 1.5869240198367816))]
    linear = [sum(m * v for m, v in zip(row, xyz)) for row in (
        (12831 / 3959, -329 / 214, -1974 / 3959),
        (-851781 / 878810, 1648619 / 878810, 36519 / 878810),
        (705 / 12673, -2585 / 12673, 705 / 667))]
    return [255 * (12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055) for c in linear]


class Oklch(unittest.TestCase):
    def test_a_sweep_agrees_with_the_css_route(self):
        rnd = random.Random(42)
        cases = [(i / 10, c, h) for i in range(11) for c in (0, 0.02, 0.05, 0.08, 0.12, 0.16, 0.2, 0.25, 0.3, 0.37) for h in range(0, 360, 15)]
        cases += [(round(rnd.random(), 4), round(rnd.random() * 0.37, 4), round(rnd.random() * 360, 2)) for _ in range(2000)]
        inside = 0
        for L, C, h in cases:
            want = reference_oklch(L, C, h)
            got = colour.parse("oklch(%s %s %s)" % (L, C, h)).hex
            if got is None:
                self.assertTrue(min(want) < 0.01 or max(want) > 254.99, (L, C, h, want))
                continue
            inside += 1
            for channel, value in zip(colour.rgb(got), want):
                self.assertLess(abs(channel - value), 0.51, (L, C, h, got, want))
        self.assertGreater(inside, 1000)

    def test_fit_says_when_chroma_is_lost(self):
        vivid = colour.fit(0.48, 0.30, 204)
        self.assertTrue(vivid.clipped)
        self.assertAlmostEqual(vivid.chroma, colour.max_chroma(0.48, 204), places=3)
        self.assertFalse(colour.fit(0.48, 0.05, 204).clipped)


class Apart(unittest.TestCase):
    """The owner's verdicts of 2026-11-11: docs/research/telling-colours-apart.md."""
    CLOSE = ("#FA9074 #FA88AD", "#FA9074 #EB9F2C", "#B7376B #BC3D17", "#C799F6 #FAB2F2", "#E95AB4 #B1257C", "#3FC7CB #319ECD", "#541026 #793620", "#5C136F #541026")
    ACCEPTED = ("#185ACD", "#309BC8", "#F56F8C", "#46DBCD", "#B8A6F6", "#94208F")

    def test_the_published_values(self):
        """J, M and h from colorjs.io's own tests (test/conversions.js, CAM16 JMh)."""
        for name, h, j, m, hue in (("white", "#FFFFFF", 100.0, 2.236898, 209.5333), ("red", "#FF0000", 46.0257, 81.25425, 27.39326),
                                   ("lime", "#00FF00", 79.10135, 78.21552, 142.2234), ("blue", "#0000FF", 25.06626, 62.44153, 282.7545),
                                   ("cyan", "#00FFFF", 85.06114, 42.65358, 196.5924), ("magenta", "#FF00FF", 54.86332, 77.19869, 334.5684),
                                   ("yellow", "#FFFF00", 94.68236, 54.50008, 111.1473), ("black", "#000000", 0.0, 0.0, 0.0)):
            size, angle = math.log(1 + 0.0228 * m) / 0.0228, math.radians(hue)
            for got, want in zip(colour.cam16_ucs(h), (1.7 * j / (1 + 0.007 * j), size * math.cos(angle), size * math.sin(angle))):
                self.assertAlmostEqual(got, want, delta=0.02, msg=name)

    def test_the_owners_verdicts(self):
        for pair in self.CLOSE:
            self.assertLess(colour.apart(*pair.split()), colour.ALIKE, pair)
        for a, b in itertools.combinations(self.ACCEPTED, 2):
            self.assertGreater(colour.apart(a, b), colour.ALIKE, (a, b))


class Hsl(unittest.TestCase):
    def test_a_sweep_agrees_with_exact_arithmetic(self):
        rnd = random.Random(42)
        cases = [(h, s, l) for h in range(0, 360, 30) for s in range(0, 101, 20) for l in range(0, 101, 10)]
        cases += [(round(rnd.random() * 360, 2), round(rnd.random() * 100, 2), round(rnd.random() * 100, 2)) for _ in range(300)]
        for h, s, l in cases:
            fh, fs, fl = Fraction(str(h)) % 360, Fraction(str(s)) / 100, Fraction(str(l)) / 100
            a = fs * min(fl, 1 - fl)
            exact = [fl - a * max(-1, min((n + fh / 30) % 12 - 3, 9 - (n + fh / 30) % 12, 1)) for n in (0, 8, 4)]
            want = "#%02X%02X%02X" % tuple(math.floor(c * 255 + Fraction(1, 2)) for c in exact)
            self.assertEqual(colour.parse("hsl(%s %s%% %s%%)" % (h, s, l)).hex, want, (h, s, l))


class Contrast(unittest.TestCase):
    def test_known_ratios(self):
        self.assertAlmostEqual(colour.contrast("#000000", "#FFFFFF"), 21, places=6)
        self.assertAlmostEqual(colour.contrast("#767676", "#FFFFFF"), 4.54, places=2)

    def test_a_translucent_text_shows_its_background(self):
        self.assertEqual(colour.blend("#000000", 0.5, "#FFFFFF"), "#808080")

    def test_a_tie_goes_to_the_first_listed(self):
        self.assertEqual(colour.nearest("#808080", ["#808080", "#808080"]), ["#808080"])
        self.assertEqual(colour.nearest("#000001", ["#000002", "#000000"])[0], "#000002")

    def test_the_nearest_is_the_one_that_looks_nearest(self):  # 128: by RGB distance a dark red was a brown
        self.assertEqual(colour.nearest("#8A2A20", ["#7A4A1E", "#B04D55"]), ["#B04D55", "#7A4A1E"])
        self.assertEqual(colour.nearest("#2F6B50", ["#2F6B4F", "#3F7D4E"]), ["#2F6B4F"])
        self.assertEqual(colour.nearest("#2F6B50", []), [])


class Notations(unittest.TestCase):
    def test_every_form_of_one_colour(self):
        for text in ("#2F6B4F", "#2f6b4f", "rgb(47 107 79)", "rgb(47, 107, 79)", "rgba(47,107,79,1)", "#2F6B4FFF"):
            self.assertEqual(colour.parse(text), colour.Colour("#2F6B4F", 1.0), text)

    def test_what_the_source_does_not_settle_is_no_colour(self):
        for text in ("rgb(var(--r) 0 0)", "oklch(calc(0.5 + 0.1) 0.1 30)", "oklch(from var(--b) l c h)", "red-ish", "#12", ""):
            self.assertIsNone(colour.parse(text), text)

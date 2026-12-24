"""Measuring a mark: shapes whose true width is known, and the ways of writing
one path."""
import unittest

from petals import drawing


def svg(body, grid=32):
    return drawing.read('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d">%s</svg>' % (grid, grid, body))


def longest(body, gap=False):
    """How far, in pixels at 16, the longest thin line or gap runs. A pixel is 2 units."""
    return max((t.length for t in drawing.thin(svg(body), 16) if (t.colour == "") == gap), default=0)


STROKE = 'fill="none" stroke="#000000" stroke-width="%s"'
LINES = ('<path d="M6 16h20" %s/>', '<path d="M6 16.13h20" %s/>', '<path d="M6 7L26 22" %s/>', '<circle cx="16" cy="16" r="9" %s/>', '<path d="M7 24c0-9 18-7 18-16" %s/>')


class Thin(unittest.TestCase):
    def test_a_line_under_a_pixel_is_thin_all_along(self):
        for line in LINES:
            self.assertGreater(longest(line % (STROKE % 1.6)), 8, line)

    def test_a_line_of_a_pixel_is_not(self):
        for line in LINES:
            for width in (2, 2.2, 3):
                self.assertLess(longest(line % (STROKE % width)), 1.5, (line, width))

    def test_a_gap_answers_to_the_same_measure(self):
        pair = '<rect x="4" y="4" width="10" height="24"/><rect x="%s" y="4" width="10" height="24"/>'
        self.assertGreater(longest(pair % 15.6, gap=True), 8)
        self.assertLess(longest(pair % 16.2, gap=True), 1)

    def test_the_place_is_in_the_drawings_own_units(self):
        found = drawing.thin(svg('<path d="M6 10h20" %s/>' % (STROKE % 1)), 16)[0]
        self.assertAlmostEqual(found.at[0], 16, delta=0.3)
        self.assertAlmostEqual(found.at[1], 10, delta=0.3)


class Paths(unittest.TestCase):
    def same(self, a, b):
        one, two = (drawing.cells(svg(x), 16) for x in (a, b))
        self.assertEqual(one, two)

    def test_ways_to_write_one_shape(self):
        whole = '<path d="M6 6H26V26H6Z"/>'
        for other in ('<rect x="6" y="6" width="20" height="20"/>', '<path d="m6 6h20v20h-20z"/>', '<path d="M6,6 26,6 26,26 6,26"/>', '<polygon points="6,6 26,6 26,26 6,26"/>',
                      '<g transform="translate(6 6) scale(2)"><rect width="10" height="10"/></g>', '<rect x="6" y="6" width="20" height="20" transform="rotate(90 16 16)"/>'):
            self.same(whole, other)

    def test_an_arc_with_its_numbers_run_together(self):
        self.same('<path d="M6 16a10 10 0 0 1 20 0z"/>', '<path d="M6 16a10 10 0 0120 0z"/>')
        self.same('<path d="M6 16a.25.25 0 0 1 .5 0h9z"/>', '<path d="M6 16a0.25 0.25 0 0 1 0.5 0h9z"/>')

    def test_a_hole_shows_what_is_behind(self):
        ring = '<path fill-rule="evenodd" d="M4 4h24v24H4zM10 10h12v12H10z"/>'
        self.assertEqual(drawing.borders(svg(ring), 32), {"#000000": {""}})
        row = drawing.cells(svg(ring), 16)[""][80]
        self.assertTrue(row >> 80 & 1)

    def test_a_shape_to_the_edge_meets_what_is_behind(self):
        self.assertEqual(drawing.borders(svg('<rect width="32" height="32"/>'), 32), {"#000000": {""}})

    def test_nothing_that_moves_the_drawing_is_passed_over(self):
        with self.assertRaisesRegex(drawing.NotClean, "transform"):
            drawing.read('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" transform="scale(2)"><rect width="9" height="9"/></svg>')

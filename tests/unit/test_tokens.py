"""Deriving tokens from the larch brand: one test per way a brand can write a value."""
import unittest

from larch import brand
from petals import colour, tokens
from petals.brand import BrandError


def light(by):
    return {t.name: t.value for t in tokens.derive(by).light}


class Values(unittest.TestCase):
    def test_any_notation_is_a_colour(self):  # 54
        by = brand([("colors.md", "--larch-primary: #2F6B4F;", "--larch-primary: oklch(0.5 0.08 160);"),
                    ("colors.md", "| Primary | #2F6B4F |", "| Primary | oklch(0.5 0.08 160) |")])
        self.assertEqual(colour.parse(light(by)["--larch-primary"]).hex, by.palette[0])
        self.assertEqual(colour.parse("oklch(0.5 0.08 160)").hex, by.palette[0])

    def test_a_colour_outside_srgb_is_named(self):  # 54
        with self.assertRaisesRegex(BrandError, "larch-primary.*sRGB"):
            tokens.derive(brand([("colors.md", "--larch-primary: #2F6B4F;", "--larch-primary: oklch(0.7 0.4 140);")]))

    def test_an_infinite_pill(self):  # 56
        by = brand([("components.md", "| radius-full | 999px", "| radius-full | calc(infinity * 1px)")])
        self.assertEqual(light(by)["--larch-radius-full"], "calc(infinity * 1px)")

    def test_a_type_size_and_its_line(self):  # 55
        got = light(brand())
        self.assertEqual((got["--larch-text-small"], got["--larch-leading-small"]), ("0.875rem", "1.5"))

    def test_a_skipped_row_is_named(self):  # 58
        skipped = tokens.derive(brand([("layout.md", "| 3xs | 4px |", "| 2.5 | 10px | half step |\n| 3xs | 4px |")])).lost
        self.assertTrue(any("2.5" in line for line in skipped), skipped)

    def test_a_name_no_css_can_hold(self):  # 125
        table = "| Breakpoint | Token | What |\n|---|---|---|\n| 640px | small phone | x |\n"
        by = brand(files={"layout.md": "## Breakpoints\n\n" + table, "typography.md": "", "components.md": ""})
        got = tokens.derive(by)
        self.assertNotIn("small", tokens.css_text(by, got))
        self.assertEqual(len(got.lost), 1)
        self.assertRegex(got.lost[0], 'layout.md Breakpoints: "small phone" is no token name')

    def test_a_dark_value_no_block_declares(self):  # 127
        self.assertEqual(tokens.derive(brand()).lost, [])
        md = brand().files["colors.md"]
        line = next(x for x in md.split("\n") if "--larch-accent: #E0A83A" in x)
        by = brand([("colors.md", line + "\n", "")])
        lost = tokens.derive(by).lost
        self.assertEqual(len(lost), 1, lost)
        self.assertRegex(lost[0], "Accent is #E0A83A in the dark theme")
        self.assertIn(lost[0], "\n".join(tokens.differences(by, tokens.derive(by))))
        flagged = brand([("colors.md", line + "\n", ""), ("colors.md", "| #E0A83A |", "| [FLAG: conflict-accent] Two values found: #E0A83A and #E0A93B |")])
        self.assertEqual(tokens.derive(flagged).lost, [])

    def test_a_layer_is_no_theme(self):  # 90
        plain = brand()
        md = plain.files["colors.md"]
        at = md.index("```css\n") + 7
        end = md.index("```", at)
        wrapped = brand(files={"colors.md": md[:at] + "@layer base {\n" + md[at:end] + "}\n" + md[end:]})
        self.assertEqual(tokens.css_text(wrapped, tokens.derive(wrapped)), tokens.css_text(plain, tokens.derive(plain)))


class Pairs(unittest.TestCase):  # 103
    ROW = "| Text #1F2A24 on Background #F6F3EA | 13.38 | reading |"

    def said(self, row):
        by = brand([("colors.md", self.ROW, row)])
        return [line for line in tokens.differences(by, tokens.derive(by)) if line.startswith("PAIR")]

    def test_a_pair_reaches_its_class(self):
        self.assertEqual(self.said(self.ROW), [])
        (line,) = self.said("| Accent #C98A1B on Background #F6F3EA | 2.65 | reading |")
        self.assertRegex(line, "#C98A1B on #F6F3EA is 2.65:1.*reading.*4.5")
        self.assertEqual(len(self.said("| Accent #C98A1B on Background #F6F3EA | 2.65 | large |")), 1)
        self.assertEqual(self.said("| Accent #C98A1B on Background #F6F3EA | 2.65 | decorative |"), [])

    def test_a_stated_ratio_is_the_measured_one(self):
        self.assertRegex(self.said(self.ROW.replace("13.38", "12.10"))[0], "states 12.10")
        for close in ("13.4", "13.3", "13.38:1", "13", "not measured"):
            self.assertEqual(self.said(self.ROW.replace("13.38", close)), [], close)


class Contracts(unittest.TestCase):
    def test_a_token_with_an_opacity(self):  # 59
        def unknown(token):
            by = brand(files={"components/x.md": "# x\n\n## Tokens\n\n| Use | Token |\n|---|---|\n| fill | %s |\n" % token})
            return [line for line in tokens.differences(by, tokens.derive(by)) if line.startswith("UNKNOWN")]
        self.assertEqual(unknown("--larch-primary @ 10%"), [])
        self.assertEqual(len(unknown("--larch-nothing @ 10%")), 1)


    def test_words_in_a_colour_that_carries_none(self):  # 114
        def said(row):
            by = brand(files={"components/toaster.md": "# Toaster\n\n## States\n\n| State | What changes | Tokens |\n|---|---|---|\n| success | %s |\n" % row})
            return [line for line in tokens.differences(by, tokens.derive(by)) if line.startswith("WORDS")]
        faint = ["WORDS components/toaster.md success: --larch-accent is decorative on every light background colors.md pairs it with, so it carries no words"]
        self.assertEqual(said("Accent text | `--larch-accent`"), faint)
        self.assertEqual(said("Words in Accent, with a mark | `--larch-accent`"), faint)
        for fine in ("Accent fill, Text words | `--larch-accent`, `--larch-text`", "A hairline in Accent, and words | `--larch-accent`", "Words in Accent (text) | `--larch-accent`",
                     "Primary text | `--larch-primary`", "Border text | `--larch-border`"):  # border has no pair: the brand says nothing
            self.assertEqual(said(fine), [], fine)


class Roles(unittest.TestCase):
    def test_a_role_may_name_another_token(self):  # 53
        by = brand([("colors.md", "\n## Semantic Roles", "\n## Token Roles\n\n| Role | Token |\n|---|---|\n| accent | --larch-warning |\n\n## Semantic Roles")])
        self.assertEqual(by.token("accent"), "--larch-warning")
        self.assertEqual(by.token("primary"), "--larch-primary")

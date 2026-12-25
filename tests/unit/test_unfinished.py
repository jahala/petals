"""A brand whose source left gaps: what nobody stated is no value, and what
the brand cannot judge is said. Found by tests/extraction/rubric.md."""
import unittest

from larch import FILES, brand, findings
from petals import check, report
from petals.brand import Brand

NO_COLOURS = {"colors.md": "# Colours\n\n## Primary Palette\n\n| Role | Hex | Usage |\n|---|---|---|\n| Primary | [FLAG: color-primary] No explicit hex value for primary (\"Teal\"). | links |\n"}
NO_FACES = {"typography.md": "# Type\n\n## Font Families\n\n| Role | Font Family | Weight | Style | Synthesis |\n|---|---|---|---|---|\n| Heading | [FLAG: typography-family] Which face? | not specified | not specified | |\n"}


class Gaps(unittest.TestCase):
    def test_a_check_says_what_it_could_not_judge(self):
        for files, told in ((NO_COLOURS, "colors.md states no colour"), (NO_FACES, "typography.md names no font family")):
            by = Brand({**{k: v for k, v in FILES.items() if k != "tokens.css"}, **files})
            self.assertIn(told, "\n".join(check.brand_warnings(by)))
            said = report.text([], "production", check.unstated(by))
            self.assertIn("not judged (%s)" % told, said)
            self.assertRegex(said, r"Result: PASS \(0 warning\(s\) to review\), but (colours|fonts) were not judged")
        whole = report.text([], "production", check.unstated(brand()))
        self.assertNotIn("not judged", whole)

    def test_a_flag_is_no_family(self):
        by = brand([("typography.md", "| Heading | ", "| Poster | [FLAG: typography-poster] Which face? | not specified | not specified | |\n| Heading | ")])
        self.assertEqual(by.families, brand().families)

    def test_an_unstated_style_accuses_nobody(self):
        for cell in ("not specified", "[FLAG: typography-style] Is the italic loaded?", ""):
            by = Brand({**FILES, "typography.md": "# Type\n\n## Font Families\n\n| Role | Font Family | Weight | Style | Synthesis |\n|---|---|---|---|---|\n| Body | Inter | 400 | %s | |\n" % cell})
            self.assertEqual([f.message for f in findings("p.css", "em{font-family:Inter;font-style:italic}", by)], [], cell)

    def test_a_flag_is_no_name_and_no_replacement(self):
        by = brand([("identity.md", "| Brand Name | larch |", "| Brand Name | [FLAG: identity-name] What is the company called? |")])
        self.assertEqual(by.name, "brand")
        for cell in ("not specified", "undecided", "[FLAG: voice-terms] What instead?", ""):
            by = Brand({**FILES, "voice.md": "# Voice\n\n## Forbidden Terms\n\n| Term | Why | Use Instead |\n|---|---|---|\n| leverage | jargon | %s |\n" % cell})
            self.assertEqual(by.forbidden_terms, [("leverage", "")], cell)


if __name__ == "__main__":
    unittest.main()

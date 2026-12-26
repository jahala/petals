"""What petals makes of the colours a direction asks for. A hue is judged by the
xkcd colour survey, not a number petals chose itself."""
import json
import os
import random
import re
import unittest

from petals import colour, new_brand

ROOT = os.path.join(os.path.dirname(__file__), "../..")
MUD = re.compile(r"brown|olive|sand|khaki|beige|tan\b|rust\b|sienna|mud|dirt|ochre|cinnamon|mustard|poo|puke|vomit|shit|drab|army|military|murky")


def _read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


NAMES = [line.split("\t")[:2] for line in _read("test/fixtures/colour-names/xkcd-rgb.txt").split("\n") if "\t" in line and not line.startswith("#")]
KNOWN = new_brand.families(_read("petals/data/fonts.tsv"))


def system(key, loudness="loud", page=None, accent=None):
    request = {"name": "probe", "key": key, "accent": accent or {"hue": (key.get("hue", 0) + 180) % 360}, "page": page or {"day": "#FFFAF4"}, "loudness": loudness, "contrast": "standard", "shape": "soft", "density": "roomy",
               "faces": {"heading": "Lora", "body": "Lora", "code": "JetBrains Mono"}}
    return new_brand.build(new_brand.parse_request(json.dumps(request), KNOWN))


def called(hx):
    return min(NAMES, key=lambda n: colour.delta_e(hx, n[1].strip()))[0]


class Hues(unittest.TestCase):  # 124
    def test_no_hue_turns_to_mud(self):
        for loudness in ("loud", "balanced"):
            for hue in range(0, 360, 5):
                made = system({"hue": hue}, loudness)
                for theme in ("light", "dark"):
                    name = called(made[theme]["primary"])
                    self.assertNotRegex(name, MUD, "%s %s %s" % (loudness, hue, theme))

    def test_yellow_is_called_yellow_and_orange_orange(self):
        for hue, want in ((30, "orange|pumpkin"), (48, "yellow|gold"), (55, "yellow|dandelion"), (60, "yellow")):
            for loudness in ("loud", "balanced"):
                self.assertRegex(called(system({"hue": hue}, loudness)["light"]["primary"]), want, "%s %s" % (loudness, hue))

    def test_words_still_reach_the_floor(self):
        for hue in range(0, 360, 10):
            light = system({"hue": hue})["light"]
            words = light.get("primary-text", light["primary"])
            self.assertGreaterEqual(min(colour.contrast(words, light[bg]) for bg in ("bg", "surface")), 4.5, hue)

    def test_a_hue_that_keeps_its_name_when_dark_is_the_primary_itself(self):
        for hue in (0, 120, 160, 210, 240, 270, 330):
            self.assertNotIn("primary-text", system({"hue": hue})["light"], hue)


class AnyColour(unittest.TestCase):
    """The owner, 2026-12-26: petals has to fit thousands of different projects,
    so no part of a brand's palette comes from a set."""

    def test_the_page_is_the_colour_asked_for(self):
        for page in ("#FFFFFF", "#FFD400", "#F7B5C8", "#0B3D2E", "#C8102E", "#7FB2FF", "#808080", "#000000"):
            made = system({"hex": "#1F4E8C", "hold": "exact"}, page={"day": page, "night": "#101820"})
            self.assertEqual((made["light"]["bg"], made["dark"]["bg"]), (page, "#101820"))

    def test_the_second_colour_is_the_one_asked_for(self):
        for accent in ("#FFD400", "#111111", "#FF5FA2"):
            made = system({"hue": 210}, accent={"hex": accent}, page={"day": "#FFFAF4", "night": "#4A5560"})
            self.assertEqual((made["light"]["accent"], made["dark"]["accent"]), (accent, accent))
        near = system({"hue": 210}, accent={"hue": 230})["light"]["accent"]
        self.assertLess(abs(colour.hex_to_oklch(near)[2] - colour.wheel_to_oklch_hue(230)), 3)

    def test_words_can_be_read_on_any_page(self):
        pick = random.Random(26)
        some = lambda: "#%06X" % pick.randrange(1 << 24)
        pages = [("#000000", "#FFFFFF"), ("#777777", "#747474")] + [(some(), some()) for _ in range(18)]
        for day, night in pages:
            key, accent, page = {"hex": some()}, {"hex": some()}, {"day": day, "night": night}
            made = system(key, page=page, accent=accent)
            for theme in ("light", "dark"):
                pal = made[theme]
                for role in ("text", "text-soft", "error", "warning", "success", "info"):
                    self.assertGreaterEqual(min(colour.contrast(pal[role], pal[bg]) for bg in ("bg", "surface")), 4.5, (role, theme, key, accent, page))
                self.assertGreaterEqual(colour.contrast(pal["on-primary"], pal["primary"]), 4.5, (theme, key))
                self.assertGreater(colour.contrast(pal["surface"], pal["bg"]), 1.05, page)
                self.assertGreater(colour.contrast(pal["border"], pal["bg"]), colour.contrast(pal["surface"], pal["bg"]), page)

    def test_a_page_that_is_dark_by_day_stays_so_at_night(self):
        self.assertEqual(system({"hue": 90}, page={"day": "#0B3D2E"})["dark"]["bg"], "#0B3D2E")

    def test_the_night_keeps_the_hue_of_the_day(self):
        night = colour.hex_to_oklch(system({"hue": 90}, page={"day": "#BFE3FF"})["dark"]["bg"])
        self.assertLess(night[0], 0.3)
        self.assertLess(abs(night[2] - colour.hex_to_oklch("#BFE3FF")[2]), 12)

    def test_a_chosen_colour_that_would_melt_into_the_night_is_lifted(self):
        page = {"day": "#56C5EA", "night": "#06203F"}
        made = system({"hex": "#0A2A52"}, page=page, accent={"hex": "#102030"})
        for role, asked in (("primary", "#0A2A52"), ("accent", "#102030")):
            self.assertEqual(made["light"][role], asked)
            self.assertGreaterEqual(colour.contrast(made["dark"][role], page["night"]), 3)
        self.assertEqual(system({"hex": "#0A2A52", "hold": "exact"}, page=page)["dark"]["primary"], "#0A2A52", "the owner's own colour never moves")

    def test_a_colour_may_name_its_own_night(self):
        made = system({"hex": "#1E1038", "night": "#FF6A3D"}, page={"day": "#FF6A3D", "night": "#1E1038"}, accent={"hex": "#FFE94A", "night": "#7FD1C7"})
        self.assertEqual([made[t][r] for t in ("light", "dark") for r in ("primary", "accent")], ["#1E1038", "#FFE94A", "#FF6A3D", "#7FD1C7"])
        for key, field in (({"hex": "#1E1038", "hold": "exact", "night": "#FF6A3D"}, "key.night"), ({"hue": 20, "night": "#FF6A3D"}, "key.night"), ({"hex": "#1E1038", "night": "red"}, "key.night")):
            with self.assertRaisesRegex(new_brand.RequestError, field):
                system(key)

    def test_a_button_that_melts_into_the_page_is_named(self):
        look = system({"hex": "#FFD400", "hold": "exact"}, page={"day": "#FFD000", "night": "#101820"})["look"]
        self.assertIn(("light", ["primary", "bg"]), [(e["theme"], e["roles"]) for e in look])


if __name__ == "__main__":
    unittest.main()

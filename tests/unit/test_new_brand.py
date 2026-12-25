"""A colour asked for by hue is one people call by that name. The judge is the
xkcd colour survey, not a number petals chose itself."""
import json
import os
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


def system(key, loudness="loud"):
    request = {"name": "probe", "key": key, "loudness": loudness, "neutrals": "warm", "contrast": "standard", "shape": "soft", "density": "roomy",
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


if __name__ == "__main__":
    unittest.main()

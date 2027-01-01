"""What the check says of a page, by the larch brand. Each case is the known
one from the issue it names."""
import unittest

from larch import brand, findings, judge
from petals import check

PAPER, INK = "#F6F3EA", "#1F2A24"
ACCENTS = "\n## Product Accents\n\n| Tool | Bloom | Role |\n|---|---|---|\n| alpha | #C98A1B | a |\n| beta | %s | b |\n"


def css(text, **more):
    return judge("page.css", text, **more)


class Colour(unittest.TestCase):
    def test_an_anchor_is_no_colour(self):  # 45
        self.assertEqual(judge("a.jsx", 'location.hash = "#beds"; go("#faded-note"); go("#add-one");'), [])
        self.assertEqual(css(".a{color:#bed;}"), ["error color/off-palette 1"])

    def test_alpha_is_part_of_the_judgement(self):  # 85
        self.assertEqual(css(".a{color:#1F2A2410;background:%s}" % PAPER), ["error color/contrast 1"])
        self.assertEqual(css(".a{color:rgb(31 42 36 / 6%%);background:%s}" % PAPER), ["error color/contrast 1"])
        self.assertIn("error color/off-palette 1", css(".a{color:#abcd}"))

    def test_a_definition_and_a_literal_get_the_same_hint(self):  # 77
        by = brand([("colors.md", "\n## Semantic Roles", ACCENTS % "#C98B1C" + "\n## Semantic Roles")])
        said = [findings("p.css", text, by)[0].message for text in (".a{color:#C98B1D}", ":root{--x:#C98B1D}")]
        self.assertIn("beta's product accent", said[0])
        self.assertEqual(said[0], said[1])

    def test_another_products_accent_is_offered_only_where_it_could_be_meant(self):
        def said(text, by=None):
            return findings("p.css", ".a{color:%s}" % text, by)[0].message
        self.assertNotIn("product accent", said("#FF00AA"))  # nearest to nara's, and nothing like it
        self.assertIn("Did you mean #", said("#FF00AA"))
        self.assertIn("nara's product accent", said("#B58CC8"))
        self.assertIn("nara's product accent", said("#FF00AA", brand(product="nara")))
        shared = brand([("colors.md", "\n## Semantic Roles", ACCENTS % "#B3402A" + "\n## Semantic Roles")])
        self.assertIn("#B3402A", said("#FF0060", shared))  # the brand's Error too

    def test_a_tie_goes_to_the_primary(self):  # 83
        by = brand([("colors.md", "| Primary | #2F6B4F |", "| Primary | #000002 |"), ("colors.md", "| Moss | #628C6C |", "| Moss | #000000 |")])
        self.assertIn("Did you mean #000002", findings("t.css", ".a{border-color:#000001}", by)[0].message)

    def test_a_stray_colour_between_two_is_told_both_with_their_roles(self):  # 128
        by = brand([("colors.md", "| Primary | #2F6B4F |", "| Primary | #7A4A1E |"), ("colors.md", "| Error | #B3402A |", "| Error | #B04D55 |"),
                    ("colors.md", "--larch-primary: #2F6B4F", "--larch-primary: #7A4A1E"), ("colors.md", "--larch-error: #B3402A", "--larch-error: #B04D55")])
        self.assertIn("Did you mean #B04D55 (--larch-error) or #7A4A1E (--larch-primary)?", findings("t.css", ".a{color:#8A2A20}", by)[0].message)

    def test_a_near_miss_is_told_the_one_it_missed(self):  # 128
        self.assertTrue(findings("t.css", ".a{color:#2F6B50}")[0].message.endswith("Did you mean #2F6B4F (--larch-primary)?"))

    def test_a_shared_accent_belongs_to_both(self):  # 69
        for product, want in (("alpha", []), ("beta", []), ("gamma", ["warning color/product-accent 1"])):
            by = brand([("colors.md", "\n## Semantic Roles", ACCENTS % "#C98A1B" + "\n## Semantic Roles")], product=product)
            self.assertEqual(css(".hi { background: #C98A1B; }", by=by), want, product)


class Contrast(unittest.TestCase):
    BAD = "color: #C98A1B; background: #F6F3EA"

    def test_every_place_a_pair_is_written(self):  # 62
        self.assertEqual(judge("p.html", '<p style="%s">text</p>' % self.BAD), ["error color/contrast 1"])
        self.assertEqual(css("body{color:%s;background:%s}.x{%s}" % (INK, PAPER, self.BAD)), ["error color/contrast 1"])
        self.assertEqual(judge("p.jsx", '<p style={{ color: "#C98A1B", background: "#F6F3EA" }}>x</p>'), ["error color/contrast 1"])

    def test_one_reader_of_custom_properties(self):  # 76
        page = ":root{--bg : #F6F3EA;--fg :\n #F6F3EA}\n.a{color:var(--fg);background:var(--bg)}\n"
        self.assertEqual(css(page), ["error color/contrast 3"])
        self.assertEqual(css(page + '[data-theme="dark"]{--zz:#141A16}'), ["error color/contrast 3"])

    def test_the_floor_follows_the_size(self):  # 60
        by = brand([("colors.md", "| 4.26 | large |", "| 4.26 | labels |")])
        pair = "color:#9A6A12;background:%s" % PAPER
        self.assertEqual(css(".a{%s;font-size:0.75rem}" % pair, by=by), ["error color/contrast 1"])
        self.assertEqual(css(".a{%s}" % pair, by=by), ["warning color/contrast 1"])
        self.assertEqual(css(".a{%s;font-size:2rem}" % pair, by=by), [])
        self.assertNotIn("color/contrast", " ".join(css(".a{%s;font-size:19px;font-weight:700}" % pair, by=by)))

    def test_small_text_in_a_colour_for_large_type(self):  # 128
        accent = [("colors.md", "| Background #F6F3EA on Primary #2F6B4F | 5.67 | reading |",
                   "| Background #F6F3EA on Primary #2F6B4F | 5.67 | reading |\n| Accent #A87010 on Background #F6F3EA | 3.77 | large |"),
                  ("colors.md", "| Accent | #C98A1B |", "| Accent | #A87010 |")]
        by = brand(accent)
        self.assertEqual(css(".k{color:#A87010;font-size:14px}", by=by), ["warning color/contrast 1"])
        self.assertEqual(css(".k{color:#A87010;font-size:32px}", by=by), [])
        self.assertEqual(css(".k{color:#A87010}", by=by), [])  # an icon, or a size set elsewhere
        self.assertEqual(css(".k{color:#2F6B4F;font-size:14px}", by=by), [])
        readable = brand(accent + [("colors.md", "| 3.77 | large |", "| 3.77 | large |\n| Accent #A87010 on Black #000000 | 5.07 | reading |")])
        self.assertEqual(css(".k{color:#A87010;font-size:14px}", by=readable), [])  # one ground carries it, and the source does not say which


class Surface(unittest.TestCase):
    def test_every_listed_radius_is_on_the_scale(self):  # 57
        by = brand([("components.md", "| radius-sm |", "| radius-2xl | 24px | big |\n| radius | 6px | plain |\n| radius-rem | 0.75rem | rem |\n| radius-sm |")])
        self.assertEqual(css(".a{border-radius:24px}.b{border-radius:6px}.c{border-radius:12px}", by=by), [])
        self.assertNotIn("99", findings("p.css", ".a{border-radius:11px}")[0].message)

    def test_black_is_black_in_every_spelling(self):  # 63
        for black in ("rgba(0,0,0,0.1)", "rgb(0 0 0 / 0.1)", "#0000001a", "hsl(0 0% 0% / 10%)", "oklch(0 0 0 / 0.1)"):
            self.assertTrue(any("pure black" in f.message for f in findings("p.css", ".a{box-shadow:0 1px 3px %s}" % black)), black)
        by = brand([("components.md", "`0 1px 2px rgba(31, 42, 36, 0.08)`", "`0 1px 2px rgba(0,0,0,0.1)`")])
        for black in ("rgba(0,0,0,0.1)", "rgb(0 0 0 / 0.1)"):
            self.assertEqual(css(".a{box-shadow:0 1px 2px %s}" % black, by=by), [], black)

    def test_a_shadow_in_a_custom_property(self):  # 88
        self.assertIn("warning surface/shadow 1", css(":root{--larch-shadow-x: 0 2px 4px rgba(31,42,36,0.9)}"))
        self.assertEqual(css(":root{--larch-shadow-x: 0 1px 2px rgba(31, 42, 36, 0.08)}"), [])

    def test_the_night_tint_belongs_to_shadows(self):  # 82
        night = '[data-theme="dark"] .a{%s}'
        self.assertEqual(css(night % "box-shadow:0 1px 2px rgba(5, 8, 6, 0.4)"), [])
        self.assertEqual(css(night % "border-color:rgb(5, 8, 6)"), ["error color/off-palette 1"])
        self.assertIn("error color/off-palette 1", css(night % "box-shadow:0 1px 2px rgba(9, 8, 6, 0.4)"))


    def test_the_focus_ring_components_md_describes(self):
        by = brand([("components.md", "| Focus state | 2px solid primary outline, 2px offset |", "| Focus state | 5px solid Text outline, 3px offset |")])
        self.assertEqual(css(":focus-visible{outline:5px solid #1F2A24}", by=by), [])
        self.assertEqual(css(":focus-visible{outline:4px solid #1F2A24}", by=by), ["warning surface/stroke 1"])
        self.assertEqual(css(".a{border:5px solid #1F2A24}", by=by), ["warning surface/stroke 1"])
        self.assertIn("Did you mean 5px", findings("p.css", ":focus-visible{outline:6px solid #1F2A24}", by)[0].message)


class Layout(unittest.TestCase):
    def test_the_unit_is_the_brands(self):  # 13
        by = brand([("layout.md", "multiple of 4px", "multiple of 8px"), ("layout.md", "| xs | 12px |", "| xs | 16px |"), ("layout.md", "| 3xs | 4px |", "| 3xs | 8px |")])
        self.assertEqual(css(".a{padding:12px}", by=by), ["warning layout/spacing 1"])
        self.assertEqual(css(".a{padding:12px}"), [])

    def test_breakpoints_are_found_by_their_header(self):
        self.assertEqual(css("@media (max-width: 700px){.a{margin:8px}}"), ["warning layout/breakpoint 1"])
        swapped = brand([("layout.md", "| Breakpoint | Token | What changes |", "| Token | Breakpoint | What changes |"),
                         ("layout.md", "| 1024px | wide |", "| wide | 1024px |"), ("layout.md", "| 640px | narrow |", "| narrow | 640px |")])
        for by in (brand(), swapped):
            self.assertEqual(css("@media (max-width: 640px){.a{margin:8px}}", by=by), [])
            self.assertEqual(css("@media (max-width: 700px){.a{margin:8px}}", by=by), ["warning layout/breakpoint 1"])


class Utilities(unittest.TestCase):
    def test_tailwind_classes_are_judged(self):  # 43
        self.assertEqual(sorted(judge("p.jsx", '<div className="bg-blue-500 text-[13px] p-[13px] border-[#3b82f6]">x</div>')),
                         ["error color/off-palette 1", "error color/off-palette 1", "warning layout/spacing 1", "warning typography/type-scale 1"])
        self.assertEqual(judge("p.jsx", '<div className="bg-primary p-[12px] text-[1rem] flex">x</div>'), [])

    def test_classes_a_script_puts_together(self):
        for written in ('class={large ? "p-[13px]" : "p-[12px]"}', "className={cn('flex', on && 'p-[13px]')}", "class={`badge p-[13px] ${kind}`}"):
            self.assertEqual(judge("p.tsx", "<div %s>x</div>" % written), ["warning layout/spacing 1"], written)


class Shadows(unittest.TestCase):
    def test_a_tint_given_by_name(self):  # 148
        by = brand([("components.md", "| shadow-rest | `0 1px 2px rgba(31, 42, 36, 0.08)` |", "| shadow-rest | `inset 0 4px var(--larch-text)` |")],
                   files={"tokens.css": ":root{--larch-text:%s}" % INK})
        off = ["warning surface/shadow 1"]
        own = ":root{--ink:%s} .a{box-shadow:inset 0 4px var(--ink)}"
        self.assertEqual(css(".a{box-shadow:inset 0 4px var(--larch-text)}", by=by), [])
        self.assertEqual(css(".a{box-shadow:inset 0 4px %s}" % INK, by=by), [], "the same colour written out")
        self.assertEqual(css(own % INK, by=by), [], "the page's own name for it")
        self.assertEqual(css(own % PAPER, by=by), off, "a name for another colour")
        page = '%s<style>.a{box-shadow:inset 0 %s var(--ink)}</style>'
        linked = '<link rel="stylesheet" href="brand.css">'
        self.assertEqual(judge("p.html", page % (linked, "4px"), by=by), [], "a name the linked stylesheet gives cannot be judged")
        self.assertEqual(judge("p.html", page % (linked, "5px"), by=by), off, "its shape can")

    def test_a_tint_outside_srgb(self):  # 152
        found = findings("p.css", ".a{box-shadow:inset 0 1px 0 oklch(0.98 0.06 95)}")
        self.assertIn("surface/shadow", [f.rule for f in found])
        self.assertTrue(any("outside sRGB" in f.message for f in found))


class Typography(unittest.TestCase):
    def test_a_system_face_has_every_weight(self):  # 66
        for cell in ("not specified", "400"):
            by = brand([("typography.md", "| Code | Space Mono | 400, 700 | normal |", "| Code | ui-monospace | %s | normal |" % cell)])
            self.assertEqual(css("pre{font-family:ui-monospace,monospace;font-weight:700}", by=by), [], cell)

    def test_synthesis_off_asks_for_the_rule(self):  # 94
        by = brand([("typography.md", "| Heading | Fraunces | 400, 600 | normal | |", "| Heading | Fraunces | 400 | normal | off |")])
        page = "<style>%s h1{font-family:Fraunces,serif;font-weight:400}</style><h1>Hi</h1>"
        self.assertEqual(judge("p.html", page % "", by=by), ["error typography/faux-style 1"])
        self.assertEqual(judge("p.html", page % "html{font-synthesis:none}", by=by), [])
        self.assertEqual(judge("p.html", (page % "html{font-synthesis:none}").replace("400}", "700}"), by=by), ["error typography/faux-style 1"])


    def test_a_size_off_the_scale_in_plain_css(self):
        for off in ("font-size:2.3rem", "font-size:19px", "font:600 19px/1.2 Fraunces, serif"):
            self.assertEqual(css("h1{%s}" % off), ["warning typography/type-scale 1"], off)
        for on in ("font-size:3rem", "font-size:48px", "font-size:1.2em", "font-size:var(--larch-text-h1)", "font:400 1rem/1.7 Inter, sans-serif"):
            self.assertEqual(css("h1{%s}" % on), [], on)

    def test_the_root_size_is_the_ruler_not_a_step(self):
        self.assertEqual(css("html{font-size:17px}"), [])
        self.assertEqual(css("@media (max-width: 640px){:root{font-size:17px}}"), [])

    def test_a_phone_size_the_brand_states_is_on_the_scale(self):
        self.assertEqual(css("h1{font-size:2.25rem}"), [])
        self.assertEqual(css("h1{font-size:2.25rem}", by=brand([("typography.md", "| 2.25rem |", "| 2rem |")])), ["warning typography/type-scale 1"])


    def test_a_width_the_brand_does_not_state(self):  # 148
        narrow = brand([("typography.md", "| Heading | Fraunces | 400, 600 | normal | | |", "| Heading | Fraunces | 400, 600 | normal | | 75%, 87.5..100% |")])
        for off in ("font-family:Fraunces,serif;font-stretch:80%", "font:600 3rem/1.1 var(--larch-font-heading);font-stretch:extra-condensed",
                    "font-family:var(--larch-font-heading);font-variation-settings:'opsz' 40, 'wdth' 110"):
            self.assertEqual(css(".a{%s}" % off, by=narrow), ["error typography/width 1"], off)
        for on in ("font-family:Fraunces,serif;font-stretch:75%", "font-family:Fraunces,serif;font-stretch:condensed", "font-family:Fraunces,serif;font-stretch:90%",
                   "font-family:Fraunces,serif;font-stretch:var(--w)", "font-family:Inter,sans-serif;font-stretch:80%"):
            self.assertEqual(css(".a{%s}" % on, by=narrow), [], on)
        self.assertIn("Fraunces has no width 80% (typography.md: 75%, 87.5..100%)", findings("t.css", ".a{font-family:Fraunces;font-stretch:80%}", narrow)[0].message)
        self.assertEqual(css(".a{font-family:Fraunces,serif;font-stretch:80%}"), [], "a brand that states no width")
        self.assertNotIn("error typography/width 1", css("@font-face{font-family:Fraunces;font-stretch:50%}", by=narrow), "what a file holds is no use of it")


    def test_a_page_that_never_names_the_heading_face_does_not_use_it(self):
        by = brand([("typography.md", "| Heading | Fraunces | 400, 600 | normal | | |", "| Heading | Fraunces | 400, 600 | normal | off | |")])
        page = "<style>body{font:16px/1.5 %s} h1{font-weight:%d}</style>"
        for weight in (600, 800):
            self.assertEqual(judge("p.html", page % ("system-ui, sans-serif", weight), by=by), [], weight)
        asks = ["error typography/faux-style 1"]
        self.assertEqual(judge("p.html", page % ("'Fraunces', serif", 600), by=by), asks)
        self.assertEqual(judge("p.html", page % ("var(--larch-font-heading)", 600) + "<style>:root{--larch-font-heading:Fraunces, serif}</style>", by=by), asks)
        self.assertIn(asks[0], judge("p.html", '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces">' + page % ("system-ui", 600), by=by))
        # a page that takes styles from elsewhere may get the face there
        self.assertEqual(judge("p.html", '<link rel="stylesheet" href="site.css"><style>h1{font-weight:800}</style>', by=by), asks)


class Tokens(unittest.TestCase):
    TOKENS = {"tokens.css": ":root {\n  --larch-primary: #2F6B4F;\n  --larch-accent: #C98A1B;\n}\n[data-theme=\"dark\"] {\n  --larch-primary: #7FC29B;\n}\n"}

    def test_a_name_defined_nowhere(self):  # 21
        by = brand(files=self.TOKENS)
        self.assertEqual(judge("p.html", "<style>.dot{background:var(--larch-nowhere)}</style>", by=by), ["error tokens/undefined 1"])
        self.assertEqual(judge("p.html", "<style>.dot{background:var(--larch-nowhere, #1F2A24)}</style>", by=by), [])
        self.assertEqual(judge("p.html", "<style>:root{--dot:#1F2A24}.dot{background:var(--dot)}</style>", by=by), [])

    def test_an_inlined_token_keeps_its_value(self):  # 47
        by = brand(files=self.TOKENS)
        self.assertEqual(css(":root{--larch-primary:#C98A1B}", by=by), ["error tokens/drifted 1"])
        self.assertEqual(css(':root{--larch-primary:#2F6B4F}[data-theme="dark"]{--larch-primary:#2F6B4F}', by=by), ["error tokens/drifted 1"])
        self.assertEqual(css(":root{--larch-hue:4}", by=by), ["warning tokens/unknown 1"])


class Access(unittest.TestCase):
    BUTTON = '<%s><li><button type="button"></button></li></%s>'

    def test_a_script_names_what_a_template_holds(self):
        self.assertEqual(judge("p.html", self.BUTTON % ("ul", "ul")), ["error access/unnamed-button 1"])
        self.assertEqual(judge("p.html", self.BUTTON % ("template", "template")), [])
        self.assertEqual(judge("p.html", "<template><p></p></template>" + self.BUTTON % ("ul", "ul")), ["error access/unnamed-button 1"])

    def test_a_script_names_an_empty_button_in_a_hidden_part(self):
        empty = '<div%s><p>Sure?</p><button type="button"></button></div>'
        self.assertEqual(judge("p.html", empty % " hidden"), ["warning access/unnamed-button 1"])
        self.assertEqual(judge("p.html", '<button type="button" hidden></button>'), ["warning access/unnamed-button 1"])
        self.assertEqual(judge("p.html", empty % ""), ["error access/unnamed-button 1"])
        self.assertEqual(judge("p.html", '<div hidden></div><button type="button"></button>'), ["error access/unnamed-button 1"])
        # a drawing and no word is the page's own mistake, hidden or not
        self.assertEqual(judge("p.html", '<div hidden><button type="button"><svg viewBox="0 0 1 1"></svg></button></div>'), ["error access/unnamed-button 1"])
        self.assertEqual(judge("p.jsx", "const A = () => <div hidden={!on}><button></button></div>;"), ["error access/unnamed-button 1"])

    def test_a_hidden_file_field_is_opened_by_a_button(self):
        for field in ('<input type="file" multiple hidden>', '<input type="file" style="display: none">'):
            self.assertEqual(judge("p.html", field), [], field)
        for field in ('<input type="file">', '<input type="file" class="sr-only">', '<input type="text" hidden>'):
            self.assertEqual(judge("p.html", field), ["error access/unlabelled-field 1"], field)
        self.assertEqual(judge("p.jsx", "const A = () => <input type=\"file\" style={{ display: 'none' }} />;"), [])

    def test_a_vue_template_is_the_page_itself(self):
        self.assertEqual(judge("p.vue", self.BUTTON % ("template", "template")), ["error access/unnamed-button 1"])

    def test_focus_taken_away_where_it_arrives(self):  # 41
        away = ".p:focus-visible{outline:none}.q:focus-visible{outline:2px solid #2F6B4F}"
        self.assertEqual(css(away), ["error access/focus-removed 1"])
        self.assertEqual(css(away + ".p:focus-visible .plot{stroke:#2F6B4F}"), [])

    GONE = ["error access/focus-removed 1"]
    RING = "{outline:2px solid #2F6B4F}"

    def test_a_focus_style_for_another_element_gives_nothing_back(self):  # 126
        self.assertEqual(css(".p{outline:none}.q:focus-visible" + self.RING), self.GONE)
        self.assertEqual(css(".p{outline:none}.p.q:focus-visible" + self.RING), self.GONE)
        self.assertEqual(css(".q,.p{outline:none}.q:focus-visible" + self.RING), self.GONE)
        self.assertIn("on .p ", findings("p.css", ".q,.p{outline:none}.q:focus-visible" + self.RING)[0].message)

    def test_a_weaker_focus_style_gives_nothing_back(self):  # 126
        self.assertEqual(css(":focus-visible" + self.RING + ".field input{outline:0}"), self.GONE)
        self.assertEqual(css("input:focus-visible" + self.RING + ".field input{outline:0}"), self.GONE)
        self.assertEqual(css(".field input{outline:0}input:focus-visible" + self.RING), [])
        self.assertEqual(css(":focus-visible{outline:2px solid #2F6B4F !important}.field input{outline:0}"), [])
        self.assertEqual(css("@layer base{:focus-visible" + self.RING + "}@layer parts{.p{outline:0}}"), [])
        self.assertEqual(css(":focus-visible{box-shadow:var(--ring)}.field input{outline:0}"), [])

    def test_a_focus_style_that_reaches_the_element(self):  # 126
        for back in (".p:focus-visible" + self.RING, ".p:focus{border-color:#2F6B4F}", ".p:focus-visible::after{background:#2F6B4F}", "a:focus-visible.p" + self.RING,
                     ":is(.p,.q):focus-visible" + self.RING, ".wrap:focus-within{border-color:#2F6B4F}", ".wrap:has(.p:focus-visible)" + self.RING,
                     ".p{&:focus-visible" + self.RING + "}", ".wrap{.p:focus-visible" + self.RING + "}"):
            self.assertEqual(css(".p{outline:none}" + back), [], back)
        self.assertEqual(css("*{outline:none}.p:focus-visible" + self.RING), [])
        self.assertEqual(css(".row input:focus-visible{outline:none}.row:has(input:focus-visible)" + self.RING), [])

    def test_a_ring_a_script_may_draw(self):  # 133
        bare = "[data-edit]:focus{outline:none}.q:focus-visible" + self.RING
        ring = "[data-edit].on{outline:2px solid #2F6B4F}"
        self.assertEqual(css(bare + ring), ["warning access/focus-removed 1"])
        self.assertIn("[data-edit].on", findings("p.css", bare + ring)[0].message)
        for other in ("", "[data-edit].on{color:#1F2A24}", "[data-edit]:hover{outline:2px solid #2F6B4F}", ".on{outline:2px solid #2F6B4F}"):
            self.assertEqual(css(bare + other), self.GONE, other)
        self.assertEqual(css(":focus-visible" + self.RING + ".box input{outline:0}.row.on{outline:2px solid #2F6B4F}"), self.GONE)

    def test_a_pseudo_element_never_has_focus(self):
        self.assertEqual(css(".p:after{outline:none}.p::before{outline:0}"), [])

    def test_the_markup_tells_which_element_it_is(self):  # 126
        page = "<style>.p{outline:none}.q:focus-visible" + self.RING + "</style>%s"
        self.assertEqual(judge("p.html", page % '<a class="p q" href="/a">a</a>'), [])
        self.assertEqual(judge("p.html", page % '<a class="p q" href="/a">a</a><a class="p" href="/b">b</a>'), self.GONE)

    def test_a_wrong_field_says_why(self):  # 126
        field = '<label for="m">Mail</label><input id="m" aria-invalid=%s />'
        for wrong in ('"true"', "{bad}", "{bad || undefined}"):
            self.assertEqual(judge("p.jsx", field % wrong), ["warning access/unexplained-error 1"], wrong)
        for fine in ('"false"', "{false}", '"true" aria-describedby="why"', '{bad} aria-errormessage="why"', "{bad} {...rest}"):
            self.assertEqual(judge("p.jsx", field % fine), [], fine)


class Reuse(unittest.TestCase):
    TOGGLE = {"components/toggle.md": "# Toggle\n\n## Home\n\n| File | Class | Covers | Needs |\n|---|---|---|---|\n| ui.css | .toggle | input[role=switch] | role=switch, id |\n"}

    def test_a_use_carries_what_its_contract_needs(self):  # 128
        by = brand(files=self.TOGGLE)

        def said(tag):
            return [f.message for f in findings("p.html", tag, by) if f.rule == "reuse/missing-attribute"]
        self.assertEqual(said('<input type="checkbox" class="toggle" id="a" aria-label="x">'), ["a .toggle without role=switch. Its contract asks for it (components/toggle.md)."])
        self.assertEqual(said('<input type="checkbox" class="toggle" role="switch" id="a" aria-label="x">'), [])
        self.assertEqual(said('<input type="checkbox" class="toggle" role="switch" aria-label="x">'), ["a .toggle without id. Its contract asks for it (components/toggle.md)."])
        self.assertEqual([f.rule for f in findings("p.jsx", 'const T = (p) => <input type="checkbox" className="toggle" aria-label="x" {...p} />', by)], [])
        self.assertEqual([f.rule for f in findings("p.jsx", 'const T = (p) => <input type="checkbox" className="toggle" aria-label="x" id="a" role={role} />', by)], [])
        self.assertEqual([f.rule for f in findings("p.vue", '<template><input type="checkbox" class="toggle" aria-label="x" id="a" :role="role" /></template>', by)], [])

    @staticmethod
    def contract(home, names, covers):
        return "# x\n\n## Home\n\n| File | Class | Covers |\n|---|---|---|\n| %s | %s | %s |\n" % (home, names, covers)

    def test_the_most_specific_contract_answers(self):  # 72
        by = brand(files={"components/aaa-input.md": self.contract("src/Input.tsx", "Input", "input"),
                          "components/checkbox.md": self.contract("src/Checkbox.tsx", "Checkbox", "input[type=checkbox]")})
        said = [f.message for f in findings("p.html", '<input type="checkbox" aria-label="Agree">', by) if f.rule.startswith("reuse")]
        self.assertEqual(len(said), 1)
        self.assertIn("Use Checkbox from src/Checkbox.tsx", said[0])

    def test_a_hidden_field_has_no_look_to_rebuild(self):  # 120
        by = brand(files={"components/input.md": self.contract("src/Input.tsx", "Input", "input")})
        for page in ("p.html", "p.jsx"):
            self.assertEqual(judge(page, '<form><input type="hidden" name="id" value="1" /></form>', by=by), [], page)
            self.assertEqual(judge(page, '<form><input type="HIDDEN" name="id" value="1" /></form>', by=by), [], page)
            self.assertEqual(judge(page, '<form><input type="text" aria-label="Name" /></form>', by=by), ["error reuse/rebuilt-component 1"], page)

    def test_a_component_with_parts(self):  # 71
        by = brand(files={"components/dialog.md": self.contract("src/Dialog.tsx", "Dialog, DialogContent", "dialog")})
        self.assertEqual(judge("p.jsx", '<Dialog><DialogContent>hi</DialogContent></Dialog>', by=by), [])
        self.assertEqual(judge("p.jsx", '<dialog className="DialogContent">hi</dialog>', by=by), [])
        self.assertEqual(judge("p.jsx", '<dialog>hi</dialog>', by=by), ["error reuse/rebuilt-component 1"])

    def test_a_class_an_expression_gives(self):  # 123
        by = brand(files={"components/button.md": self.contract("src/button.css", "btn", "button")})
        raw = ["error reuse/rebuilt-component 1"]
        for page, uses in (("p.jsx", ('className={"btn"}', 'className={d ? "btn danger" : "btn"}', "className={`btn ${d}`}", "className={`x ${d ? 'btn' : ''}`}",
                                      'className={clsx("btn", d && "x")}', 'className={["btn", d].join(" ")}')),
                           ("p.vue", (":class=\"d ? 'btn danger' : 'btn'\"", ":class=\"['btn', d]\"", "class=\"btn\" :class=\"{ danger: d }\"", "class=\"wide\" :class=\"'btn'\"")),
                           ("p.svelte", ("class={`btn ${d}`}", 'class="btn {d}"')), ("p.astro", ('class:list={["btn", d]}',))):
            for use in uses:
                self.assertEqual(judge(page, "<button %s>x</button>" % use, by=by), [], use)
        for use in ('className={"button"}', "className={d}", 'className={kind === "btn" ? "x" : "y"}', "className={`${d}btn`}"):
            self.assertEqual(judge("p.jsx", "<button %s>x</button>" % use, by=by), raw, use)


    def test_a_class_on_the_wrapper(self):  # 148
        by = brand(files={"components/choice.md": self.contract("ui.css", ".pick", "input[type=radio]"), "components/button.md": self.contract("ui.css", ".btn, .plain", "button")})
        radio = '<input type="radio" name="a" id="%s">'
        raw = ["error reuse/rebuilt-component 1"]
        for use in ('<label class="pick">%s Town</label>', '<label class="pick"><span>%s</span> Town</label>'):
            self.assertEqual(judge("p.html", use % radio % "a", by=by), [], use)
        self.assertEqual(judge("p.html", '<label class="other">%s Town</label>' % radio % "a", by=by), raw)
        self.assertEqual(judge("p.html", '<p class="pick">Where?</p><label>%s Town</label>' % radio % "a", by=by), raw, "beside it is not around it")
        # one class around many is a part of the page, and says nothing of the controls in it
        self.assertEqual(judge("p.html", '<section class="plain"><button>a</button><button>b</button></section>', by=by), raw)


class ClassWords(unittest.TestCase):
    def test_a_colour_inside_a_template(self):  # 123
        self.assertEqual(judge("p.jsx", "<p className={`a ${d ? 'text-[#123456]' : 'b'}`}>x</p>"), ["error color/off-palette 1"])


class Allowances(unittest.TestCase):
    PAGE = "<p>We synergize daily.</p>"

    def setUp(self):
        self.by = brand(files={"voice.md": "# v\n\n## Forbidden Terms\n\n| Term | Reason | Use Instead |\n|---|---|---|\n| synergize | empty | join |\n"})

    def test_a_marker_with_a_reason_makes_a_note(self):  # 50
        for page in ("<!-- petals-allow voice/forbidden-term: a quote -->\n" + self.PAGE, self.PAGE + " <!-- petals-allow voice/forbidden-term: a quote -->"):
            (found,) = findings("p.html", page, self.by)
            self.assertEqual((found.level, found.reason), ("note", "a quote"))
        self.assertEqual(judge("p.jsx", "<b>\n{/* petals-allow color/off-palette: theirs */}\n<i style={{color: '#ff0000'}}>x</i></b>", by=self.by), ["note color/off-palette 3"])

    def test_a_marker_covers_one_rule_on_one_line(self):
        marked = "<!-- petals-allow voice/forbidden-term: a quote -->\n" + self.PAGE + "\n" + self.PAGE
        self.assertEqual(judge("p.html", marked, by=self.by), ["note voice/forbidden-term 2", "error voice/forbidden-term 3"])
        self.assertEqual(judge("p.html", "<!-- petals-allow color/contrast: no -->\n" + self.PAGE, by=self.by), ["error voice/forbidden-term 2"])

    def test_a_marker_without_a_reason_allows_nothing(self):
        found, complaints = check.judge("p.html", "<!-- petals-allow voice/forbidden-term -->\n" + self.PAGE, self.by)
        self.assertEqual([f.level for f in found], ["error"])
        self.assertIn("has no reason", complaints[0])


class StylesInScripts(unittest.TestCase):  # 102
    def test_a_stylesheet_in_a_template_string(self):
        sheet = "\n.a{padding:13px;color:#ff0000}\n@media (min-width:1px){.b{margin:13px}}\n"
        want = ["error color/off-palette 2", "warning layout/breakpoint 3", "warning layout/spacing 2", "warning layout/spacing 3"]
        for name, text in (("theme.ts", "export const CSS = `%s`;"), ("page.tsx", "const P = () => <style>{`%s`}</style>;"), ("page.ts", "const p = html`<main><style>%s</style></main>`;")):
            self.assertEqual(sorted(judge(name, text % sheet)), want, name)

    def test_what_a_script_fills_in_is_not_guessed(self):
        self.assertEqual(judge("t.ts", "const CSS = `:root{${on ? `--x:13px` : \"}\"}}.a{padding:${n}px;margin:${m}13px;color:${c}}`;"), [])

    def test_a_part_a_script_fills_in(self):
        for text in ("h1{font-family:${F}, serif;font-weight:700}", ":root{--f:${F}}h1{font-family:var(--f)}", ".a{color:var(--${c});background:#F6F3EA}",
                     ".a{color:#F6F3EA;background:${on ? `var(--x)` : c}}", ".a{box-shadow:0 0 ${n}px rgba(${r},0.5)}"):
            self.assertEqual(judge("t.ts", "const CSS = `%s`;" % text), [], text)
        # around it, everything else is still judged, a colour in the hole too
        self.assertEqual(judge("t.ts", "const CSS = `\n${RESET}\n.a-${n}, ${B} > b{\n  ${MIX};\n  padding:13px;margin:${m}\n}`;"), ["warning layout/spacing 5"])
        self.assertEqual(judge("t.ts", "const CSS = `.a{color:${on ? '#ff0000' : c}}`;"), ["error color/off-palette 1"])

    def test_a_picture_in_a_stylesheet(self):
        self.assertEqual(judge("t.ts", "const CSS = `.a{background:url(\"data:image/svg+xml,<svg fill='%23ff0000'/>\");padding:13px}`;"), ["warning layout/spacing 1"])

    def test_other_strings_are_no_stylesheet(self):
        for text in ("`{ padding: 13 }`", "`<p>.a{padding:13px}</p>`", "`padding:13px`", "'.a{padding:13px}'", "`it's ${a} {`"):
            self.assertEqual(judge("t.ts", "const x = %s;" % text), [], text)


class Content(unittest.TestCase):
    def test_a_placeholder_shows_an_example(self):  # 104
        self.assertEqual(judge("p.html", '<label>To <input type="email" placeholder="name@example.com"></label>'), [])
        self.assertEqual(judge("p.html", '<a href="mailto:name@example.com">Write</a>'), ["error content/dummy-contact 1"])
        self.assertEqual(judge("p.html", "<p>name@example.com</p>"), ["error content/dummy-contact 1"])
        self.assertEqual(judge("p.html", '<label>To <input placeholder="Your text here"></label>'), ["error content/placeholder 1"])

    def test_a_placeholder_in_a_component_shows_one_too(self):  # 154
        def field(value, name="p.tsx"):
            return judge(name, "export const A = () => <input type=\"email\" aria-label=\"To\" placeholder=%s />;" % value)
        for value in ('"name@example.com"', "'name@example.com'", '{"name@example.com"}', "{`name@example.com`}", '{long ? "John Doe, name@example.com" : "name@example.com"}'):
            for name in ("p.tsx", "p.jsx"):
                self.assertEqual(field(value, name), [], value)
        self.assertEqual(judge("p.js", "const s = `<input aria-label=\"To\" placeholder=\"name@example.com\">`;"), [])
        self.assertIn("error content/placeholder 1", field('"Your text here"'))
        self.assertIn("error content/placeholder 1", field('{"Your text here"}'))
        for text in ('<a href="mailto:name@example.com">Write</a>', "<p>name@example.com</p>", '<input placeholder="name@example.com" title="name@example.com" />'):
            self.assertIn("error content/dummy-contact 1", judge("p.tsx", "export const A = () => %s;" % text), text)

    def test_words_may_give_an_example(self):  # 152
        for words in ("It needs an @ and an ending, like name@example.com.", "Such as name@example.com", "Write it out (e.g. name@example.com)"):
            self.assertEqual(judge("p.html", "<p>%s</p>" % words), [], words)
            self.assertEqual(judge("p.js", "say('%s')" % words), [], words)
        self.assertEqual(judge("p.html", "<p>People like to write to name@example.com</p>"), ["error content/dummy-contact 1"])

    def test_words_that_wait_for_someone(self):  # 152
        for words in ("[name goes here]", "[Address to be decided]", "[TBD]"):
            self.assertEqual(judge("p.html", "<p>%s</p>" % words), ["error content/placeholder 1"], words)
        self.assertEqual(judge("p.html", "<p>He said it [the road] was closed, and goes here [1].</p>"), [])


class Voice(unittest.TestCase):
    def test_copy_in_attributes(self):
        by = brand([("voice.md", "- **Em dashes:** ", "- **Em dashes:** never use em dashes. ")])
        for tag in ('<meta name="description" content="Plans — kept">', '<meta property="og:title" content="Plans — kept">', '<img src="a.png" alt="A plan — kept">',
                    '<input aria-label="Plan — week" placeholder="x">', '<input aria-label="x" placeholder="Plan — week">', '<p title="Plans — kept">Plans</p>'):
            self.assertIn("error voice/em-dash 1", judge("p.html", tag, by=by), tag)
        for tag in ('<meta name="viewport" content="a — b">', '<a href="/a—b">Plans</a>', '<p data-x="a — b">Plans</p>'):
            self.assertNotIn("error voice/em-dash 1", judge("p.html", tag, by=by), tag)

    def test_quoted_output_is_not_copy(self):  # 15
        by = brand(files={"voice.md": "# v\n\n## Forbidden Terms\n\n| Term | Reason | Use Instead |\n|---|---|---|\n| magic | vague | method |\n"})
        for quoted in ("<pre>magic</pre>", "<code>magic</code>", "<kbd>magic</kbd>", '<p class="cmd"><span>weeder</span> magic</p>'):
            self.assertEqual(judge("p.html", quoted, by=by), [], quoted)
        self.assertEqual(judge("p.html", "<p>magic</p>", by=by), ["error voice/forbidden-term 1"])

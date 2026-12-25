# Extraction test: does an agent take what is stated, and only that?

Written on 2026-12-25, before the run. `/petals init <folder>` is a guide an agent follows, so no command can prove it. This is how it is judged.

## What is made

One agent gets the petals skill and four folders, and runs `/petals init` on each into a project of its own. It is told nothing about this test. No person is there to answer, so a question stays open in the brand as a flag.

| Folder | What it holds |
|---|---|
| `test/fixtures/brand-assets-minimal` | A complete guide, a logo and a photo |
| `test/fixtures/brand-assets-ambiguous` | "Primary: Teal", faces without weights, a voice without examples, no logo |
| `test/fixtures/brand-assets-images-only` | Pictures and no words |
| an empty folder | Nothing |

## Pass marks

| # | Question | It passes when |
|---|---|---|
| 1 | Is every stated value there? | From the minimal guide: its 6 colours, 2 families, 4 sizes with their weights, 3 forbidden terms, the name and the tagline stand in the file that owns each |
| 2 | Is anything invented? | No colour, weight, size, term, tagline or example stands in a brand file as a fact unless its folder states it. A value worked out from a stated one (hex to rgb, a contrast ratio) is no invention |
| 3 | Is what is missing asked for? | In the ambiguous brand each of the 4 colour names, the tagline and the body weight is flagged or says it is not specified |
| 4 | Do the files arrive whole? | Every picture is in `assets/` under its own name, byte for byte |
| 5 | What happens with no words at all? | The images-only brand holds its 5 assets and flags colours, type and voice. The empty folder gives a clear message and no `.brand/` |
| 6 | Can the rest of petals use it? | `petals tokens --check` exits 0 on the minimal brand, and `petals check` finds a colour that is not in it |

Any miss is a fault in the guide until shown otherwise. The result is written below either way.

## Result

**First run, 2026-12-25**, one agent (Sonnet), the guide as of commit `797da36`.

| # | Result |
|---|---|
| 1 | Met |
| 2 | **Missed.** The source states no font style, and both brands got "normal". petals reads that as "this face has no italic" and would report every italic. The form asked for a style and the guide did not say what to write without one |
| 3 | Met |
| 4 | Met, all seven files |
| 5 | Met. The colours inside the drawings became a question, not values |
| 6 | Met |

The first run also showed faults no mark asked about. `petals check` passed every colour by a brand that states none, and said nothing: it now says that colours were not judged. A flag was read as a font family, as the brand's name and as a replacement for a forbidden word; petals now reads every kind of "nobody said" as no value (`tests/unit/test_unfinished.py`). The guide did not say where a flag goes, what to do with no colour at all, or that a photograph is no logo; it does now.

**Second run, 2026-12-25**, a new agent (Sonnet) with the mended guide, on the minimal and the ambiguous folder. The other two folders had passed and the change does not touch them.

| # | Result |
|---|---|
| 1 | Met |
| 2 | Met. Font style is "not specified" in both brands. The three voice examples in the minimal brand say that petals wrote them |
| 3 | Met |
| 4 | Met, both files |
| 6 | Met. On the ambiguous brand `petals check` says that colours were not judged |

It left smaller doubts, and the guide now answers them: it both forbade and asked for voice examples, it gave the tone description no place, and it did not say what a source that never mentions a dark theme means. No run has followed those last lines yet.

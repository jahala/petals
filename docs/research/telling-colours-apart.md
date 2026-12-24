# When do two colours look the same?

Issue #95. petals calls two colours distinct when they are 12 apart in CIEDE2000, and the owner saw look-alikes among colours that passed. This note picks a better rule from the owner's own verdicts.

## The cases

The owner judged swatch sheets for c-f-x on 2026-11-11, between 23:04 and 23:29, with f.lux on, so warm hues were shifted. The words come from the session log.

**To choose the rule by:**

- Close, 8 pairs. Fourth sheet: "-errors, -launch are near similar, also with -ledger.. -admin and free also". Sixth sheet: "count and new 4 .. and new 5 and new 6 are close ... keep and watch also". Eighth sheet: "new 1 and new 2 are somehow too close.. new 1 and run a bit also, but not as much".
- Apart, 15 pairs. All pairs of the fifth sheet's six colours: "these are better".

**Held back to test it with:**

- Sixth sheet, 63 pairs. The owner named three pairs as close and no others.
- Eighth sheet after its repair, 66 pairs. "ok, lets give these colors to cfx".

The held-back pairs are weaker evidence, because the owner did not judge each one.

## The pass mark, written before any result

A rule is adopted when it gets all 23 chosen cases right, and calls at most 6 of the 129 held-back pairs close (5%). Among rules that pass, the simplest wins, and its limit goes in the middle of the range that works. If none passes, petals stops claiming by number that colours are distinct.

Rules to try, simplest first:

1. CIEDE2000 (today's measure), any limit
2. OKLab distance
3. the smallest OKLab distance over normal, protan and deutan vision
4. OKLab distance and a hue gap
5. rule 4 with a limit for protan and deutan vision too

CAM16-UCS was added after the first run, because the issue had named it from the start. Colour names, the issue's fourth candidate, were not tried: they need a naming data set petals does not carry.

## The result

`python3 scripts/research/colours_apart.py` prints all of it.

| Rule | Wrong of the 23 chosen | Limits that do that | Held-back pairs called close, of 129 |
|---|---|---|---|
| CIEDE2000 | 1 at best | 22 to 26 | 14 to 27 |
| OKLab | 0 | 16.25 to 16.75 | 18 to 20 |
| CAM16-UCS | 0 | 20 to 26 | 8 to 22 |
| OKLab, worst of three kinds of vision | 6 at best | 7.75 to 16.25 | 14 to 51 |
| OKLab and a hue gap | 0 | 13 to 16.5, gap up to 30 degrees | 7 to 34 |
| the same, and a colour-blind limit | 0 | the same, up to 8 | 7 to 45 |

**No rule passes.** The best calls 7 held-back pairs close, and the mark allowed 6. So petals does not promise by number that two colours are distinct.

The number is still useful the other way round, to find pairs that need a look. CAM16-UCS does that best with one number. The pairs the owner called close measure 14.5 to 19.6, and the pairs of the accepted sheet measure 26.3 or more. Of the 129 held-back pairs, 8 fall under 20, and the next one is at 21.5.

## What petals does with it

- `colour.apart` is the CAM16-UCS distance and `colour.ALIKE` is 20. The unit tests hold it to colorjs.io's published values and to the owner's verdicts.
- `petals system` places the primary, the accent and the status colours as far apart as small moves allow, and lists every pair under 20 as `look`. The table below shows what that changed.
- `petals accents` names the product accents under 20, and lists the colours that are still free.
- CIEDE2000 stays for one job, holding a bounded seed "no further than" a stated distance. It was made for small differences.

## Chasing the number spoiled the colours

The first version moved a status colour as far as it took to reach 20: up to 30 degrees of hue and 0.12 in lightness. By the numbers it was the best one. On a rendered sheet, error had turned peach in one dark theme, warning pale pink in another, and one info was purple. A status colour has to read as its status first, so the moves are now at most 12 degrees and 0.08.

| Over the same 384 requests, 12,720 pairs | 0.3.2 | Now | With the large moves |
|---|---|---|---|
| Palettes with a pair under 20 | 382 | 372 | 197 |
| Pairs under 20 | 1,950 | 1,398 | not kept |
| Pairs under 16 | 1,163 | 650 | not kept |
| Closest pair | 8.4 | 10.2 | 14.1 |

Six roles that must all carry readable text on one background cannot all be unmistakable. A status always needs an icon or a word.

## What this does not settle

- One person judged, on one evening, with f.lux on.
- Colour-blind vision was simulated, and no colour-blind person has judged a sheet. The accepted sheet itself has a pair that measures 8.8 for them, against 17.0 for normal vision. This is why every place that uses status or product colours has to show an icon, a mark or a word too.
- How many colours one family can carry stays a matter of looking. Twelve is the most the owner has accepted from bare swatches. plotplot has 23 accents, 29 of whose pairs fall under 20 in the light theme, and it always shows the mark and the name.

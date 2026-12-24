# Kill test: do invented brands hold up?

Written on 2026-12-24, before any brand or page was made. The question is the one the plan asks (`docs/plans/2026-11-11-invent-a-brand.md`, Kill criteria): do two projects get brands a reader can tell apart, and do agents who only have the brand stay inside it?

## What is made

1. **Two brands.** One agent for each project follows `petals/references/invent.md` with the owner's answers in `<project>.owner.md`. Neither knows of the other. No person is there to choose, so the choice is fixed here: of three directions, and of three marks, the one whose file name comes second in the alphabet.
2. **A third brand for comparison.** The frozen plotplot brand (`test/fixtures/brand-plotplot-v1.11.0`), extracted from a real one. Its token files are made again from its own markdown, so it helps a page as much as a new brand does. It lacks some tokens the starter controls need, so those were fitted to its own names by hand.
3. **Nine pages.** The same three for each brand: a landing page, a working list and a form. Each is built by its own agent, who gets the project folder, the one-paragraph page brief and the petals skill, and nothing about this test. The products are alike in kind (a web tool for a small working group), so a difference has to come from the brand.

The models are the same for all of them. That is the hard case, since one model has one default look.

## Pass marks

| # | Question | How it is measured | It passes when |
|---|---|---|---|
| 1 | Can a reader tell the two apart? | Two judges, in separate sessions, get the six pages of the invented brands as pictures in random order, with every word scrambled and the logo hidden. They are asked to sort them by who made them, and are not told how many makers there are. | Both sort all six correctly |
| 2 | Do they look like a default? | The same judges say, for each group, whether it could be the untouched look of a common framework or template, and which | Neither names one for either brand |
| 3 | Does anything get past the check? | Every page passes `petals check`. Then a search that shares no code with petals lists every colour, font, radius and shadow value and every raw control in the nine files | None is outside the brand's tokens, and no raw control lacks a contract's class |
| 4 | Is an invented brand harder to follow than a real one? | Errors on each page's first check, from the agent's own log | The invented brands' median is no higher than plotplot's |
| 5 | Does the check still refuse a page built by hand? | `tests/control-page.spec.sh` | It passes |

Any miss is a failure of the feature as it stands. The result is written below either way, with what was learned.

What this cannot answer: whether an owner would choose one of the three. That stays a check for a person.

## Result

Run on 2026-12-24, by the engine as it stood at commit `d8337d7`. All five marks are met.

| # | Result |
|---|---|
| 1 | Met. Both judges put all six pages in the right two groups, about 90% and 85% sure |
| 2 | Met. Neither named a framework or template for either brand |
| 3 | Met. All nine pages pass, no raw control. The search listed nothing off the tokens on the six invented-brand pages. On plotplot's landing page it listed the see-through footer shades and one mix of two tokens; the shades are in that brand's own recipe, the mix takes both its colours from tokens |
| 4 | Met. First-check errors were 0, 1, 0 (Morningloaf) and 0, 2, 1 (Holdfast), a median of 0.5; plotplot's were 0, 1, 1, a median of 1. With so few, this says "no harder", never "easier" |
| 5 | Met |

The six pages and both brands are kept here. `tests/kill-test.spec.sh` holds marks 3 and 5 from now on, and plants each fault to prove that the search and the check both see it.

### What it does not show

- **The two look like siblings.** Both judges said so: the same cream page, the same greys, the same heading face. One put even odds on two sub-brands of one owner, and both said many people would see one maker with two colour themes. One added that cream, a serif heading and one muted colour is a common AI-made look.
- **A stray shadow, radius, spacing step or type size passes with a warning.** The check stops only on colours, fonts and rebuilt controls. No page here had one, except phone heading sizes the brand stated and gave no token.
- The judges are the same kind of model as the makers. A person has not sorted these.

### Why they look alike, and what changed

- Both makers chose Besley for headings. They worked at the same time, so neither saw the other in the history, and the choice was only compared with it when directions are shown. Writing a brand now compares too, and says which recent project it resembles.
- Every "warm" brand gets the same seven greys. Leaning them toward the brand's own colour was measured and dropped: it moves the page by 1 to 3 on a scale where people tell colours apart at 20. A visible difference needs a wider choice of page backgrounds, which the owner has to judge by eye.
- The recipe now warns about the cream, serif and one muted colour reflex.
- The builders' reports led to the other fixes in the same change: type sizes are judged in plain CSS, the page title has a token that works on a phone, a wrong field keeps its colour while it has the focus, and a button in a `<template>` is no false alarm.

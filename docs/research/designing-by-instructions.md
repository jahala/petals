# Can written instructions give any project its own look?

Written 2026-12-26. The owner looked at twelve brands from petals' generator and saw "the exact same ideas" twelve times. This note records how the generator was replaced by a guide for agents (`petals/references/design.md`), what was measured on the way, and what failed.

## How it was tested

- **The makers know nothing.** Every design came from a new Claude Opus session that saw one description of a project, one task text and, in half the cases, the guide. It ran outside any repository, without this Mac's instructions, memory or plugins. That mattered: in the first three rounds the agents had loaded the owner's own notes on taste, which ask for poster logic and one accent, and the pages leaned toward posters.
- **The projects vary.** 39 descriptions, written by other fresh agents as emails from owners: a valve maker, a hospice, a video game, a food bank, a tile painter in Brazil.
- **The control is no guide at all.** The same task and project, by the same model.
- **The judges are blind.** Pair judges see two designs for one project, not knowing what differs. A second judge gets the sides swapped. Likeness judges see one group of five first pages with the words blurred, and score every pair from 0 (nobody would link them) to 10 (one template).
- **The bar came first.** It was written before any page of a round existed, and never moved afterwards. The numbers are dials we chose.

Designs used to improve the text never counted as evidence for it. Each judged round used projects nobody had touched.

## What each version learned

| Version | What was seen | What changed |
|---|---|---|
| 1 to 3 | In the rounds with versions 1 and 2, the plain page was preferred in 9 of 12 verdicts. The guide warned against picturing the trade, so agents drew charts | The visitor's question comes first |
| 4 | "just like, for example, a soccer game", the owner said | Shared markings (layout, spacing, type), a pitch read from the project, free play inside |
| 5 | Controls looked the same everywhere | A part on controls, and a check on one control alone |
| 6 | The law firm, the hospice and the magazine were "a bit boring". Agents read "quiet" as "without character" | Volume and character are separate. A part on low voices |
| 7 | More character, but the visitor was served worse in 8 of 10 verdicts | The owner's wishes and fears are limits |
| 8 | The visitor recovered. Craft did not, and flat drawings in a row became the new habit | The working screen is made first, and whole |
| 9 | Flat surfaces and the same few colours everywhere | A draw decides where colour, lettering and surface begin. The answer is the largest thing |

Against no guide, out of ten verdicts (with, without, equal):

| | Pick | Character | Visitor | Tone | Controls | Craft |
|---|---|---|---|---|---|---|
| Version 7 | 6, 4, 0 | 8, 2, 0 | 2, 8, 0 | 7, 2, 1 | 8, 2, 0 | 8, 2, 0 |
| Version 8 | 7, 3, 0 | 9, 1, 0 | 6, 3, 1 | 4, 3, 3 | 10, 0, 0 | 4, 4, 2 |
| Version 9 | 8, 2, 0 | 6, 4, 0 | 6, 4, 0 | 6, 4, 0 | 6, 3, 1 | 7, 3, 0 |

The bar was 7 for pick, character and craft, and 5 for the visitor. Version 7 failed on pick and on the visitor. Version 8 missed craft. Version 9 missed character by one: both judges gave it to the control for the driving school and the tile painters.

How alike the five first pages in a group are, as the mean of two judges, from 0 to 10:

| | Whole look, with | Whole look, without | Colours, with | Colours, without | Most alike pair, with and without |
|---|---|---|---|---|---|
| Version 7 | 3.45 | 3.35 | 2.95 | 3.1 | 5 and 7 |
| Version 8 | 3.65 | 3.15 | 2.8 | 3.55 | 6 and 5 |
| Version 9 | 3.25 | 2.45 | 3.15 | 2.4 | 6 and 5 |

**The guide makes one design better. It does not make designs less alike.** That bar, a most alike pair no closer than the control's, was missed in two rounds of three. Every judge said that no group looked like one template. In version 9 they named one shared habit: an object from the trade in a wide band under the headline, picked up again in the controls. The pages without the guide had their own: one flat colour over the first screen, and flat drawings without shade. How to spread the ideas, and not only the colours, is still open (#149).

Version 9 shipped with three short additions made after its round, so nobody has tested them: a tool people work in all day opens on the work and not on a sign-in, an owner's own sentence can be the best headline, and the shared habit is named.

## Why the start is drawn by chance

Read from the finished pages, six of eight had a muted light blue-green ground, five had a wine red as the strong colour, and seven had nearly black text. The guide had asked each maker to compare three sets of colours.

So eight projects got their colours from separate agents who chose nothing else, by different texts. The measure is the mean distance in OKLab to the nearest other project, for the ground and for the strong colour. The bar was 1.5 times the finished pages.

| How the colours were chosen | Ground | Strong colour |
|---|---|---|
| The finished pages | .036 | .083 |
| The guide's text alone | .035 | .061 |
| A new order of work, with five questions about light and amount | .029 | .034 |
| The first of three draws binds | .052 | .077 |
| A set for each of three draws, then a choice | .093 | .147 |
| The first draw binds, and three letters are drawn for the heading face (eight other projects) | .045 | .102 |

Better advice didn't help. A good reason can be found for any colour, so asking for reasons spreads nothing. Chance does. Choosing among three draws meets both distances, but nearly every agent there took the palest ground it was offered, and it failed a second mark: no more than three of eight grounds in one family. No text passed everything. The last one is what ships, because it gave eight different heading faces for eight projects where one face had taken half, and because its sets looked clearly less alike by eye.

The same goes for flatness. The owner noticed it: "its obvious that they are all oriented around a flat design". 27 of 37 finished designs forbade shadows in their own guide, with and without our text, and nobody had asked for that. Two of five kinds of surface are now drawn, and the maker takes the one that suits. In version 9 one maker rendered whole street scenes with light and shade, and none of the pages without the guide had any depth beyond photographs.

## Asking for the course of thought fails

One form asked agents for every set they had weighed, in the order it came to them. The API refused all sixteen runs as a request for private reasoning. Ask for results, and a note to the owner.

## From a picked design to a brand, and to a page nobody designed

Two more fresh agents took over the library design. The first had petals and the picked pages, and wrote `.brand/` by `references/invent.md`: seven files, eight control contracts and a logo. The second had petals and that brand, and built a booking page for help with forms. The pass mark, written first: every page ends with exit 0 from `petals check`, and a blind judge gives the new page at least 7 of 10 for "same maker" and 3 points more than pages for the same library by another maker.

Both picked pages and the new one passed the check. The judge gave the new page 9, and the other maker's two pages 1 each. This is one project and one judge, and the second agent could look at the picked pages, which is why they stay in `.brand/reference/`.

The agents' reports changed the recipe: drawings become files of their own, so that fifty shades of a drawn bus are not allowed on every button; the pages share one stylesheet that is checked too; and a contract's home is that stylesheet until there is a product. What they found in petals itself is issue #148.

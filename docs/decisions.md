# Decisions

Newest first. A decision changes only through a new entry that names the one it replaces. "Owner" means Jan said it; "lead" means whoever was leading the work decided.

## D-19 · Agents design a brand from instructions; petals generates none · accepted (owner, 2026-12-26)

The owner, on twelve brands the generator made: "but the 12 look like they were built from the exact same ideas? where is the uniqueness that suits the individual project? where is the personality?", then "why do we need a SCRIPT ?!?", and "the correct way to run this is to create instructinos and skills and run it through SUBAGENTS that dont have your context".

So the direction form, the generator, the specimen pages, the table of fonts and the history of recent brands are gone. `references/invent.md` has three agents who know only the owner's answers design whole pages by `references/design.md`. The guide says how to work and what must hold: layout, spacing, type, contrast, controls. It names no colour and offers no style, because a guide used by thousands of projects would give them all the same one. The owner picks one by eye, and `.brand/` is written from it, with the picked pages kept as `.brand/reference/`. D-5's mark on every generated value goes too: a line under the title of `DESIGN.md` says that petals invented the brand and that all of it is the owner's to change. Of D-18 the ruling stands, and what it says about a direction goes with the direction.

One thing is left to chance. Agents who choose freely return to a few colours, letters and flat surfaces, and no advice cured it, so `petals draw` says where to begin. The evidence, with what failed, is in `docs/research/designing-by-instructions.md`.

## D-18 · A brand's colours come from the project, never from a set · accepted (owner, 2026-12-26)

The owner: "why on earth would we lock petals into a set color palette??? IT HAS TO FIT THOUSANDS OF DIFFERENT PROJECTS". A direction could name its main colour only. The page was one of three near-white greys and the second colour always sat opposite the first, so invented brands looked like siblings, as both kill-test judges said.

A direction now names its page, main colour and second colour itself, any colour at all, each with its own night if it wants one. petals works out what follows: the card, the lines, the ink and the status colours, dark ink or light by what the page can carry. It names two colours people may take for one, and a button that melts into the page. The owner's own colour still never moves.

Measured on 2026-12-26 on 10,000 random combinations, web colours and pure black and white among them. At standard contrast every word reached 4.5:1 and nothing was refused. At high contrast petals refused about half: pages of middle lightness, where neither black nor white reaches 7:1. On a middling page the four status colours come out very dark or very pale; in 37 of the 10,000 two of them were the same colour, which is why a status always has a word or an icon too.

Loudness, shape and density are still short lists. They set how strong the status colours are, the type steps, the corners and the spacing.

## D-17 · No rules for the generic AI look · accepted (lead, 2026-12-25)

The plan had a rule pack for output that looks machine-made: gradient text, a card in a card, `transition: all`, bouncing motion, stock button labels, filler words and invented praise. Placeholders, dummy contacts and dead links were built. The rest is dropped, because it would catch next to nothing.

Measured on 2026-12-25 over 1,719 page and style files of the projects on this machine, and the six pages agents built for the kill test. Nearly every gradient text, bounce, stock label and filler word stood in one dashboard that has no brand, so petals never judges it. Of the projects with a brand, one held a single `transition: all`, and petals' own old reference files a few more. The six pages held none. Cards in cards were counted in the plain HTML of three branded projects and the six pages, where there were none, and not in components. What a brand does not want is already said in its own files: colours by the palette, motion by its tokens, words by Forbidden Terms.

Look again when a page petals passed is called generic by a person, and start from that page (issue #9).

## D-16 · Old findings are read from git, never from a list · accepted (lead, 2026-12-24)

Issue #24 proposed a committed baseline file that may only shrink. The gate already reads the commit a change started from, so with `gate: known: pass` it judges the page as it was and lets through what was there. That gives the same promise with nothing to write, merge or guard. A list that may never grow would also refuse every project the day petals gains a rule. The setting is off by default, because a clean page is worth more where it can be had.

## D-15 · A logo is measured, and its name is outlines · accepted (lead, 2026-12-24)

The owner ruled that petals has no style rules for a logo, so it checks only what readers lose: a colour off the palette, a line or gap thinner than a pixel in a browser tab, contrast under 3:1, or a file that needs something else to show. Colours are flat, because each one needs a token to know its colour by night. A tip may run thin for 2.5 pixels: of eleven icons already drawn for 16 pixels, that refuses one, and so does any value up to 4. The wordmark is drawn from the heading face's own outlines and kerning, read with the standard library. Over 38 faces it set 371 of 380 words as HarfBuzz does; the rest were letters the face lacks, or two faces with their own rule for a space. The request for the font never carries the project's name.

The rules for the chosen mark live in `identity.md` under Marks, where `/petals logo` already looks, and not in `DESIGN.md` as the plan said.

## D-14 · petals finds look-alike colours and never promises distinct ones · accepted (lead, 2026-12-24)

petals called two colours distinct when they were 12 apart in CIEDE2000, and the owner rejected four palettes that passed. Tested against the owner's own verdicts, no measure met the mark set beforehand, so the claim is gone. CAM16-UCS is good at the opposite question: every pair the owner called close measures under 20. petals now names those pairs and asks for a look. The generator keeps each status colour near the hue of its meaning, even when a larger move would score better. The study is in `docs/research/telling-colours-apart.md`.

## D-13 · The lead decides releases · accepted (owner, 2026-12-24)

The owner: "you are the guy who decides releases ... you are the tech lead". Until then each release waited for the owner's yes, which held up a fix for a crash in 0.3.0. The lead now releases when master is green and the built file has judged every file of real projects (`scripts/sweep.sh`). 0.3.0 crashed on JSX because the comparison on real pages was not run again after the last change.

## D-12 · One Python package replaces the scripts · accepted (lead, 2026-12-24)

The check was a 1,300-line shell script with awk inside it, and the commands around it each read the brand their own way. The same colour table had four readers, so a fix in one left three wrong. Now `petals/lib/petals/` holds one reader for each thing, and `petals` is the only command. The scripts are gone, with no shims. Projects that pinned an older version keep it until they move.

## D-11 · petals never guesses which product it judges · accepted (lead, 2026-12-24)

A family brand with several products and none named used to be judged by the umbrella, silently, so a product's own rules were skipped. `petals check` now stops and asks. The gate cannot ask, because its settings come from the base of the change, so it judges by the umbrella and says so. `product: -` chooses the umbrella on purpose.

## D-10 · A brand is fetched with git only · accepted (lead, 2026-12-24)

There were four ways to fetch. Two of them were untested, and one brought an incomplete brand. git handles folders, public and private repositories, tokens and tags.

## D-9 · Contrast depends on size, not on what the text is called · accepted (lead, 2026-12-24)

"Labels" were allowed 3:1, though labels are usually small. WCAG AA allows 3:1 only from 24px, or 18.66px in bold. The classes are now reading, large and decorative.

## D-8 · The page about petals lives on plotplot.ai · accepted (owner, 2026-11-13)

"we dont really NEED a gh page for each bed". This repository has no web page and no GitHub Pages.

## D-7 · Marks for tools start from the project's own icon set · accepted (owner, 2026-11-11)

Hand-drawn marks for twelve tools were rejected. A project's icon library is a fact about its brand, so extraction records it, and tool marks are drawn from it. The family's own logo stays its own.

## D-6 · No preset brands; petals helps with the logo too · accepted (owner, 2026-11-11)

Every invented direction comes from the project's brief. Issue #5 tracks the work.

## D-5 · Without a brand, petals invents one · accepted (owner, 2026-11-05)

An invented brand is a normal brand, with every generated value marked so the owner can replace it. A brand that exists is only read.

## D-4 · A rare task is a recipe, not a command · accepted (owner, 2026-11-05)

Something done about once per brand is written down in `petals/references/recipes.md`. `try-font` was removed for this reason.

## D-3 · Files have a stage · accepted (lead, 2026-11-05)

Paths named in `.petalsrc` are mockups, and everything else is production. Invented content is a note in a mockup and an error in production. Brand rules are the same in both.

## D-2 · The gate reads its rules from the base of the change · accepted (lead, 2026-11-05)

Otherwise a change could add its own colour to the brand, or call its own page a mockup, and pass.

## D-1 · Brand rules live in petals, code rules in weeder · accepted (lead, 2026-11-05)

`plotplot check` runs both and is the one gate for a planted repository.

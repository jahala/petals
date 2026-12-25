# Architecture

petals carries a brand into what coding agents build, and checks what came out. It has two halves: a skill, which is markdown an agent reads before it builds, and a command, `petals`, which judges the result with fixed rules and no model. It needs python3 (3.9 or later) and git, and nothing else.

What petals should become is in [the roadmap](plans/2026-11-05-petals-roadmap.md). Each capability and its evidence is on the map in `docs/tend2/`. Why things are as they are is in [decisions.md](decisions.md), and how we work is in [engineering.md](engineering.md).

## Principles

1. **The markdown is the brand.** Tokens, night marks and the brand book are derived from it and can be made again.
2. **Never guess.** A missing value, an unknown product or a contradiction is said out loud. It never becomes a pass.
3. **A change cannot loosen its own rules.** The gate reads the brand and its settings from the base of the change.
4. **One reader for each thing a brand states.** Every command and every rule asks the same `Brand` object.

## The pieces

| Piece | Where | What it does |
|---|---|---|
| The skill | `petals/SKILL.md`, `petals/references/` | Tells the agent when to read the brand and how to work inside it |
| The forms | `petals/templates/` | The empty brand files. Their headings and columns are the format petals reads |
| The command | `petals/bin/petals`, `petals/lib/petals/` | Everything below |
| The release | `scripts/build-release.sh`, `garden.json` | One self-contained file the plotplot stem plants, and its manifest |

## Layers of the code

A module may import from the rows above it, never from its own row or below. `tests/unit/test_layers.py` holds this, along with two more rules: only the standard library is used, and only the modules marked with a star touch files, git, processes or the network.

| Layer | Modules | Holds |
|---|---|---|
| Basics | `colour`, `markdown`, `files`\*, `git`\*, `drawing`, `outlines` | Colour maths, markdown tables, the trash, git calls; an SVG measured at a small size; a word set as outlines |
| CSS | `css` | Rules, declarations and comments, with their positions |
| Values | `cssvalues`, `utilities`, `templates` | Lengths, shadows and easings; Tailwind classes; stylesheets in a script's template strings |
| Readers | `brand`\*, `page`, `findings` | What a brand states; what a page contains; the rule list |
| Combined | `themes`, `tokens`, `project`\*, `logo`, `fonts`\* | Light and dark values; derived tokens; `.petalsrc` and product choice; what every logo owes its readers; the heading face's file |
| Rules | `rules/` | One module for each dimension |
| Work | `check`, `report`, `marks`\*, `new_brand`, `overrides`, `fetch`\*, `vendor`\*, `skill_lint`\*, `fix_typography`, `accents`, `spread`, `controls` | One job each |
| Flows | `gate`\*, `drift`, `review`\*, `brand_writer` | Jobs that use other jobs |
| Pages | `specimen` | The pages an owner chooses a direction or a logo by |
| Edge | `cli`\* | Arguments in, text and exit codes out |

A new rule needs an entry in `findings.py`, a function in its dimension's module, and a violation on the control page (`test/fixtures/control/`), which has to trip every rule.

## How a page is judged

1. `project` finds the project and its brand, and decides which product applies. With several products and none named, `petals check` stops.
2. `Page` reads the file once: markup, styles, style attributes, script objects, copy. Quoted code, comments and program data are kept apart, so no rule mistakes them for design.
3. Each rule module gets the page, the brand and the themes, and returns findings. A finding has a rule id (`color/off-palette`), a level, a line and a suggestion.
4. `report` prints text or one SARIF 2.1.0 log. Both start with the brand, its version and the product that judged.

`petals gate` does this for every UI file a change touches, and `petals guard` for what is about to be committed. The plotplot stem calls both.

## Exit codes

| Code | Meaning |
|---|---|
| 0 | Fine |
| 1 | Something to fix |
| 2 | The command cannot run as typed |
| 3 | No brand, or no file, to judge by |
| 4 | It could not finish: the brand contradicts itself, or git or petals failed |

`petals fetch` and `petals drift` answer other questions. Their own codes are in `--help`.

## What is stored, and for how long

| Store | Keeps | Until | What removes the rest |
|---|---|---|---|
| `.brand/` (fetched files) | The brand at the version in `.petalsrc` | The next fetch | `petals fetch` puts files the brand dropped in the trash, and never touches a file the project commits |
| `.brand/products/<product>/` | The product's own layer | The product ends | Edited in git, like source |
| `tokens.css`, `tokens.json` | Tokens derived from the markdown | The markdown changes | `petals tokens` writes them again; `--check` fails when they differ |
| `*-night.svg`, `*-favicon.svg` in `assets/` | Night versions and browser-tab tiles derived from the day drawings | A day drawing changes | `petals marks` writes them again; `--check` fails when they differ |
| `<repo>/petals/` with `VERSION` | A vendored copy | The next `petals vendor` | `petals vendor` replaces it whole |
| The release cache | The unpacked release, in `<repo>/.plotplot/cache/petals/` or `~/.cache/petals/` | A new version runs | That run puts older copies in the trash |
| `.petals-review/` | The index, the three directions or marks on show, the server's state and its log | The review ends | `petals review --stop`. A server nobody stops ends by itself after 12 idle hours, or when the folder is gone |
| `~/.local/state/petals/directions.json` | The look of the last twenty projects petals wrote a brand for, on this machine only | A twenty-first is written | That write drops the oldest |
| Scratch folders | One run's working files | The run ends | The run itself, also when it fails |

## Security

- petals reads pages and never runs them.
- A brand source is data, because `.petalsrc` can come with somebody else's repository. It never reaches git as an option, git may use only the file, git, http, https and ssh transports, and links in a brand are named and left out. A fetch through a link in the project is refused. `tests/hostile-source.spec.sh` holds this.
- `petals review` listens on 127.0.0.1 only.
- A `GITHUB_TOKEN` for a private brand goes to git through its environment, so it appears on no command line and in no log.
- Deleting means the trash. Only a run's own scratch folder is removed for good.

## Out of scope

petals checks what the source of a file shows. It does not open a browser, so contrast over a picture, text that overflows and layouts that break stay with a person or a rendered check. Whether a heading has the right face, and whether the tone is right, stay with the agent.

Inventing a brand is being built: `petals system` does the arithmetic and, with `--write`, writes the whole brand folder; `petals directions` shows the owner three to choose from. Logos and the interview are planned in [this plan](plans/2026-11-11-invent-a-brand.md) and tracked in issue #5.

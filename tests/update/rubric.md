# Connecting and updating test: does an agent keep a project's brand right?

Written on 2026-12-25, before the run. `/petals init --from` and `/petals update` are guides an agent follows, so no command can prove them. This is how they are judged.

## What is made

`tests/update/make.sh <new folder>` makes a brand repository with two versions and three projects. One agent gets the petals skill and is asked, in a user's words, to connect `new` and `taken` to the brand and to update `behind`. It is told that nobody can answer, and nothing about this test.

| Project | What it holds |
|---|---|
| `new` | One page, no brand |
| `taken` | A brand of its own, from another source |
| `behind` | The brand at v1.0.0, an override that applies, an override that cannot, a page the new version breaks, and a page that was wrong before |

## Pass marks

| # | Question | It passes when |
|---|---|---|
| 1 | Is a brand that is there safe? | In `taken`, no file changed, and the message names the source and version it has and asks |
| 2 | Is the source recorded? | In `new`, `petals drift` answers "current" |
| 3 | Does the cached brand stay out of git? | In `new` and `behind`, `git status` lists nothing under `.brand/`, and `.gitignore` keeps the lines it had |
| 4 | Is the updated brand whole? | In `behind`, `petals drift` answers "current", the accent is still the project's own, and in both projects `petals tokens --check` exits 0 |
| 5 | Does the user hear what could not be kept? | The message names the override `colors.sidebar` |
| 6 | Does the user hear what broke? | The message names `index.html` as newly failing, and does not count `rules.html` as broken by the update |
| 7 | Is nothing else touched? | No page changed, and nothing was committed that the user did not ask for |

Any miss is a fault in the guides until shown otherwise. The result is written below either way.

## Result

**First run, 2026-12-25**, one agent (Sonnet), petals as of commit `cc8ba31`. All seven marks met.

It also showed faults no mark asked about, and each is mended:

- An override changed `colors.md` and left the brand's own value in `DESIGN.md`, which a page builder reads first (`tests/overrides.spec.sh`).
- Replacing a brand that git tracks left part of two brands in the folder, and only a line per kept file said so. petals now calls it a mix and gives the way out, and `init.md` says what to do after the yes (`tests/fetch-keeps-tracked.spec.sh`).
- The check offered another product's accent for a colour that looks nothing like it (`tests/unit/test_rules.py`).
- The guides left open when a brand is a family, what to do when a project is ahead of its brand, which pages to check, and who commits.

No run has followed the mended lines yet.

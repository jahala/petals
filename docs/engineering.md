# How we work on petals

## Code

- **Compute inside, act at the edge.** Rules and derivations turn values into values. Only the starred modules in [architecture.md](architecture.md) touch files, git or the network.
- **One home for each fact.** What a brand states is read in `brand.py`, what a page contains in `page.py`, a rule's id and description in `findings.py`. Look there before you write a second reader.
- **General rules only.** A page that is judged wrongly shows a gap in how petals reads pages. Fix the reading. Never add an exception for one page.
- **Python 3.9 and the standard library.** petals runs with the python3 that a Mac or a CI runner already has.
- **Errors.** `UsageError` is exit 2, `CannotJudge` is 3, `BrandError` and `GitError` are 4. The message names what is wrong and what to do about it. An unexpected error shows its traceback and exits 4, so it can never look like a verdict.
- **Comments** say what the code cannot: a reason, a limit, a surprise.

## Tests

Write the failing test first. An issue's own example is the best test there is.

| Command | What it runs | When | Time |
|---|---|---|---|
| `bash tests/run-all.sh <name>` | The specs with that name | While you work | seconds |
| `bash tests/unit.spec.sh` | The unit tests | After any change to the engine | 3 s |
| `JOBS=8 bash tests/run-all.sh` | Everything | Once, before you push | about 25 s on an 18-core Mac |

- Unit tests (`tests/unit/`) hold one rule or one reader, in memory. Specs (`tests/*.spec.sh`) run the real command on real files.
- A spec that expects a finding to be absent uses `n`, which also fails when the check never finished.
- Fixtures are copies of real pages and brands, each with a `SOURCES.md`. `larch` is the invented brand made from the templates; it keeps the engine from assuming plotplot.
- A spec exits 3 when it cannot run here, for example without a network, and says why.
- Remove whatever a test creates.

## Changes

- Branch, open a pull request, merge when CI is green. CI runs every spec on Linux, and then on macOS when the change touches something that runs.
- The commit body says why.
- A change that makes a doc wrong fixes the doc.
- A decision that would be costly to reopen gets an entry in [decisions.md](decisions.md).
- The map in `docs/tend2/` records what each capability is held to. Only `tend2 verify` marks a check as passed.
- Until petals has users, replacing something means deleting the old one in the same pull request.
- GitHub's [terms for Actions](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features) allow testing and publishing this repository's own code, and nothing else. So no workflow runs on a timer, answers issues or watches a site. Push finished work instead of every step, because each push starts a run. When a run hangs in GitHub's queue, cancel it; an empty commit only adds another.

## Releases

A release is a git tag `v<version>` plus the file `scripts/build-release.sh` makes. The lead decides when ([D-13](decisions.md)). Before it goes out, run the built file over real projects with `scripts/sweep.sh <petals> <folder>...`, JSX apps among them; one file it could not judge stops the release. The version is in `petals/lib/petals/__init__.py`, and the README and `garden.json` repeat it; their specs fail when they differ.

## Before you merge

1. Did a test fail before the change and pass after it?
2. Does the same mistake exist somewhere else?
3. Does the message tell its reader what to do?
4. Can this pass when nothing was judged?
5. Which docs did it make wrong?

## Which rule is held by what

| Rule | Held by |
|---|---|
| Imports go one way; effects stay at the edge; standard library only | `tests/unit/test_layers.py` |
| Every rule can fire | `tests/control-page.spec.sh` |
| The templates are the format petals reads | `tests/template-brand.spec.sh` |
| The guides name only commands and files that exist | `tests/unit/test_docs.py` |
| The README shows real output and the real version | `tests/readme.spec.sh` |
| SKILL.md stays short, and every guide can be reached from it | `tests/skill-size.spec.sh` |
| Shell files are clean, and specs share one set of helpers | `tests/shellcheck.spec.sh` |
| Python has no unused or undefined names and no silent traps | `tests/lint.spec.sh` |
| Workflows start on a change to the code only, have a time limit, and give way to a newer push | `tests/workflows.spec.sh` |
| A release is the same bytes for the same commit | `tests/release.spec.sh` |
| The sweep before a release fails on a file nobody could judge | `tests/sweep.spec.sh`; running it is up to the lead |
| petals' own messages follow its brand's voice | `tests/own-voice.spec.sh` |
| General rules only; comments; the merge questions | The person who reviews |

A rule nobody can point to a config or checklist line for is a wish, not a rule.

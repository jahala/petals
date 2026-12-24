# petals

petals is an agent skill and a command that give coding agents a brand to work inside. It extracts or fetches `.brand/`, derives tokens, and checks generated UI and copy against the brand.

- Start with `README.md` and `docs/architecture.md`. The code is in `petals/lib/petals/`; its layers are in the architecture doc.
- Before you change code, read `docs/engineering.md`. It has the test commands and says what holds each rule.
- Before you reopen a choice, read `docs/decisions.md`.
- The plan is `docs/plans/2026-11-05-petals-roadmap.md`. Open work is in the GitHub issues.
- What an agent in another project reads is `petals/SKILL.md` and `petals/references/`. Every word there costs that agent context.
- Test while you work with `bash tests/run-all.sh <name>`. Run everything once before you push, with `JOBS=8 bash tests/run-all.sh`.
- The lead decides releases (D-13) and follows "Releases" in `docs/engineering.md`. A helper agent never tags or releases.

<!-- tend2:begin -->
## tend2 — this project plans on loops

- Orient first: `tend2 next docs/tend2` (or the `loop_next` MCP tool) — next up, running now, needs-you, gone stale.
- Nothing gets built that is not a loop first: shape the goal and its checks on the map before any code.
- Only `tend2 verify` writes a pass. Never hand-flip a checkbox — a naked [x] renders claimed, not proven.
- Done is what the checks say: a loop is done when every check on it carries a verified pass, and not one commit sooner.
- Record decisions, scope-outs and dead ends in the loop's `## Tried` — append-only memory for whoever comes next.
- The map holds bets, not maybes: ideas attached to a loop park in its `## Tried`; free-standing ideas park in `docs/ideas/`; shaping is the only transition onto the map.
- The by-laws are `docs/tend2/practices.md` — the lessons this repository earned, carried into every work order. A line enters it by citing the `## Tried` entries that paid for it.
<!-- tend2:end -->

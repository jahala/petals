# petals audit, 2026-12-24

Audited at `a841b0f`, by the lead agent (Claude Opus 5.6), with all 69 open issues read. The fixes landed on the branch that carries this report, so the findings below describe the code before them.

## 1. Verdict

petals was on track as a product and off track as code. The check caught real brand mistakes and its specs were honest, but every reader of the brand existed several times over, so fixes landed in one copy and faults lived on in the others. That is why issues arrived faster than they closed. The engine is now one package with one reader for each thing, and the faults that came from the duplication are fixed.

## 2. Scoreboard

| | Before | After |
|---|---|---|
| Engine | 12 scripts in bash, awk and Python, 4,570 lines | 1 Python package, 5,037 lines, with the new rules and commands the issues asked for |
| Largest file | `check.sh`, 1,208 lines | `page.py`, 477 lines |
| Readers of the colour table | 4 | 1 |
| Full test run on this Mac | 5 min 26 s, one spec at a time | about 30 s, eight at a time |
| Spec files | 54, all that ran passed | 54, all that ran passed, one of them running 57 unit tests. Four judge a generated brand book and run only where one exists |
| Rules held by a machine | shell syntax | shell and Python lint, import direction, effects at the edge, guides that name real commands |
| Governing docs | architecture | architecture, engineering, decisions, a brief for agents |
| CI | 41 runs, 3 failures, 1 of them on master | the same workflow, with ruff added |

## 3. Findings, by who gets hurt

All are CONFIRMED on `a841b0f`, by running the case or reading the exact lines. The fixes for 1 to 8 and 11 are held by tests. 9 and 10 are guides, where a test holds only that the commands and files they name exist.

1. **A brand could pass one command and fail another.** `check.sh`, `export-tokens.sh`, `marks.py` and `apply-overrides.sh` each parsed `colors.md` with their own patterns. An `oklch()` brand lost its light colours from `tokens.css` with exit 0 (#54), while the check judged pages against a palette without its primary. Fix: `brand.py` is the only reader.
2. **"Could not judge" looked like a verdict.** A missing brand or file exited 1, the code for "errors found" (#84). A family brand with no product chosen was judged by the umbrella, silently (#46). A mistyped `--product` was accepted. Fix: one set of exit codes, and petals asks when it does not know.
3. **Tailwind pages passed unread.** `bg-red-500` and `p-[13px]` were never judged (#43), and neither was `color: red` in any file. Fix: utility classes and colour names are read like CSS.
4. **Small text at 3:1 passed as "labels"**, below WCAG AA (#60). Fix: the class depends on size.
5. **A fetch could leave a mixed brand behind.** Files the brand had dropped stayed, and the last fallback asked for a fixed list of 7 files, without layout, components or products (#12). Fix: git only, and leftovers go to the trash.
6. **Overrides said "applied" when nothing changed** (#11, #38). Fix: each key is applied, or skipped with the reason.
7. **Absence checks passed when the check had crashed** (#87), so several specs could not fail. Fix: `n` needs a finished report.
8. **`petals marks` worked for plotplot only.** It assumed the prefix, the dark selector (#91) and a numbered section of `DESIGN.md` that the template uses for something else. Fix: all three are read from the brand.
9. **The brand book guide never said to write the fingerprint the check looks for**, so every new book counted as out of date. Fix: the guide says how.
10. **The guides described work by hand that petals does**, 1,000 words in the colour guide alone, all of it paid for in agent context. Fix: guides now say what findings mean and what stays with the agent.
11. **A repository could run its own command through `petals drift`.** The drift script handed `.petalsrc`'s source to `git ls-remote` as it stood, so a source starting with `--upload-pack=` was read as an option. Released v0.2.0 has this. It ranks last because it needs a clone whose origin is a folder on the same machine: with a GitHub address over https the command did not run. While fixing it, the new fetch also turned out to follow links in a brand folder and copy in the files they point to. Fix: a source is never an option, and links are named and left out.

## 4. What is good, and has to stay

- The gate reads its rules from the base of a change, so a change cannot loosen them.
- The specs run the real command on real pages, with sources and dates recorded. That made a full rewrite safe.
- The control page trips every rule, so a rule cannot die quietly.
- Findings say what to do, usually with the right value.
- petals installs nothing.

## 5. How the rewrite was checked

The old and the new check ran on 112 pages, 92 of them from 19 other projects on this Mac, against the same brand. Every kind of difference was traced to its source line. The new check stopped reporting old false alarms: environment variables read as product names, an issue number read as a colour, sums inside `calc()`, and script data read as copy. It started reporting spacing, breakpoints and copied tokens the old one had skipped. One real loss turned up, em dashes in meta descriptions, and was fixed. Tokens, marks and generated systems match the old output except for the additions the issues asked for.

## 6. What remains

| Gap | Who | Done when |
|---|---|---|
| Inventing a brand (#5, #6) | An agent can start | `/petals init` in a project with no brand ends with a brand the owner chose from three drafts |
| Does the skill change what agents build? (#23) | Parked by the owner | A fixed task, run with and without petals, graded by the check |
| Family report and carrying a change through (#1, #2) | An agent can start | One command lists every product's brand version and failing pages |
| A baseline for existing projects (#24) | An agent can start | A project with old findings can turn the gate on, and the list can only shrink |
| Palette distance (#14, #95) | An agent can start | Two accents people cannot tell apart are named |
| Brand release in one step (#48) | An agent can start | A tag cannot disagree with its version or tokens |
| Generic-look rules, hook installer, graft seam (#8, #9, #10) | An agent can start | As each issue says |
| 22 open checks on the map name no spec that could prove them | An agent can start | Each names its own spec, or leaves the map |
| Consumers on older versions | Each project, when it moves | See the pull request for the new commands |

## 7. Decisions for the owner

| Question | If you say nothing |
|---|---|
| Release this as 0.3.0? Projects that pin 0.2.0 change commands when they move | It stays unreleased on master |

## 8. Looked at and refuted

- **The review server is reachable from the network.** It listens on 127.0.0.1 only.
- **Deleted specs hide failures.** The history holds eight. Two were renamed and five lost their subject in this change; `try-font` went with its command, on the owner's word.
- **The new check invents spacing findings.** The extra ones are real: `padding: 3px 10px` on a 4px scale, which the old one skipped on some lines.

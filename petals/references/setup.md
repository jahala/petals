# Where petals lives

petals has two pieces, each with its own life:

| Piece | What it is | Where it lives | Changes when |
|-------|-----------|---------------|-----------|
| **Skill folder** | SKILL.md, the `petals` command, references, templates | Your agent's skills folder | petals improves |
| **Brand folder** | `.brand/`: colors, typography, voice, identity, layout, components | The project's root | the brand changes |

Never put `.brand/` inside the skill folder, and never copy petals into a project that only uses it from an agent.

## Install (once per machine)

The skill is the inner `petals/` folder of the repository. Link it, so it stays current with the clone:

```bash
git clone https://github.com/jahala/petals
ln -s "$PWD/petals/petals" ~/.claude/skills/petals          # the skill
ln -s "$PWD/petals/petals/bin/petals" ~/.local/bin/petals   # the command, in a folder on your PATH
```

| Agent | Skills folder |
|----------|-------------|
| Claude Code | `~/.claude/skills/` |
| Codex CLI | `~/.codex/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| Codex, OpenCode and Gemini together | `~/.agents/skills/` |

The agent finds `SKILL.md` when a session starts. No project needs any setup. `petals lint-skills [folder]` names every skill an agent would drop without a word: one with no description, one whose name differs from its folder, or one no always-on instruction (AGENTS.md, CLAUDE.md) mentions.

petals needs python3 (3.9 or later) and git, and nothing else.

## Where the command finds things

`petals` finds the project by walking up from the file it judges, or from the folder you are in, to the nearest `.petalsrc` or `.brand/`. When `petals` is not on the PATH, call it as `bin/petals` in the folder that holds SKILL.md.

## In CI

A CI job clones petals at a version tag and runs `petals gate`; `references/guardrails.md` has the job. A repository that has to keep its own copy takes one with `petals vendor <repository>` from a clean petals checkout. That stamps the copy with a `VERSION` file: the commit, its tag and a checksum for each file. In that repository's CI, `petals/bin/petals vendor --check .` fails when somebody edited the copy by hand.

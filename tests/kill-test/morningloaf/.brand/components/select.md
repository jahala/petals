# Select: contract

Picks one of several known choices.

## Home

| File | Class | Covers |
|------|-------|--------|
| src/controls.css | .input | select |

## Owns and does not own

- Owns: its border, its arrow, every state.
- Does not own: its width, its label, its choices.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A bordered box on the page's colour | --morningloaf-bg, --morningloaf-text, --morningloaf-text-soft, --morningloaf-stroke-hairline, --morningloaf-radius-sm |
| hover | The border darkens | --morningloaf-text |
| focus visible | An outline on the border | --morningloaf-stroke-emphasis, --morningloaf-primary |
| invalid | The border turns to the error colour, with an outline to match; the message says what to do | --morningloaf-error, --morningloaf-stroke-hairline |
| disabled | Quiet fill and border; still readable | --morningloaf-surface, --morningloaf-border, --morningloaf-text-soft |

## Rules

1. It has a visible `<label>`, like an input.
2. For two to five choices use radios, so people see them all.

## Verification

| Rule | Held by |
|------|---------|
| 1 | `petals check` (access) |
| 2 | Gap: a person looks; no test holds this yet |

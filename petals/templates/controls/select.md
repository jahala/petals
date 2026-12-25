# Select: contract

Picks one of several known choices.

## Home

| File | Class | Covers |
|------|-------|--------|
| {{HOME}} | .input | select |

## Owns and does not own

- Owns: its border, its arrow, every state.
- Does not own: its width, its choices, its label. The field contract has the last one.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A bordered box on the page's colour | --p-bg, --p-text, --p-text-soft, --p-stroke-hairline, --p-radius-sm |
| hover | The border darkens | --p-text |
| focus visible | An outline on the border; a wrong value keeps the error colour, and the outline grows | --p-stroke-emphasis, --p-{{FOCUS}} |
| invalid | The border turns to the error colour, with an outline to match; the message says what to do | --p-error, --p-stroke-hairline |
| disabled | Quiet fill and border; still readable | --p-surface, --p-border, --p-text-soft |

## Rules

1. It has a visible `<label>`, like an input.
2. For two to five choices use radios, so people see them all.

## Verification

| Rule | Held by |
|------|---------|
| 1 | `petals check` (access) |
| 2 | Gap: a person looks; no test holds this yet |

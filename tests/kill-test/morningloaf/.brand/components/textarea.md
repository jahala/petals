# Textarea: contract

Takes text of more than one line.

## Home

| File | Class | Covers |
|------|-------|--------|
| src/controls.css | .input | textarea |

## Owns and does not own

- Owns: its border, its least height, every state.
- Does not own: its width, its label, its message.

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
2. It grows downward only, so a page never scrolls sideways.

## Verification

| Rule | Held by |
|------|---------|
| 1 | `petals check` (access) |
| 2 | Gap: a person looks; no test holds this yet |

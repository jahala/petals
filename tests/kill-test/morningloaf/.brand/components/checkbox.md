# Checkbox: contract

Turns one thing on or off when the form is sent, or picks any number from a list.

## Home

| File | Class | Covers |
|------|-------|--------|
| src/controls.css | .check | input[type=checkbox] |

## Owns and does not own

- Owns: its box, its tick, every state.
- Does not own: its label and the space beside it.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A bordered square on the page's colour | --morningloaf-bg, --morningloaf-text-soft, --morningloaf-stroke-emphasis |
| hover | The border darkens | --morningloaf-text |
| active | It fills with the border colour | --morningloaf-border |
| checked | Filled, with a tick | --morningloaf-primary, --morningloaf-on-primary |
| focus visible | An outline outside the control | --morningloaf-stroke-emphasis, --morningloaf-primary |
| disabled | Quiet fill and border; still readable | --morningloaf-surface, --morningloaf-border, --morningloaf-text-soft |

## Rules

1. The label is a `<label>` and can be clicked.
2. It says what being ticked means: "Send me the weather", never "Do not send".

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | Gap: a person looks; no test holds this yet |

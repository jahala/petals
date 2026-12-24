# Radio: contract

Picks one of a few choices, all in sight.

## Home

| File | Class | Covers |
|------|-------|--------|
| src/controls.css | .radio | input[type=radio] |

## Owns and does not own

- Owns: its ring, its dot, every state.
- Does not own: its label and the space beside it.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A bordered circle on the page's colour | --holdfast-bg, --holdfast-text-soft, --holdfast-stroke-emphasis |
| hover | The border darkens | --holdfast-text |
| active | It fills with the border colour | --holdfast-border |
| checked | Filled, with a dot | --holdfast-primary, --holdfast-on-primary |
| focus visible | An outline outside the control | --holdfast-stroke-emphasis, --holdfast-primary |
| disabled | Quiet fill and border; still readable | --holdfast-surface, --holdfast-border, --holdfast-text-soft |

## Rules

1. Radios stand in a `<fieldset>` whose `<legend>` asks the question.
2. One is chosen from the start, unless choosing for the reader would mislead.

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | Gap: a person looks; no test holds this yet |

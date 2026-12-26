# Radio: contract

Picks one of a few choices, all in sight.

## Home

| File | Class | Covers |
|------|-------|--------|
| {{HOME}} | .radio | input[type=radio] |

## Owns and does not own

- Owns: its ring, its dot, every state.
- Does not own: its label and the space beside it. The field contract has those: `.choice`.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A bordered circle on the page's colour | --p-bg, --p-text-soft, --p-stroke-emphasis |
| hover | The border darkens | --p-text |
| active | It fills with the border colour | --p-border |
| checked | Filled, with a dot | --p-primary, --p-on-primary |
| focus visible | An outline outside the control | --p-stroke-emphasis, --p-{{FOCUS}} |
| disabled | Quiet fill and border; still readable | --p-surface, --p-border, --p-text-soft |

## Rules

1. Radios stand in a `<fieldset>` whose `<legend>` asks the question.
2. One is chosen from the start, unless choosing for the reader would mislead.

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | Gap: a person looks; no test holds this yet |

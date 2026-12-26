# Toggle: contract

Turns something on or off at once, with nothing to send.

## Home

| File | Class | Covers | Needs |
|------|-------|--------|-------|
| {{HOME}} | .toggle | input[role=switch], input[type=checkbox] | role=switch |

## Owns and does not own

- Owns: its track, its knob, every state.
- Does not own: its label and the space beside it. The field contract has those: `.choice`.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A bordered track, the knob to the left | --p-bg, --p-text-soft, --p-stroke-emphasis |
| hover | The border darkens | --p-text |
| active | It fills with the border colour | --p-border |
| checked | Filled, the knob to the right | --p-primary, --p-on-primary |
| focus visible | An outline outside the control | --p-stroke-emphasis, --p-{{FOCUS}} |
| disabled | Quiet fill and border; still readable | --p-surface, --p-border, --p-text-soft |

## Rules

1. It is `<input type="checkbox" role="switch">`, so it is read out as a switch.
2. Use it only when the change takes effect at once. In a form with a button, use a checkbox.

## Verification

| Rule | Held by |
|------|---------|
| 1 | `petals check`, by the Needs column |
| 2 | Gap: a person looks; no test holds this yet |

# Toggle: contract

Turns something on or off at once, with nothing to send.

## Home

| File | Class | Covers |
|------|-------|--------|
| src/controls.css | .toggle | input[role=switch], input[type=checkbox] |

## Owns and does not own

- Owns: its track, its knob, every state.
- Does not own: its label and the space beside it.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A bordered track, the knob to the left | --holdfast-bg, --holdfast-text-soft, --holdfast-stroke-emphasis |
| hover | The border darkens | --holdfast-text |
| active | It fills with the border colour | --holdfast-border |
| checked | Filled, the knob to the right | --holdfast-primary, --holdfast-on-primary |
| focus visible | An outline outside the control | --holdfast-stroke-emphasis, --holdfast-primary |
| disabled | Quiet fill and border; still readable | --holdfast-surface, --holdfast-border, --holdfast-text-soft |

## Rules

1. It is `<input type="checkbox" role="switch">`, so it is read out as a switch.
2. Use it only when the change takes effect at once. In a form with a button, use a checkbox.

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | Gap: a person looks; no test holds this yet |

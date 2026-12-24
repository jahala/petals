# Input: contract

Takes one line of text.

## Home

| File | Class | Covers |
|------|-------|--------|
| src/controls.css | .input | input[type=text], input[type=email], input[type=search], input[type=password], input[type=url], input[type=tel], input[type=number], input[type=date] |

## Owns and does not own

- Owns: its border, its padding, every state.
- Does not own: its width, its label, its message.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A bordered box on the page's colour | --holdfast-bg, --holdfast-text, --holdfast-text-soft, --holdfast-stroke-hairline, --holdfast-radius-sm |
| hover | The border darkens | --holdfast-text |
| focus visible | An outline on the border | --holdfast-stroke-emphasis, --holdfast-primary |
| invalid | The border turns to the error colour, with an outline to match; the message says what to do | --holdfast-error, --holdfast-stroke-hairline |
| disabled | Quiet fill and border; still readable | --holdfast-surface, --holdfast-border, --holdfast-text-soft |

## Rules

1. Every input has a visible `<label>`. A placeholder is an example, never the label.
2. An input is as wide as what goes in it: a year is not as wide as a name.
3. `aria-invalid="true"` comes with a message that says how to fix it, tied by `aria-describedby`.

## Verification

| Rule | Held by |
|------|---------|
| 1 | `petals check` (access) |
| 2 | Gap: a person looks; no test holds this yet |
| 3 | Gap: a person looks; no test holds this yet |

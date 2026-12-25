# Field: contract

A control with its name, a hint, and what is wrong with it. Also a set of choices, and so a filter.

## Home

| File | Class | Covers |
|------|-------|--------|
| {{HOME}} | .field, .label, .hint, .problem, .choices, .choice | label |

## Owns and does not own

- Owns: the order and the space between a name, its control and its message.
- Does not own: the control itself, and how wide it is.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A name above its control | --p-space-xs |
| hint | A quieter line under the control | --p-text-soft, --p-text-small |
| problem | A line in the error colour takes the place of the hint | --p-error, --p-text-small |
| choices | A `fieldset`, its name in a `legend`, and one row for each choice | --p-space-xl, --p-space-md |

## Rules

1. One control: `<div class="field">` holds a `<label class="label" for>`, the control, then a `.hint` or a `.problem`.
2. The control names its hint or problem in `aria-describedby`. A problem also sets `aria-invalid="true"`.
3. A problem says what to do: "Use four digits, like 1987", never "Invalid".
4. Several choices: `<fieldset class="field">` with a `<legend class="label">` and `.choices`. Each choice is `<label class="choice">` around its checkbox, radio or toggle.
5. A filter is a set of choices that acts at once: radios for one at a time, checkboxes for several.

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | `petals check` (access) that a wrong field has a message tied to it; a person looks at the hint |
| 3 | Gap: a person looks; no test holds this yet |
| 4 | Gap: a person looks; no test holds this yet |
| 5 | Gap: a person looks; no test holds this yet |

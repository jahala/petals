# Button: contract

Starts something: saves, sends, opens.

## Home

| File | Class | Covers |
|------|-------|--------|
| src/controls.css | .btn, .btn-second | button |

## Owns and does not own

- Owns: its padding, its corner, every state.
- Does not own: its width, its place, its words.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | Filled with the primary colour; .btn-second is outlined | --holdfast-primary, --holdfast-on-primary, --holdfast-radius-sm, --holdfast-stroke-hairline |
| hover | It lifts | --holdfast-shadow-lift |
| active | It sits down, without the lift | --holdfast-stroke-hairline |
| focus visible | An outline outside the control | --holdfast-stroke-emphasis, --holdfast-primary |
| disabled | Quiet fill and border, no lift | --holdfast-surface, --holdfast-border, --holdfast-text-soft |

## Rules

1. One `.btn` on a screen, for its main action. Every other action is `.btn .btn-second`.
2. The words say what happens: "Save the route", never "OK".
3. A link that goes somewhere is a link. Use `a.btn` only for the one step a page exists for.

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | Gap: a person looks; no test holds this yet |
| 3 | Gap: a person looks; no test holds this yet |

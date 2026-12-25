# Button: contract

Starts something: saves, sends, opens.

## Home

| File | Class | Covers |
|------|-------|--------|
| {{HOME}} | .btn, .btn-second, .btn-small | button |

## Owns and does not own

- Owns: its padding, its corner, every state.
- Does not own: its width, its place, its words.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | Filled with the primary colour; .btn-second is outlined, and .btn-small makes that one fit a row | --p-primary, --p-on-primary, --p-radius-sm, --p-stroke-hairline |
| hover | It lifts | --p-shadow-lift |
| active | It sits down, without the lift | --p-stroke-hairline |
| focus visible | An outline outside the control | --p-stroke-emphasis, --p-{{FOCUS}} |
| disabled | Quiet fill and border, no lift | --p-surface, --p-border, --p-text-soft |

## Rules

1. One `.btn` on a screen, for its main action. Every other action is `.btn .btn-second`.
2. In a list, the action on each row is `.btn .btn-second .btn-small`. Its name says which row: "Change Monday", in words or in `aria-label`.
3. The words say what happens: "Save the route", never "OK".
4. A link that goes somewhere is a link. Use `a.btn` only for the one step a page exists for.

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | Gap: a person looks; no test holds this yet |
| 3 | Gap: a person looks; no test holds this yet |
| 4 | Gap: a person looks; no test holds this yet |

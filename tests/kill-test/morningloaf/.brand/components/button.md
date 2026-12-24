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
| default | Filled with the primary colour; .btn-second is outlined | --morningloaf-primary, --morningloaf-on-primary, --morningloaf-radius-sm, --morningloaf-stroke-hairline |
| hover | It lifts | --morningloaf-shadow-lift |
| active | It sits down, without the lift | --morningloaf-stroke-hairline |
| focus visible | An outline outside the control | --morningloaf-stroke-emphasis, --morningloaf-primary |
| disabled | Quiet fill and border, no lift | --morningloaf-surface, --morningloaf-border, --morningloaf-text-soft |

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

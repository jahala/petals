# Link: contract

Goes somewhere, inside running text.

## Home

| File | Class | Covers |
|------|-------|--------|
| src/controls.css | .link |  |

## Owns and does not own

- Owns: its colour, its underline, every state.
- Does not own: its words.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | Underlined, in the colour for words that act | --morningloaf-primary |
| hover | The underline thickens | --morningloaf-stroke-emphasis |
| active | It takes the text colour | --morningloaf-text |
| focus visible | An outline outside the control | --morningloaf-stroke-emphasis, --morningloaf-primary |

## Rules

1. The words say where it goes, and never "click here".
2. It is always underlined in running text, since colour alone does not reach everyone.

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | Gap: a person looks; no test holds this yet |

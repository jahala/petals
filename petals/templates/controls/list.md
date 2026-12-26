# List: contract

Rows of one kind of thing, and what stands there when there are none.

## Home

| File | Class | Covers |
|------|-------|--------|
| {{HOME}} | .list, .list-end, .empty | table |

## Owns and does not own

- Owns: the space and the line between rows, and the place of what ends a row.
- Does not own: the words in a row, and whether a row opens something.

## States

`petals controls` shows each one, by day and by night.

| State | What changes | Tokens |
|-------|--------------|--------|
| default | A line under each row; what ends the row stands to the right | --p-space-sm, --p-stroke-hairline, --p-border |
| empty | `.empty` takes the place of the list | --p-space-xl, --p-space-sm |

## Rules

1. Things with values to compare are a `<table class="list">` with a `<thead>`. Things to go through are a `<ul class="list">`.
2. What a row is about comes first, in a `<th scope="row">` or a `<strong>`. Figures and the row's action take `.list-end`.
3. On a narrow screen a table with more columns than fit becomes a `<ul>`; the page never scrolls sideways.
4. An empty list says what will stand there and gives the first step as a button. A filter with no match says so, and offers to clear it.

## Verification

| Rule | Held by |
|------|---------|
| 1 | Gap: a person looks; no test holds this yet |
| 2 | Gap: a person looks; no test holds this yet |
| 3 | Gap: a person looks; no test holds this yet |
| 4 | Gap: a person looks; no test holds this yet |

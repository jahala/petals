# .petalsrc Format

`.petalsrc` is a YAML file at the project root. It records where the brand comes from, its version and what this project changes in it.

```yaml
brand:
  # The brand repository: an address git can clone, or a folder
  source: github.com/company/brand

  # The version tag this project pins (e.g., v1.2.0). petals fetch, with no
  # source of its own, brings this one
  version: v1.2.0

  # In a brand family: the product this project is, or - for the umbrella alone
  product: acme-cloud

  # What this project changes in the brand
  overrides:
    colors.primary: "#FFD700"
```

## Stages: mockups and production

A file is production unless `.petalsrc` declares its path a mockup:

```yaml
stages:
  mockup:
    - docs/designs/**
```

Content-truth findings (placeholder copy, 555 numbers, `example.com` addresses, John or Jane Doe, `href="#"`) are **errors** in production and **notes** in a mockup, where believable filler is how a design gets judged. Brand rules are the same in both stages. `petals check --stage mockup|production` overrides the configured stage. Text inside `<pre>`, inline `<code>` and comments is not copy, and in a markdown file neither are fenced code blocks or inline code: no rule judges quoted output.

## Overrides

`petals overrides` applies them after a fetch, and names each key it skipped with the reason.

| Key | What it changes |
|-----|---------|
| `colors.<role>` | The role's light colour in `colors.md`, with the ratios it is measured in, and wherever `DESIGN.md`, `components.md` and `layout.md` repeat it. The role is the token's name without the prefix: `primary`, `accent`, `text-soft`. |
| `typography.<role>` | The role's family in `typography.md`: `heading`, `body`, `code`. Its name in those three files follows, unless another role has the same family. |
| `voice.terms` | Extra forbidden terms, as a JSON list of `{"term", "reason", "use_instead"}`. They are added to the brand's own. |

A value wins over the brand at every update. `null` records that you thought about the key and take the brand's value.

## A project that already has findings

When petals comes to a project with pages of its own, a page touched for the first time would have to answer for everything already wrong in it. This lets a change through as long as it adds nothing:

```yaml
gate:
  known: pass
```

`petals gate` and the git hooks then judge the page as it was before the change too. An error it already had is a note, with the reason "there before this change". One more of the same is an error, and what was fixed cannot come back. A page that only moved keeps its record; a mockup that becomes a real page does not. There is no list to keep.

The default is `block`: whoever touches a page leaves it clean. Go back to it once the old findings are gone. `petals check <file>` always shows everything.

## Paths the gate skips

`petals gate` and the git hooks skip paths listed here:

```yaml
gate:
  exclude:
    - vendor/**
```

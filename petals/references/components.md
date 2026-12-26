# Component contracts

A contract says where a component is built, what it must show and which tokens it uses. Agents read it before they build UI, so a button is reused, never rebuilt. The check reads it too.

## Where contracts live

- In the project's brand: `.brand/components/<name>.md` for a component, `.brand/components/families/<family>.md` for a family.
- The blank forms are in `templates/components/component.md` and `templates/components/family.md`. Copy one, fill every `{{…}}`, and delete what does not apply.

## Before you build a control

1. Look in `.brand/components/` for a contract whose **Covers** column names the element you need (`button`, `input[type=checkbox]`, `select`).
2. If one exists, use the component from a **Home** file, with that row's **Class**. When there are several homes, use the one made for your kind of page. Do not write a new one, even a small one.
3. If none exists and the project will use the control more than once, write the contract first, then build the component at the home it names.

## A first set

A project with a brand and no controls yet can start from petals' own: button, input, textarea, select, checkbox, radio, toggle, link, the parts of a form (name, hint, problem, choices), a list with its empty state, and a status label.

```bash
petals controls --write src/controls.css
petals controls
```

The first command writes one stylesheet, built only from the brand's tokens, and a contract for each control that names it as the home. Neither may exist yet, and from then on both are the project's. When the brand has button or focus rules of its own, it prints each as a `LOOK` line: change the stylesheet where they differ. Load `tokens.css` first, then the stylesheet. In a component framework, wrap each class in one component and add that file as a second home in the contract. The second command opens a page of every state, by day and by night, made from the stylesheet as it is now. It exits 1 and names any state a contract promises and no rule draws.

## Writing a contract

- **Home** has one row per place the component is built: the file, the class a use carries, and the raw elements it replaces, as CSS selectors. Keep it to one unless different kinds of page need their own, such as a React component and a stylesheet class. The class of any home counts as a use. It may also stand on the element around the control, as on the `<label>` of a radio. **Covers** then still names the bare element (`input[type=radio]`): a selector with a class in it, `.nav a`, only tells people, and the check holds nothing by it. An optional **Needs** column lists the attributes every use must carry (`role=switch`); the check reports a use without one.
- **States** lists every state a user can meet: at least default, hover, focus visible, active and disabled for anything clickable. Each state names its tokens.
- **Tokens** names a token for every value. Use only tokens `tokens.css` defines; `petals tokens --check` fails on a contract that cites one it does not, and on a state that puts words in a colour `colors.md` calls decorative ("Success text" in `--acme-success`). A token with an opacity (`bg-primary/10`) is written `--acme-primary @ 10%`.
- **Rules** are numbered so a test, a review or a finding can cite them.
- **Verification** gives each rule the test that holds it, or `Gap:` and the reason. Gaps are expected early; hiding them is not.

## Families

Group components when they share rules: buttons, input fields, overlays. The family holds the rules every member keeps, the membership rule that decides where a new component goes, what members may vary in, and an adoption table that names each exception and its reason. A member's contract may add rules but never break the family's.

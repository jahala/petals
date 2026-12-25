# Recipes (things done rarely, so they stay instructions)

**A product frame.** Run the real command under a time limit with no terminal attached (`perl -e 'alarm 20; exec @ARGV' <command>`), in its human-readable format, and paste what it printed; never type a transcript. For a product that is a page, screenshot the real page in light and dark at desktop width and at phone width (under 520px). Title the frame with what ran, or "preview" while the product is still being built.

**A bed page.** Copy the brand's `.brand/reference/product.html` and change only its `swap:` spots: the bed's aliases in `:root` from its row in `colors.md` (its bloom; its word ink, or text with a bloom underline when it has none; the plate text ink or paper), its tiled mark, its place on the site plan in the direction sign, the hero and its frame, the proof band (four numbers counted from the repository at a named version, commit and date), its own sections, and the footer's identity column and current pill. Then run `petals check <page> --product <bed>`.

**Trying a heading face.** Load the face on a draft page and look. When the face has one weight and no italic, add `html{font-synthesis:none}` (`petals fix-typography <page>` does it) and set its own weight, or the browser fakes bold and italic; the check reports any rule that asks a face for what it lacks.

**A brand release.** In the brand's own repository, with nothing uncommitted: set the brand version in `identity.md`, run `petals tokens`, then `petals tokens --check`. Commit `identity.md`, `tokens.css` and `tokens.json` together, and tag that commit with the same number, `v1.16.0`. Projects pin the tag, so one that shipped wrong gets a new number and is never moved.

**Changing a brand that products use.** In the brand's own repository, edit the markdown file that owns the value, and search the other `.brand/` files and the reference pages for the old one. Run `petals tokens`, `petals tokens --check`, then `petals check` on every reference page. Make the release above, then the family report below: it lists what the change still has to reach.

**A family report: who is behind, and which pages fail.** Work in an empty folder, with the brand's address and a list of the products' repositories and live pages.

1. `petals fetch <brand repository> --target umbrella/.brand` brings the newest release.
2. In each product's repository, on a fresh copy of its main branch, run `petals drift`. It compares with the `source` in that product's own `.petalsrc`, so read that line too: a product that still names the brand's old repository can be current there and far behind here.
3. Save each live page to a file and run `petals check <file> --brand umbrella/.brand --product <name>`. A stylesheet the page links is not in the file; check it from the product's repository.
4. Report one line per product: the version it pins, the newest, and the result per page. A product without a page is "no page". In a product that is behind, `/petals update` brings the change.

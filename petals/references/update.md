# Keeping a fetched brand current

## Is there a newer brand?

`petals drift` compares the version in `.petalsrc` with the brand repository's own and prints one JSON line.

| Exit | Meaning | Say to the user |
|---|---|---|
| 0 | Current | Nothing |
| 1 | The brand moved on | Both versions, and that `/petals update` brings the new one |
| 2 | The source cannot be reached | That the local brand stays as it is, with the error |
| 3 | `.petalsrc` names no source | Run `/petals init --from <repo-url>` first |
| 4 | This project is ahead of the brand | Both versions, and that the brand may have been rolled back |

`/petals check` with no file does this too.

## /petals update

1. **Look.** Run `petals drift`. On exit 0, say the brand is current and stop. On 2, 3 or 4, say what the table says and stop.

2. **Judge the pages as they are.** Run `petals check` on the project's pages and shared stylesheets and keep the results, so step 6 can tell new findings from old ones.

3. **Fetch the new version.**
   ```bash
   petals fetch <source from .petalsrc>
   ```
   With no source, `petals fetch` brings the version `.petalsrc` pins, which is the old one here.

   The new files are complete before the first one is copied, so a failed download changes nothing. The project's own committed files, such as the product layer it owns, stay as they are. Files the brand dropped go to the trash. The JSON line names what was `kept`, `removed` and `left`. A file under `mixed` is an old copy that git tracks: the project now has part of two brands. Ask, take those files out of git with `git rm --cached`, and fetch again.

4. **Put the project's overrides back.**
   ```bash
   petals overrides
   ```
   It applies the `overrides` in `.petalsrc` and lists each key as applied, or skipped with the reason. Tell the user about every skipped key.

5. **Record and derive.** Write the fetched tag, `ref` in the JSON line, into `.petalsrc` as the version (a folder has only its `version`), then run `petals tokens`. If `.brand/book.html` exists, make it again (`references/book-guide.md`).

6. **Report what the update broke.** Run the checks from step 2 again and compare:
   ```
   Updated the brand from v1.2.0 to v1.3.0.
   Kept 1 override: colors.primary.
   3 files have new violations:
     src/components/Hero.tsx: 2 colour errors (the old primary, #4C5E3C)
   ```
   Name a page that failed before as an old finding, never as something the update broke. An update is finished when the project knows this, also when the answer is that nothing broke. The changed `.petalsrc` is the user's to commit.

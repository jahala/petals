# logo

Written for `tests/logo.spec.sh` on 2026-12-24.

- `waymark.svg`, `fern.svg`, `stamp.svg`: three candidates for the invented
  brand `fernway` (`../directions/set/lantern.json`): lines, two filled shapes,
  and one that brings its own ground.
- `heading.ttf`: Young Serif by the Young Serif Project Authors, cut down to the
  letters of "Fernway AVfjell" and the pair kerning. SIL Open Font License 1.1,
  stated in the file's own name table. Made with
  `pyftsubset <file> --text="Fernway AVfjell" --layout-features=kern --name-IDs='*' --no-hinting`.
- `old-kerning.ttf`: the same letters with their GPOS table replaced by a `kern`
  table of two pairs (A V -150, F e -40), the way older fonts store kerning.

The widths in `tests/unit/test_outlines.py` are HarfBuzz's, measured on these
two files.

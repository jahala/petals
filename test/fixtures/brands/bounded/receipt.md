# Receipt: Cove

What this brand was made from, and every value a rule changed.

## Brief

- job: undecided
- audience: undecided
- industry: undecided
- tagline: undecided
- website: undecided
- story: undecided
- tone: undecided
- avoid: undecided
- never: undecided

## Direction

```json
{
  "name": "Cove",
  "key": {
    "hex": "#2F86C4",
    "hold": "bounded",
    "within": 6
  },
  "accent": {
    "hue": 30
  },
  "page": {
    "day": "#F8FAFF",
    "night": "#101215"
  },
  "loudness": "balanced",
  "contrast": "standard",
  "shape": "soft",
  "density": "roomy",
  "faces": {
    "heading": "Bricolage Grotesque",
    "body": "Figtree",
    "code": "JetBrains Mono"
  }
}
```

## Look at these

- primary-text and info, light theme, measure 14.4; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and error, dark theme, measure 16.1; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and warning, dark theme, measure 16.7; under 20 people may take two colours for one. Show an icon, a mark or a word with them.

## Values

| Role | Theme | From | To | Why |
|---|---|---|---|---|
| seed | both | #2F86C4 | #2F86C4 | the owner's colour, hold bounded within 6 |
| primary | light | #2F86C4 | #2F86C4 | seed held bounded within 6; at 3.77:1 on bg it cannot carry words within the bound, so it keeps its role for fills and marks |
| primary | dark | #2F86C4 | #3389C7 | seed held bounded within 6; lightened from #2F86C4 to #3389C7 to reach the 4.5:1 reading floor on bg and surface (now 4.95:1 on bg, 1.10 from the seed) |
| primary-text | light | #2F86C4 | #1272AF | words in the primary colour take this shade of it, darkened to reach the 4.5:1 reading floor on bg and surface (now 4.96:1 on bg) |
| primary-text | dark | #3389C7 | #3389C7 | words in the primary colour use the primary itself in this theme (4.95:1 on bg) |
| on-primary | light | #1F2128 | #16181E | text on a primary fill: no neutral reaches 4.5:1 on the primary, so this shade is pushed to 4.50:1 |
| on-primary | dark |  | #101215 | text on a primary fill takes bg, 4.95:1 on the primary |
| accent | light | #D67F45 | #D67F45 | from wheel hue 30 at balanced chroma; dark enough for large type (#CA753A) people would call it another colour, so it stays this light, for fills and marks |
| accent | dark | #EA9258 | #EA9258 | from wheel hue 30 at balanced chroma; carries large type where it starts (7.82:1 on bg) |
| error | light |  | #96353F | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (6.99:1 on bg); nearest role accent at 29.40 |
| error | dark |  | #FFA9AC | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (10.29:1 on bg); nearest role accent at 16.13; sRGB holds 0.102 of the 0.130 chroma asked for at this lightness |
| warning | light |  | #6F5200 | turned +12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (6.98:1 on bg); nearest role error at 27.94; sRGB holds 0.094 of the 0.130 chroma asked for at this lightness |
| warning | dark |  | #EABD57 | turned +12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (10.64:1 on bg); nearest role accent at 16.71 |
| success | light |  | #347C33 | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (4.93:1 on bg); nearest role warning at 25.06 |
| success | dark |  | #76C074 | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (8.54:1 on bg); nearest role warning at 26.19 |
| info | light |  | #3951A0 | turned +12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (7.03:1 on bg); nearest role primary-text at 14.44 |
| info | dark |  | #ABC3FF | turned +12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (10.70:1 on bg); nearest role primary at 26.27; sRGB holds 0.089 of the 0.130 chroma asked for at this lightness |

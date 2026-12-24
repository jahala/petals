# Receipt: Morningloaf

What this brand was made from, and every value a rule changed.

## Brief

- job: Say how much of each bread to bake tomorrow, from what sold today and what the weather will be.
- audience: People who run a small bakery with two to six staff, reading a phone with flour on the screen at four in the morning
- industry: undecided
- tagline: undecided
- website: undecided
- story: undecided
- tone: plain, warm, neither loud nor quiet
- avoid: optimise (The owner named it as wrong for bakers), use undecided; AI (The owner named it as wrong for bakers), use undecided

## Direction

```json
{
  "name": "Morningloaf",
  "key": {
    "hue": 28
  },
  "loudness": "balanced",
  "neutrals": "warm",
  "contrast": "high",
  "shape": "soft",
  "density": "roomy",
  "faces": {
    "heading": "Besley",
    "body": "Atkinson Hyperlegible Next",
    "code": "Atkinson Hyperlegible Mono"
  }
}
```

## Look at these

- primary and error, light theme, measure 18.4; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary and warning, light theme, measure 18.7; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary and error, dark theme, measure 14.5; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary and warning, dark theme, measure 17.5; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and info, dark theme, measure 17.8; under 20 people may take two colours for one. Show an icon, a mark or a word with them.

## Values

| Role | Theme | From | To | Why |
|---|---|---|---|---|
| seed | both |  |  | no colour given; the primary comes from wheel hue 28 |
| text-soft | light | #6B6159 | #584F47 | darkened to reach the 7.0:1 reading floor on bg and surface (now 7.65:1 on bg) |
| primary | light | #A85929 | #853B00 | from wheel hue 28 at balanced chroma; darkened to reach the 7.0:1 reading floor on bg and surface (now 7.66:1 on bg) |
| primary | dark | #E89364 | #E89364 | from wheel hue 28 at balanced chroma; meets the 7.0:1 reading floor where it starts |
| on-primary | light |  | #FEF9F5 | text on a primary fill takes bg, 7.66:1 on the primary |
| on-primary | dark |  | #14110E | text on a primary fill takes bg, 7.87:1 on the primary |
| accent | light |  | #00769C | 180 degrees round from the primary at balanced chroma; meets the 4.5:1 large floor on bg and surface (4.93:1 on bg, 49.28 from the primary); sRGB holds 0.105 of the 0.120 chroma asked for at this lightness |
| accent | dark |  | #49B9E7 | 180 degrees round from the primary at balanced chroma; meets the 4.5:1 large floor on bg and surface (8.40:1 on bg, 47.37 from the primary) |
| error | light |  | #741325 | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.78:1 on bg); nearest role primary at 18.44 |
| error | dark |  | #FFAAAD | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.40:1 on bg); nearest role primary at 14.51; sRGB holds 0.100 of the 0.130 chroma asked for at this lightness |
| warning | light |  | #4D3800 | turned +12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.68:1 on bg); nearest role primary at 18.74; sRGB holds 0.073 of the 0.130 chroma asked for at this lightness |
| warning | dark |  | #EABD57 | turned +12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.67:1 on bg); nearest role primary at 17.54 |
| success | light |  | #0E5E12 | at the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (7.64:1 on bg); nearest role warning at 24.59 |
| success | dark |  | #76C074 | at the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (8.57:1 on bg); nearest role warning at 26.19 |
| info | light |  | #21347F | turned +12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.78:1 on bg); nearest role accent at 27.39 |
| info | dark |  | #ABC3FF | turned +12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.73:1 on bg); nearest role accent at 17.76; sRGB holds 0.089 of the 0.130 chroma asked for at this lightness |

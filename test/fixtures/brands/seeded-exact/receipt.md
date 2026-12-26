# Receipt: quince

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
  "name": "quince",
  "key": {
    "hex": "#F2B705",
    "hold": "exact"
  },
  "accent": {
    "hex": "#7A1F4B"
  },
  "page": {
    "day": "#FFE3D6",
    "night": "#2B1024"
  },
  "loudness": "loud",
  "contrast": "standard",
  "shape": "round",
  "density": "roomy",
  "faces": {
    "heading": "Anton",
    "body": "Lora",
    "code": "Space Mono"
  }
}
```

## Look at these

- primary-text and warning, light theme, measure 12.9; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary and warning, dark theme, measure 14.0; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary-text and warning, dark theme, measure 14.0; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- error and warning, dark theme, measure 18.1; under 20 people may take two colours for one. Show an icon, a mark or a word with them.

## Values

| Role | Theme | From | To | Why |
|---|---|---|---|---|
| seed | both | #F2B705 | #F2B705 | the owner's colour, hold exact |
| primary | light | #F2B705 | #F2B705 | seed held exact; at 1.49:1 on bg it cannot carry words, so it keeps its role for fills and marks |
| primary | dark | #F2B705 | #F2B705 | seed held exact; it meets the 4.5:1 reading floor on bg and surface as it is (9.61:1 on bg) |
| primary-text | light | #F2B705 | #856300 | words in the primary colour take this shade of it, darkened to reach the 4.5:1 reading floor on bg and surface (now 4.55:1 on bg) |
| primary-text | dark | #F2B705 | #F2B705 | words in the primary colour use the primary itself in this theme (9.61:1 on bg) |
| on-primary | light |  | #2E1D15 | text on a primary fill takes text, 8.87:1 on the primary |
| on-primary | dark |  | #2B1024 | text on a primary fill takes bg, 9.61:1 on the primary |
| accent | light | #7A1F4B | #7A1F4B | the direction's own colour (8.10:1 on bg, 62.70 from the primary) |
| accent | dark | #7A1F4B | #7A1F4B | the direction's own colour (1.77:1 on bg, 62.70 from the primary) |
| error | light |  | #B93F33 | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (4.50:1 on bg); nearest role accent at 22.59 |
| error | dark |  | #FF7F6E | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (7.08:1 on bg); nearest role primary at 30.07 |
| warning | light |  | #7D4500 | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (6.32:1 on bg); nearest role primary-text at 12.86; sRGB holds 0.104 of the 0.160 chroma asked for at this lightness |
| warning | dark |  | #FFB06B | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (9.71:1 on bg); nearest role primary at 13.97; sRGB holds 0.126 of the 0.160 chroma asked for at this lightness |
| success | light |  | #107A18 | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (4.51:1 on bg); nearest role primary-text at 27.05 |
| success | dark |  | #66C464 | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (8.02:1 on bg); nearest role primary at 30.45 |
| info | light |  | #1C67C3 | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (4.56:1 on bg); nearest role accent at 43.21 |
| info | dark |  | #70ADFF | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (7.58:1 on bg); nearest role success at 47.40; sRGB holds 0.135 of the 0.160 chroma asked for at this lightness |

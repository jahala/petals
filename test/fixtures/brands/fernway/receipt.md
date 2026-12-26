# Receipt: fernway

What this brand was made from, and every value a rule changed.

## Brief

- job: Plan a long walk so that the day fits the light, the weather and the legs.
- audience: People who walk alone in the hills
- industry: undecided
- tagline: undecided
- website: undecided
- story: undecided
- tone: calm, plain, never in a hurry
- avoid: conquer (The hill is not an opponent), use walk
- never: undecided

## Direction

```json
{
  "name": "fernway",
  "key": {
    "hue": 45
  },
  "accent": {
    "hue": 225
  },
  "page": {
    "day": "#FEF9F5"
  },
  "loudness": "loud",
  "contrast": "standard",
  "shape": "round",
  "density": "roomy",
  "faces": {
    "heading": "Young Serif",
    "body": "Figtree",
    "code": "DM Mono"
  }
}
```

## Look at these

- primary-text and warning, light theme, measure 13.0; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and info, light theme, measure 16.3; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary and warning, dark theme, measure 13.9; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary-text and warning, dark theme, measure 13.9; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and info, dark theme, measure 13.4; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- error and warning, dark theme, measure 18.1; under 20 people may take two colours for one. Show an icon, a mark or a word with them.

## Values

| Role | Theme | From | To | Why |
|---|---|---|---|---|
| seed | both |  |  | no colour given; the primary comes from wheel hue 45 |
| bg | dark | #FEF9F5 | #14110E | no night page given; a dark page in the hue of the day page |
| primary | light | #FABB00 | #FABB00 | from wheel hue 45 at loud chroma; dark enough for words (#8C6700) people would call it another colour, so it stays this light, for fills and marks; sRGB holds 0.170 of the 0.235 chroma asked for at this lightness |
| primary | dark | #FABB00 | #FABB00 | from wheel hue 45 at loud chroma; carries words where it starts (10.91:1 on bg); sRGB holds 0.170 of the 0.235 chroma asked for at this lightness |
| primary-text | light | #FABB00 | #8C6700 | words in the primary colour take this shade of it, darkened to reach the 4.5:1 reading floor on bg and surface (now 4.95:1 on bg) |
| primary-text | dark | #FABB00 | #FABB00 | words in the primary colour use the primary itself in this theme (10.91:1 on bg) |
| on-primary | light |  | #26201B | text on a primary fill takes text, 9.33:1 on the primary |
| on-primary | dark |  | #14110E | text on a primary fill takes bg, 10.91:1 on the primary |
| accent | light | #3C6AD3 | #3C6AD3 | from wheel hue 225 at loud chroma; carries large type where it starts (4.79:1 on bg) |
| accent | dark | #7FA9FF | #7FA9FF | from wheel hue 225 at loud chroma; carries large type where it starts (8.08:1 on bg); sRGB holds 0.133 of the 0.170 chroma asked for at this lightness |
| error | light |  | #BD4235 | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (5.03:1 on bg); nearest role primary-text at 27.51 |
| error | dark |  | #FF7F6E | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (7.63:1 on bg); nearest role primary at 30.40 |
| warning | light |  | #834800 | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (6.94:1 on bg); nearest role primary-text at 13.04; sRGB holds 0.108 of the 0.160 chroma asked for at this lightness |
| warning | dark |  | #FFB06B | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (10.46:1 on bg); nearest role primary at 13.95; sRGB holds 0.126 of the 0.160 chroma asked for at this lightness |
| success | light |  | #177E1C | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (4.97:1 on bg); nearest role primary-text at 27.67 |
| success | dark |  | #66C464 | at the hue of its meaning; meets the 4.5:1 reading floor on bg and surface (8.64:1 on bg); nearest role primary at 31.60 |
| info | light |  | #005A8F | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (7.02:1 on bg); nearest role accent at 16.32; sRGB holds 0.112 of the 0.160 chroma asked for at this lightness |
| info | dark |  | #8DCBFF | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 4.5:1 reading floor on bg and surface (10.86:1 on bg); nearest role accent at 13.38; sRGB holds 0.097 of the 0.160 chroma asked for at this lightness |

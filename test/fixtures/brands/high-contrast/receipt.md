# Receipt: tarn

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
  "name": "tarn",
  "key": {
    "hex": "#2B59C3",
    "hold": "flexible"
  },
  "accent": {
    "hex": "#8C2F00",
    "night": "#FFB38A"
  },
  "page": {
    "day": "#FFFFFF",
    "night": "#000000"
  },
  "loudness": "balanced",
  "contrast": "high",
  "shape": "sharp",
  "density": "compact",
  "faces": {
    "heading": "IBM Plex Sans",
    "body": "IBM Plex Sans",
    "code": "IBM Plex Mono"
  }
}
```

## Look at these

- primary and info, light theme, measure 16.9; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and error, light theme, measure 12.2; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary and info, dark theme, measure 18.4; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and error, dark theme, measure 16.5; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and warning, dark theme, measure 18.1; under 20 people may take two colours for one. Show an icon, a mark or a word with them.

## Values

| Role | Theme | From | To | Why |
|---|---|---|---|---|
| seed | both | #2B59C3 | #2B59C3 | the owner's colour, hold flexible |
| text-soft | light | #636363 | #535353 | darkened to reach the 7.0:1 reading floor on bg and surface (now 7.69:1 on bg) |
| primary | light | #2B59C3 | #1F4BB4 | seed held flexible; darkened from #2B59C3 to #1F4BB4 to reach the 7.0:1 reading floor on bg and surface (now 7.71:1 on bg, 4.80 from the seed) |
| primary | dark | #2B59C3 | #6A9AFF | seed held flexible; lightened from #2B59C3 to #6A9AFF to reach the 7.0:1 reading floor on bg and surface (now 7.68:1 on bg, 23.89 from the seed); sRGB holds 0.158 of the 0.174 chroma asked for at this lightness |
| on-primary | light |  | #FFFFFF | text on a primary fill takes bg, 7.71:1 on the primary |
| on-primary | dark |  | #000000 | text on a primary fill takes bg, 7.68:1 on the primary |
| accent | light | #8C2F00 | #8C2F00 | the direction's own colour (8.33:1 on bg, 52.19 from the primary) |
| accent | dark | #FFB38A | #FFB38A | the direction's own colour (12.07:1 on bg, 47.51 from the primary) |
| error | light |  | #92323D | turned -12 degrees from the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (7.65:1 on bg); nearest role accent at 12.20 |
| error | dark |  | #F1878D | turned -12 degrees from the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (8.59:1 on bg); nearest role accent at 16.47 |
| warning | light |  | #6B4F00 | turned +12 degrees from the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (7.65:1 on bg); nearest role accent at 21.13; sRGB holds 0.091 of the 0.130 chroma asked for at this lightness |
| warning | dark |  | #D0A43A | turned +12 degrees from the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (9.05:1 on bg); nearest role accent at 18.08 |
| success | light |  | #136116 | at the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (7.64:1 on bg); nearest role warning at 23.87 |
| success | dark |  | #76C074 | at the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (9.56:1 on bg); nearest role warning at 25.01 |
| info | light |  | #004169 | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.71:1 on bg); nearest role primary at 16.87; sRGB holds 0.090 of the 0.130 chroma asked for at this lightness |
| info | dark |  | #8DCBFF | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (12.12:1 on bg); nearest role primary at 18.40; sRGB holds 0.097 of the 0.130 chroma asked for at this lightness |

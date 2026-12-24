# Receipt: Holdfast

What this brand was made from, and every value a rule changed.

## Brief

- job: Show who is on watch, who can reach the boat in time, and where there is a gap this week.
- audience: Volunteer lifeboat crews of ten to thirty people. Some of the crew are over sixty, and it is read outdoors.
- industry: undecided
- tagline: undecided
- website: undecided
- story: undecided
- tone: calm, plain, technical, never like a game or an advert
- avoid: hero (The owner says it would be wrong for these people), use crew

## Direction

```json
{
  "name": "Holdfast",
  "key": {
    "hue": 225
  },
  "loudness": "quiet",
  "neutrals": "warm",
  "contrast": "high",
  "shape": "sharp",
  "density": "roomy",
  "faces": {
    "heading": "Besley",
    "body": "Radio Canada",
    "code": "Red Hat Mono"
  }
}
```

## Look at these

- primary and info, light theme, measure 11.4; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- error and warning, light theme, measure 15.4; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- primary and info, dark theme, measure 11.6; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- accent and warning, dark theme, measure 11.3; under 20 people may take two colours for one. Show an icon, a mark or a word with them.
- error and warning, dark theme, measure 12.9; under 20 people may take two colours for one. Show an icon, a mark or a word with them.

## Values

| Role | Theme | From | To | Why |
|---|---|---|---|---|
| seed | both |  |  | no colour given; the primary comes from wheel hue 225 |
| text-soft | light | #6B6159 | #584F47 | darkened to reach the 7.0:1 reading floor on bg and surface (now 7.65:1 on bg) |
| primary | light | #5D719B | #3D5078 | from wheel hue 225 at quiet chroma; darkened to reach the 7.0:1 reading floor on bg and surface (now 7.67:1 on bg) |
| primary | dark | #94ABD8 | #94ABD8 | from wheel hue 225 at quiet chroma; meets the 7.0:1 reading floor where it starts |
| on-primary | light |  | #FEF9F5 | text on a primary fill takes bg, 7.67:1 on the primary |
| on-primary | dark |  | #14110E | text on a primary fill takes bg, 8.13:1 on the primary |
| accent | light |  | #816A3C | 180 degrees round from the primary at quiet chroma; meets the 4.5:1 large floor on bg and surface (4.95:1 on bg, 34.12 from the primary) |
| accent | dark |  | #C0A878 | 180 degrees round from the primary at quiet chroma; meets the 4.5:1 large floor on bg and surface (8.16:1 on bg, 31.31 from the primary) |
| error | light |  | #64262C | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.82:1 on bg); nearest role accent at 29.24 |
| error | dark |  | #F9ADAF | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.41:1 on bg); nearest role accent at 20.30 |
| warning | light |  | #5B3000 | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.75:1 on bg); nearest role error at 15.36; sRGB holds 0.083 of the 0.090 chroma asked for at this lightness |
| warning | dark |  | #EFB788 | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.57:1 on bg); nearest role accent at 11.34 |
| success | light |  | #195C38 | turned +12 degrees from the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (7.64:1 on bg); nearest role accent at 25.35 |
| success | dark |  | #7BBC92 | turned +12 degrees from the hue of its meaning; meets the 7.0:1 reading floor on bg and surface (8.47:1 on bg); nearest role accent at 20.92 |
| info | light |  | #003E64 | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.72:1 on bg); nearest role primary at 11.43 |
| info | dark |  | #91CBFB | turned -12 degrees from the hue of its meaning, 0.08 further from the background in lightness; meets the 7.0:1 reading floor on bg and surface (10.87:1 on bg); nearest role primary at 11.59 |

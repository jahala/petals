# Brand Colors: Holdfast

<!-- petals wrote this brand; receipt.md says from what. A line marked generated is a choice petals made: put your own value in its place and delete the mark. -->

## Primary Palette

| Role | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| Primary | #3D5078 | rgb(61,80,120) | undecided | The one main action on a screen, links and selected states | <!-- generated -->
| Accent | #816A3C | rgb(129,106,60) | undecided | The one thing to look at that is not an action; type from 24px, marks and fills | <!-- generated -->
| Text | #27201B | rgb(39,32,27) | undecided | Headings and body | <!-- generated -->
| Text (soft) | #584F47 | rgb(88,79,71) | undecided | Secondary copy and captions | <!-- generated -->
| Background | #FEF9F5 | rgb(254,249,245) | undecided | Page background | <!-- generated -->
| Surface | #F5EFE9 | rgb(245,239,233) | undecided | Cards and panels | <!-- generated -->
| Border | #DBD2CB | rgb(219,210,203) | undecided | Dividers and outlines | <!-- generated -->
| On primary | #FEF9F5 | rgb(254,249,245) | undecided | Text and icons on a primary fill | <!-- generated -->

## Semantic Roles

| Role | Hex | Usage |
|------|-----|-------|
| Error | #64262C | Something failed or will be lost | <!-- generated -->
| Success | #195C38 | Something worked | <!-- generated -->
| Warning | #5B3000 | Something needs care | <!-- generated -->
| Info | #003E64 | Something to know | <!-- generated -->

## Light / Dark Mode Variants

| Role | Light | Dark |
|------|-------|------|
| Primary | #3D5078 | #94ABD8 | <!-- generated -->
| Accent | #816A3C | #C0A878 | <!-- generated -->
| Text | #27201B | #F2E9E2 | <!-- generated -->
| Text (soft) | #584F47 | #BAAFA6 | <!-- generated -->
| Background | #FEF9F5 | #14110E | <!-- generated -->
| Surface | #F5EFE9 | #1F1B17 | <!-- generated -->
| Border | #DBD2CB | #403933 | <!-- generated -->
| On primary | #FEF9F5 | #14110E | <!-- generated -->
| Error | #64262C | #F9ADAF | <!-- generated -->
| Success | #195C38 | #7BBC92 | <!-- generated -->
| Warning | #5B3000 | #EFB788 | <!-- generated -->
| Info | #003E64 | #91CBFB | <!-- generated -->

## Usage Rules

- Primary colour occupies about a tenth of the visible UI. <!-- generated -->
- Accent colour is for one thing on a screen that is not an action. <!-- generated -->
- Never use the error colour for a state that is not an error.
- Body text meets 4.5:1 against its background; labels and large display type meet 3:1.

## Contrast Pairings

Classes: **reading** at least 4.5:1 (body copy, captions, labels, anything under 24px), **large** at least 3.0:1 (type from 24px, or from 18.66px in bold), **decorative** never words (marks, fills, washes).

| Foreground on background | Ratio | Class |
|---|---|---|
| Text #27201B on Background #FEF9F5 | 15.35 | reading | <!-- generated -->
| Text #27201B on Surface #F5EFE9 | 14.06 | reading | <!-- generated -->
| Text (soft) #584F47 on Background #FEF9F5 | 7.65 | reading | <!-- generated -->
| Text (soft) #584F47 on Surface #F5EFE9 | 7.01 | reading | <!-- generated -->
| Primary #3D5078 on Background #FEF9F5 | 7.67 | reading | <!-- generated -->
| Primary #3D5078 on Surface #F5EFE9 | 7.03 | reading | <!-- generated -->
| On primary #FEF9F5 on Primary #3D5078 | 7.67 | reading | <!-- generated -->
| Accent #816A3C on Background #FEF9F5 | 4.95 | large | <!-- generated -->
| Accent #816A3C on Surface #F5EFE9 | 4.53 | large | <!-- generated -->
| Error #64262C on Background #FEF9F5 | 10.82 | reading | <!-- generated -->
| Error #64262C on Surface #F5EFE9 | 9.92 | reading | <!-- generated -->
| Success #195C38 on Background #FEF9F5 | 7.64 | reading | <!-- generated -->
| Success #195C38 on Surface #F5EFE9 | 7.00 | reading | <!-- generated -->
| Warning #5B3000 on Background #FEF9F5 | 10.75 | reading | <!-- generated -->
| Warning #5B3000 on Surface #F5EFE9 | 9.86 | reading | <!-- generated -->
| Info #003E64 on Background #FEF9F5 | 10.72 | reading | <!-- generated -->
| Info #003E64 on Surface #F5EFE9 | 9.83 | reading | <!-- generated -->
| Text #F2E9E2 on Background #14110E | 15.70 | reading | <!-- generated -->
| Text #F2E9E2 on Surface #1F1B17 | 14.28 | reading | <!-- generated -->
| Text (soft) #BAAFA6 on Background #14110E | 8.75 | reading | <!-- generated -->
| Text (soft) #BAAFA6 on Surface #1F1B17 | 7.96 | reading | <!-- generated -->
| Primary #94ABD8 on Background #14110E | 8.13 | reading | <!-- generated -->
| Primary #94ABD8 on Surface #1F1B17 | 7.39 | reading | <!-- generated -->
| On primary #14110E on Primary #94ABD8 | 8.13 | reading | <!-- generated -->
| Accent #C0A878 on Background #14110E | 8.16 | large | <!-- generated -->
| Accent #C0A878 on Surface #1F1B17 | 7.43 | large | <!-- generated -->
| Error #F9ADAF on Background #14110E | 10.41 | reading | <!-- generated -->
| Error #F9ADAF on Surface #1F1B17 | 9.47 | reading | <!-- generated -->
| Success #7BBC92 on Background #14110E | 8.47 | reading | <!-- generated -->
| Success #7BBC92 on Surface #1F1B17 | 7.70 | reading | <!-- generated -->
| Warning #EFB788 on Background #14110E | 10.57 | reading | <!-- generated -->
| Warning #EFB788 on Surface #1F1B17 | 9.61 | reading | <!-- generated -->
| Info #91CBFB on Background #14110E | 10.87 | reading | <!-- generated -->
| Info #91CBFB on Surface #1F1B17 | 9.89 | reading | <!-- generated -->

## Forbidden Combinations

- Text in a status colour on a fill of another status colour <!-- generated -->
- Accent text under 24px <!-- generated -->

## CSS Custom Properties

```css
:root {
  /* primary palette */
  --holdfast-primary: #3D5078; /* generated */
  --holdfast-accent: #816A3C; /* generated */
  --holdfast-text: #27201B; /* generated */
  --holdfast-text-soft: #584F47; /* generated */
  --holdfast-bg: #FEF9F5; /* generated */
  --holdfast-surface: #F5EFE9; /* generated */
  --holdfast-border: #DBD2CB; /* generated */
  --holdfast-on-primary: #FEF9F5; /* generated */

  /* semantic */
  --holdfast-error: #64262C; /* generated */
  --holdfast-success: #195C38; /* generated */
  --holdfast-warning: #5B3000; /* generated */
  --holdfast-info: #003E64; /* generated */
}

[data-theme="dark"] {
  --holdfast-primary: #94ABD8; /* generated */
  --holdfast-accent: #C0A878; /* generated */
  --holdfast-text: #F2E9E2; /* generated */
  --holdfast-text-soft: #BAAFA6; /* generated */
  --holdfast-bg: #14110E; /* generated */
  --holdfast-surface: #1F1B17; /* generated */
  --holdfast-border: #403933; /* generated */
  --holdfast-on-primary: #14110E; /* generated */
  --holdfast-error: #F9ADAF; /* generated */
  --holdfast-success: #7BBC92; /* generated */
  --holdfast-warning: #EFB788; /* generated */
  --holdfast-info: #91CBFB; /* generated */
}
```

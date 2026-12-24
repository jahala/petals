# Brand Colors: Morningloaf

<!-- petals wrote this brand; receipt.md says from what. A line marked generated is a choice petals made: put your own value in its place and delete the mark. -->

## Primary Palette

| Role | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| Primary | #853B00 | rgb(133,59,0) | undecided | The one main action on a screen, links and selected states | <!-- generated -->
| Accent | #00769C | rgb(0,118,156) | undecided | The one thing to look at that is not an action; type from 24px, marks and fills | <!-- generated -->
| Text | #27201B | rgb(39,32,27) | undecided | Headings and body | <!-- generated -->
| Text (soft) | #584F47 | rgb(88,79,71) | undecided | Secondary copy and captions | <!-- generated -->
| Background | #FEF9F5 | rgb(254,249,245) | undecided | Page background | <!-- generated -->
| Surface | #F5EFE9 | rgb(245,239,233) | undecided | Cards and panels | <!-- generated -->
| Border | #DBD2CB | rgb(219,210,203) | undecided | Dividers and outlines | <!-- generated -->
| On primary | #FEF9F5 | rgb(254,249,245) | undecided | Text and icons on a primary fill | <!-- generated -->

## Semantic Roles

| Role | Hex | Usage |
|------|-----|-------|
| Error | #741325 | Something failed or will be lost | <!-- generated -->
| Success | #0E5E12 | Something worked | <!-- generated -->
| Warning | #4D3800 | Something needs care | <!-- generated -->
| Info | #21347F | Something to know | <!-- generated -->

## Light / Dark Mode Variants

| Role | Light | Dark |
|------|-------|------|
| Primary | #853B00 | #E89364 | <!-- generated -->
| Accent | #00769C | #49B9E7 | <!-- generated -->
| Text | #27201B | #F2E9E2 | <!-- generated -->
| Text (soft) | #584F47 | #BAAFA6 | <!-- generated -->
| Background | #FEF9F5 | #14110E | <!-- generated -->
| Surface | #F5EFE9 | #1F1B17 | <!-- generated -->
| Border | #DBD2CB | #403933 | <!-- generated -->
| On primary | #FEF9F5 | #14110E | <!-- generated -->
| Error | #741325 | #FFAAAD | <!-- generated -->
| Success | #0E5E12 | #76C074 | <!-- generated -->
| Warning | #4D3800 | #EABD57 | <!-- generated -->
| Info | #21347F | #ABC3FF | <!-- generated -->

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
| Primary #853B00 on Background #FEF9F5 | 7.66 | reading | <!-- generated -->
| Primary #853B00 on Surface #F5EFE9 | 7.02 | reading | <!-- generated -->
| On primary #FEF9F5 on Primary #853B00 | 7.66 | reading | <!-- generated -->
| Accent #00769C on Background #FEF9F5 | 4.93 | large | <!-- generated -->
| Accent #00769C on Surface #F5EFE9 | 4.52 | large | <!-- generated -->
| Error #741325 on Background #FEF9F5 | 10.78 | reading | <!-- generated -->
| Error #741325 on Surface #F5EFE9 | 9.88 | reading | <!-- generated -->
| Success #0E5E12 on Background #FEF9F5 | 7.64 | reading | <!-- generated -->
| Success #0E5E12 on Surface #F5EFE9 | 7.00 | reading | <!-- generated -->
| Warning #4D3800 on Background #FEF9F5 | 10.68 | reading | <!-- generated -->
| Warning #4D3800 on Surface #F5EFE9 | 9.78 | reading | <!-- generated -->
| Info #21347F on Background #FEF9F5 | 10.78 | reading | <!-- generated -->
| Info #21347F on Surface #F5EFE9 | 9.88 | reading | <!-- generated -->
| Text #F2E9E2 on Background #14110E | 15.70 | reading | <!-- generated -->
| Text #F2E9E2 on Surface #1F1B17 | 14.28 | reading | <!-- generated -->
| Text (soft) #BAAFA6 on Background #14110E | 8.75 | reading | <!-- generated -->
| Text (soft) #BAAFA6 on Surface #1F1B17 | 7.96 | reading | <!-- generated -->
| Primary #E89364 on Background #14110E | 7.87 | reading | <!-- generated -->
| Primary #E89364 on Surface #1F1B17 | 7.16 | reading | <!-- generated -->
| On primary #14110E on Primary #E89364 | 7.87 | reading | <!-- generated -->
| Accent #49B9E7 on Background #14110E | 8.40 | large | <!-- generated -->
| Accent #49B9E7 on Surface #1F1B17 | 7.64 | large | <!-- generated -->
| Error #FFAAAD on Background #14110E | 10.40 | reading | <!-- generated -->
| Error #FFAAAD on Surface #1F1B17 | 9.46 | reading | <!-- generated -->
| Success #76C074 on Background #14110E | 8.57 | reading | <!-- generated -->
| Success #76C074 on Surface #1F1B17 | 7.79 | reading | <!-- generated -->
| Warning #EABD57 on Background #14110E | 10.67 | reading | <!-- generated -->
| Warning #EABD57 on Surface #1F1B17 | 9.71 | reading | <!-- generated -->
| Info #ABC3FF on Background #14110E | 10.73 | reading | <!-- generated -->
| Info #ABC3FF on Surface #1F1B17 | 9.76 | reading | <!-- generated -->

## Forbidden Combinations

- Text in a status colour on a fill of another status colour <!-- generated -->
- Accent text under 24px <!-- generated -->

## CSS Custom Properties

```css
:root {
  /* primary palette */
  --morningloaf-primary: #853B00; /* generated */
  --morningloaf-accent: #00769C; /* generated */
  --morningloaf-text: #27201B; /* generated */
  --morningloaf-text-soft: #584F47; /* generated */
  --morningloaf-bg: #FEF9F5; /* generated */
  --morningloaf-surface: #F5EFE9; /* generated */
  --morningloaf-border: #DBD2CB; /* generated */
  --morningloaf-on-primary: #FEF9F5; /* generated */

  /* semantic */
  --morningloaf-error: #741325; /* generated */
  --morningloaf-success: #0E5E12; /* generated */
  --morningloaf-warning: #4D3800; /* generated */
  --morningloaf-info: #21347F; /* generated */
}

[data-theme="dark"] {
  --morningloaf-primary: #E89364; /* generated */
  --morningloaf-accent: #49B9E7; /* generated */
  --morningloaf-text: #F2E9E2; /* generated */
  --morningloaf-text-soft: #BAAFA6; /* generated */
  --morningloaf-bg: #14110E; /* generated */
  --morningloaf-surface: #1F1B17; /* generated */
  --morningloaf-border: #403933; /* generated */
  --morningloaf-on-primary: #14110E; /* generated */
  --morningloaf-error: #FFAAAD; /* generated */
  --morningloaf-success: #76C074; /* generated */
  --morningloaf-warning: #EABD57; /* generated */
  --morningloaf-info: #ABC3FF; /* generated */
}
```

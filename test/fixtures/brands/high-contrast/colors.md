# Brand Colors: tarn

<!-- petals wrote this brand; receipt.md says from what. A line marked generated is a choice petals made: put your own value in its place and delete the mark. -->

## Primary Palette

| Role | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| Primary | #1F4BB4 | rgb(31,75,180) | undecided | The one main action on a screen, links and selected states | <!-- generated -->
| Accent | #8C2F00 | rgb(140,47,0) | undecided | The one thing to look at that is not an action; words, marks and fills | <!-- generated -->
| Text | #222222 | rgb(34,34,34) | undecided | Headings and body | <!-- generated -->
| Text (soft) | #535353 | rgb(83,83,83) | undecided | Secondary copy and captions | <!-- generated -->
| Background | #FFFFFF | rgb(255,255,255) | undecided | Page background | <!-- generated -->
| Surface | #F5F5F5 | rgb(245,245,245) | undecided | Cards and panels | <!-- generated -->
| Border | #D6D6D6 | rgb(214,214,214) | undecided | Dividers and outlines | <!-- generated -->
| On primary | #FFFFFF | rgb(255,255,255) | undecided | Text and icons on a primary fill | <!-- generated -->

## Semantic Roles

| Role | Hex | Usage |
|------|-----|-------|
| Error | #92323D | Something failed or will be lost | <!-- generated -->
| Success | #136116 | Something worked | <!-- generated -->
| Warning | #6B4F00 | Something needs care | <!-- generated -->
| Info | #004169 | Something to know | <!-- generated -->

## Light / Dark Mode Variants

| Role | Light | Dark |
|------|-------|------|
| Primary | #1F4BB4 | #6A9AFF | <!-- generated -->
| Accent | #8C2F00 | #FFB38A | <!-- generated -->
| Text | #222222 | #EBEBEB | <!-- generated -->
| Text (soft) | #535353 | #B1B1B1 | <!-- generated -->
| Background | #FFFFFF | #000000 | <!-- generated -->
| Surface | #F5F5F5 | #0F0F0F | <!-- generated -->
| Border | #D6D6D6 | #2A2A2A | <!-- generated -->
| On primary | #FFFFFF | #000000 | <!-- generated -->
| Error | #92323D | #F1878D | <!-- generated -->
| Success | #136116 | #76C074 | <!-- generated -->
| Warning | #6B4F00 | #D0A43A | <!-- generated -->
| Info | #004169 | #8DCBFF | <!-- generated -->

`data-theme="dark"` on `<html>` turns the dark theme on. Follow the device (`prefers-color-scheme`) until the reader chooses, and keep what they chose. <!-- generated -->

## Usage Rules

- Primary colour occupies about a tenth of the visible UI. <!-- generated -->
- Accent colour is for one thing on a screen that is not an action. <!-- generated -->
- Never use the error colour for a state that is not an error.
- Body text meets 7:1 against its background; large display type meets 4.5:1.

## Contrast Pairings

Classes: **reading** at least 7:1 (body copy, captions, labels, anything under 24px), **large** at least 4.5:1 (type from 24px, or from 18.66px in bold), **decorative** never words (marks, fills, washes).

| Foreground on background | Ratio | Class |
|---|---|---|
| Text #222222 on Background #FFFFFF | 15.91 | reading | <!-- generated -->
| Text #222222 on Surface #F5F5F5 | 14.59 | reading | <!-- generated -->
| Text (soft) #535353 on Background #FFFFFF | 7.69 | reading | <!-- generated -->
| Text (soft) #535353 on Surface #F5F5F5 | 7.06 | reading | <!-- generated -->
| Primary #1F4BB4 on Background #FFFFFF | 7.71 | reading | <!-- generated -->
| Primary #1F4BB4 on Surface #F5F5F5 | 7.07 | reading | <!-- generated -->
| Accent #8C2F00 on Background #FFFFFF | 8.33 | reading | <!-- generated -->
| Accent #8C2F00 on Surface #F5F5F5 | 7.64 | reading | <!-- generated -->
| On primary #FFFFFF on Primary #1F4BB4 | 7.71 | reading | <!-- generated -->
| Error #92323D on Background #FFFFFF | 7.65 | reading | <!-- generated -->
| Error #92323D on Surface #F5F5F5 | 7.02 | reading | <!-- generated -->
| Success #136116 on Background #FFFFFF | 7.64 | reading | <!-- generated -->
| Success #136116 on Surface #F5F5F5 | 7.01 | reading | <!-- generated -->
| Warning #6B4F00 on Background #FFFFFF | 7.65 | reading | <!-- generated -->
| Warning #6B4F00 on Surface #F5F5F5 | 7.02 | reading | <!-- generated -->
| Info #004169 on Background #FFFFFF | 10.71 | reading | <!-- generated -->
| Info #004169 on Surface #F5F5F5 | 9.83 | reading | <!-- generated -->
| Text #EBEBEB on Background #000000 | 17.62 | reading | <!-- generated -->
| Text #EBEBEB on Surface #0F0F0F | 16.08 | reading | <!-- generated -->
| Text (soft) #B1B1B1 on Background #000000 | 9.79 | reading | <!-- generated -->
| Text (soft) #B1B1B1 on Surface #0F0F0F | 8.94 | reading | <!-- generated -->
| Primary #6A9AFF on Background #000000 | 7.68 | reading | <!-- generated -->
| Primary #6A9AFF on Surface #0F0F0F | 7.01 | reading | <!-- generated -->
| Accent #FFB38A on Background #000000 | 12.07 | reading | <!-- generated -->
| Accent #FFB38A on Surface #0F0F0F | 11.01 | reading | <!-- generated -->
| On primary #000000 on Primary #6A9AFF | 7.68 | reading | <!-- generated -->
| Error #F1878D on Background #000000 | 8.59 | reading | <!-- generated -->
| Error #F1878D on Surface #0F0F0F | 7.84 | reading | <!-- generated -->
| Success #76C074 on Background #000000 | 9.56 | reading | <!-- generated -->
| Success #76C074 on Surface #0F0F0F | 8.73 | reading | <!-- generated -->
| Warning #D0A43A on Background #000000 | 9.05 | reading | <!-- generated -->
| Warning #D0A43A on Surface #0F0F0F | 8.26 | reading | <!-- generated -->
| Info #8DCBFF on Background #000000 | 12.12 | reading | <!-- generated -->
| Info #8DCBFF on Surface #0F0F0F | 11.06 | reading | <!-- generated -->

## Forbidden Combinations

- Text in a status colour on a fill of another status colour <!-- generated -->

## CSS Custom Properties

```css
:root {
  /* primary palette */
  --tarn-primary: #1F4BB4; /* generated */
  --tarn-accent: #8C2F00; /* generated */
  --tarn-text: #222222; /* generated */
  --tarn-text-soft: #535353; /* generated */
  --tarn-bg: #FFFFFF; /* generated */
  --tarn-surface: #F5F5F5; /* generated */
  --tarn-border: #D6D6D6; /* generated */
  --tarn-on-primary: #FFFFFF; /* generated */

  /* semantic */
  --tarn-error: #92323D; /* generated */
  --tarn-success: #136116; /* generated */
  --tarn-warning: #6B4F00; /* generated */
  --tarn-info: #004169; /* generated */
}

[data-theme="dark"] {
  --tarn-primary: #6A9AFF; /* generated */
  --tarn-accent: #FFB38A; /* generated */
  --tarn-text: #EBEBEB; /* generated */
  --tarn-text-soft: #B1B1B1; /* generated */
  --tarn-bg: #000000; /* generated */
  --tarn-surface: #0F0F0F; /* generated */
  --tarn-border: #2A2A2A; /* generated */
  --tarn-on-primary: #000000; /* generated */
  --tarn-error: #F1878D; /* generated */
  --tarn-success: #76C074; /* generated */
  --tarn-warning: #D0A43A; /* generated */
  --tarn-info: #8DCBFF; /* generated */
}
```

# Brand Colors: fernway

<!-- petals wrote this brand; receipt.md says from what. A line marked generated is a choice petals made: put your own value in its place and delete the mark. -->

## Primary Palette

| Role | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| Primary | #3D6748 | rgb(61,103,72) | undecided | The one main action on a screen, links and selected states | <!-- generated -->
| Accent | #A3705F | rgb(163,112,95) | undecided | The one thing to look at that is not an action; marks and fills, never words | <!-- generated -->
| Text | #17261A | rgb(23,38,26) | undecided | Headings and body | <!-- generated -->
| Text (soft) | #526254 | rgb(82,98,84) | undecided | Secondary copy and captions | <!-- generated -->
| Background | #C9DCCB | rgb(201,220,203) | undecided | Page background | <!-- generated -->
| Surface | #D2E5D4 | rgb(210,229,212) | undecided | Cards and panels | <!-- generated -->
| Border | #A6B8A8 | rgb(166,184,168) | undecided | Dividers and outlines | <!-- generated -->
| On primary | #C9DCCB | rgb(201,220,203) | undecided | Text and icons on a primary fill | <!-- generated -->

## Semantic Roles

| Role | Hex | Usage |
|------|-----|-------|
| Error | #743439 | Something failed or will be lost | <!-- generated -->
| Success | #345016 | Something worked | <!-- generated -->
| Warning | #5C4400 | Something needs care | <!-- generated -->
| Info | #3B5F90 | Something to know | <!-- generated -->

## Light / Dark Mode Variants

| Role | Light | Dark |
|------|-------|------|
| Primary | #3D6748 | #8BB895 | <!-- generated -->
| Accent | #A3705F | #D29C8A | <!-- generated -->
| Text | #17261A | #DBF2E4 | <!-- generated -->
| Text (soft) | #526254 | #A2B7AA | <!-- generated -->
| Background | #C9DCCB | #0E1F16 | <!-- generated -->
| Surface | #D2E5D4 | #16271D | <!-- generated -->
| Border | #A6B8A8 | #293C31 | <!-- generated -->
| On primary | #C9DCCB | #0E1F16 | <!-- generated -->
| Error | #743439 | #F9ADAF | <!-- generated -->
| Success | #345016 | #AFD193 | <!-- generated -->
| Warning | #5C4400 | #DFC07F | <!-- generated -->
| Info | #3B5F90 | #85ADE3 | <!-- generated -->

`data-theme="dark"` on `<html>` turns the dark theme on. Follow the device (`prefers-color-scheme`) until the reader chooses, and keep what they chose. <!-- generated -->

## Usage Rules

- Primary colour occupies about a tenth of the visible UI. <!-- generated -->
- Accent colour is for one thing on a screen that is not an action. <!-- generated -->
- Never use the error colour for a state that is not an error.
- Body text meets 4.5:1 against its background; large display type meets 3:1.

## Contrast Pairings

Classes: **reading** at least 4.5:1 (body copy, captions, labels, anything under 24px), **large** at least 3:1 (type from 24px, or from 18.66px in bold), **decorative** never words (marks, fills, washes).

| Foreground on background | Ratio | Class |
|---|---|---|
| Text #17261A on Background #C9DCCB | 10.98 | reading | <!-- generated -->
| Text #17261A on Surface #D2E5D4 | 11.97 | reading | <!-- generated -->
| Text (soft) #526254 on Background #C9DCCB | 4.51 | reading | <!-- generated -->
| Text (soft) #526254 on Surface #D2E5D4 | 4.92 | reading | <!-- generated -->
| Primary #3D6748 on Background #C9DCCB | 4.51 | reading | <!-- generated -->
| Primary #3D6748 on Surface #D2E5D4 | 4.92 | reading | <!-- generated -->
| Accent #A3705F on Background #C9DCCB | 2.89 | decorative | <!-- generated -->
| Accent #A3705F on Surface #D2E5D4 | 3.15 | decorative | <!-- generated -->
| On primary #C9DCCB on Primary #3D6748 | 4.51 | reading | <!-- generated -->
| Error #743439 on Background #C9DCCB | 6.36 | reading | <!-- generated -->
| Error #743439 on Surface #D2E5D4 | 6.93 | reading | <!-- generated -->
| Success #345016 on Background #C9DCCB | 6.33 | reading | <!-- generated -->
| Success #345016 on Surface #D2E5D4 | 6.90 | reading | <!-- generated -->
| Warning #5C4400 on Background #C9DCCB | 6.39 | reading | <!-- generated -->
| Warning #5C4400 on Surface #D2E5D4 | 6.97 | reading | <!-- generated -->
| Info #3B5F90 on Background #C9DCCB | 4.52 | reading | <!-- generated -->
| Info #3B5F90 on Surface #D2E5D4 | 4.93 | reading | <!-- generated -->
| Text #DBF2E4 on Background #0E1F16 | 14.54 | reading | <!-- generated -->
| Text #DBF2E4 on Surface #16271D | 13.29 | reading | <!-- generated -->
| Text (soft) #A2B7AA on Background #0E1F16 | 8.07 | reading | <!-- generated -->
| Text (soft) #A2B7AA on Surface #16271D | 7.37 | reading | <!-- generated -->
| Primary #8BB895 on Background #0E1F16 | 7.66 | reading | <!-- generated -->
| Primary #8BB895 on Surface #16271D | 7.00 | reading | <!-- generated -->
| Accent #D29C8A on Background #0E1F16 | 7.23 | reading | <!-- generated -->
| Accent #D29C8A on Surface #16271D | 6.60 | reading | <!-- generated -->
| On primary #0E1F16 on Primary #8BB895 | 7.66 | reading | <!-- generated -->
| Error #F9ADAF on Background #0E1F16 | 9.48 | reading | <!-- generated -->
| Error #F9ADAF on Surface #16271D | 8.66 | reading | <!-- generated -->
| Success #AFD193 on Background #0E1F16 | 10.08 | reading | <!-- generated -->
| Success #AFD193 on Surface #16271D | 9.21 | reading | <!-- generated -->
| Warning #DFC07F on Background #0E1F16 | 9.77 | reading | <!-- generated -->
| Warning #DFC07F on Surface #16271D | 8.93 | reading | <!-- generated -->
| Info #85ADE3 on Background #0E1F16 | 7.41 | reading | <!-- generated -->
| Info #85ADE3 on Surface #16271D | 6.77 | reading | <!-- generated -->

## Forbidden Combinations

- Text in a status colour on a fill of another status colour <!-- generated -->
- Words in the accent <!-- generated -->

## CSS Custom Properties

```css
:root {
  /* primary palette */
  --fernway-primary: #3D6748; /* generated */
  --fernway-accent: #A3705F; /* generated */
  --fernway-text: #17261A; /* generated */
  --fernway-text-soft: #526254; /* generated */
  --fernway-bg: #C9DCCB; /* generated */
  --fernway-surface: #D2E5D4; /* generated */
  --fernway-border: #A6B8A8; /* generated */
  --fernway-on-primary: #C9DCCB; /* generated */

  /* semantic */
  --fernway-error: #743439; /* generated */
  --fernway-success: #345016; /* generated */
  --fernway-warning: #5C4400; /* generated */
  --fernway-info: #3B5F90; /* generated */
}

[data-theme="dark"] {
  --fernway-primary: #8BB895; /* generated */
  --fernway-accent: #D29C8A; /* generated */
  --fernway-text: #DBF2E4; /* generated */
  --fernway-text-soft: #A2B7AA; /* generated */
  --fernway-bg: #0E1F16; /* generated */
  --fernway-surface: #16271D; /* generated */
  --fernway-border: #293C31; /* generated */
  --fernway-on-primary: #0E1F16; /* generated */
  --fernway-error: #F9ADAF; /* generated */
  --fernway-success: #AFD193; /* generated */
  --fernway-warning: #DFC07F; /* generated */
  --fernway-info: #85ADE3; /* generated */
}
```

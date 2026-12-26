# Brand Colors: quince

<!-- petals wrote this brand; receipt.md says from what. A line marked generated is a choice petals made: put your own value in its place and delete the mark. -->

## Primary Palette

| Role | Hex | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| Primary | #F2B705 | rgb(242,183,5) | undecided | Fills and marks; words take Primary text |
| Accent | #7A1F4B | rgb(122,31,75) | undecided | The one thing to look at that is not an action; marks and fills, never words | <!-- generated -->
| Text | #2E1D15 | rgb(46,29,21) | undecided | Headings and body | <!-- generated -->
| Text (soft) | #725E55 | rgb(114,94,85) | undecided | Secondary copy and captions | <!-- generated -->
| Background | #FFE3D6 | rgb(255,227,214) | undecided | Page background | <!-- generated -->
| Surface | #FFEFE8 | rgb(255,239,232) | undecided | Cards and panels | <!-- generated -->
| Border | #D8BDB1 | rgb(216,189,177) | undecided | Dividers and outlines | <!-- generated -->
| Primary text | #856300 | rgb(133,99,0) | undecided | Words in the primary colour, where the primary itself is too light or too dark to read | <!-- generated -->
| On primary | #2E1D15 | rgb(46,29,21) | undecided | Text and icons on a primary fill | <!-- generated -->

## Semantic Roles

| Role | Hex | Usage |
|------|-----|-------|
| Error | #B93F33 | Something failed or will be lost | <!-- generated -->
| Success | #107A18 | Something worked | <!-- generated -->
| Warning | #7D4500 | Something needs care | <!-- generated -->
| Info | #1C67C3 | Something to know | <!-- generated -->

## Light / Dark Mode Variants

| Role | Light | Dark |
|------|-------|------|
| Primary | #F2B705 | #F2B705 |
| Accent | #7A1F4B | #7A1F4B | <!-- generated -->
| Text | #2E1D15 | #F9E4F2 | <!-- generated -->
| Text (soft) | #725E55 | #BFAAB8 | <!-- generated -->
| Background | #FFE3D6 | #2B1024 | <!-- generated -->
| Surface | #FFEFE8 | #34182C | <!-- generated -->
| Border | #D8BDB1 | #4B2D42 | <!-- generated -->
| Primary text | #856300 | #F2B705 | <!-- generated -->
| On primary | #2E1D15 | #2B1024 | <!-- generated -->
| Error | #B93F33 | #FF7F6E | <!-- generated -->
| Success | #107A18 | #66C464 | <!-- generated -->
| Warning | #7D4500 | #FFB06B | <!-- generated -->
| Info | #1C67C3 | #70ADFF | <!-- generated -->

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
| Text #2E1D15 on Background #FFE3D6 | 13.21 | reading | <!-- generated -->
| Text #2E1D15 on Surface #FFEFE8 | 14.40 | reading | <!-- generated -->
| Text (soft) #725E55 on Background #FFE3D6 | 4.99 | reading | <!-- generated -->
| Text (soft) #725E55 on Surface #FFEFE8 | 5.44 | reading | <!-- generated -->
| Primary #F2B705 on Background #FFE3D6 | 1.49 | decorative | <!-- generated -->
| Primary #F2B705 on Surface #FFEFE8 | 1.62 | decorative | <!-- generated -->
| Accent #7A1F4B on Background #FFE3D6 | 8.10 | reading | <!-- generated -->
| Accent #7A1F4B on Surface #FFEFE8 | 8.83 | reading | <!-- generated -->
| Primary text #856300 on Background #FFE3D6 | 4.55 | reading | <!-- generated -->
| Primary text #856300 on Surface #FFEFE8 | 4.96 | reading | <!-- generated -->
| On primary #2E1D15 on Primary #F2B705 | 8.87 | reading | <!-- generated -->
| Error #B93F33 on Background #FFE3D6 | 4.50 | reading | <!-- generated -->
| Error #B93F33 on Surface #FFEFE8 | 4.91 | reading | <!-- generated -->
| Success #107A18 on Background #FFE3D6 | 4.51 | reading | <!-- generated -->
| Success #107A18 on Surface #FFEFE8 | 4.91 | reading | <!-- generated -->
| Warning #7D4500 on Background #FFE3D6 | 6.32 | reading | <!-- generated -->
| Warning #7D4500 on Surface #FFEFE8 | 6.89 | reading | <!-- generated -->
| Info #1C67C3 on Background #FFE3D6 | 4.56 | reading | <!-- generated -->
| Info #1C67C3 on Surface #FFEFE8 | 4.97 | reading | <!-- generated -->
| Text #F9E4F2 on Background #2B1024 | 14.48 | reading | <!-- generated -->
| Text #F9E4F2 on Surface #34182C | 13.26 | reading | <!-- generated -->
| Text (soft) #BFAAB8 on Background #2B1024 | 8.03 | reading | <!-- generated -->
| Text (soft) #BFAAB8 on Surface #34182C | 7.35 | reading | <!-- generated -->
| Primary text #F2B705 on Background #2B1024 | 9.61 | reading | <!-- generated -->
| Primary text #F2B705 on Surface #34182C | 8.80 | reading | <!-- generated -->
| Accent #7A1F4B on Background #2B1024 | 1.77 | decorative | <!-- generated -->
| Accent #7A1F4B on Surface #34182C | 1.62 | decorative | <!-- generated -->
| On primary #2B1024 on Primary #F2B705 | 9.61 | reading | <!-- generated -->
| Error #FF7F6E on Background #2B1024 | 7.08 | reading | <!-- generated -->
| Error #FF7F6E on Surface #34182C | 6.48 | reading | <!-- generated -->
| Success #66C464 on Background #2B1024 | 8.02 | reading | <!-- generated -->
| Success #66C464 on Surface #34182C | 7.35 | reading | <!-- generated -->
| Warning #FFB06B on Background #2B1024 | 9.71 | reading | <!-- generated -->
| Warning #FFB06B on Surface #34182C | 8.89 | reading | <!-- generated -->
| Info #70ADFF on Background #2B1024 | 7.58 | reading | <!-- generated -->
| Info #70ADFF on Surface #34182C | 6.94 | reading | <!-- generated -->

## Forbidden Combinations

- Text in a status colour on a fill of another status colour <!-- generated -->
- Words in the accent <!-- generated -->

## CSS Custom Properties

```css
:root {
  /* primary palette */
  --quince-primary: #F2B705;
  --quince-accent: #7A1F4B; /* generated */
  --quince-text: #2E1D15; /* generated */
  --quince-text-soft: #725E55; /* generated */
  --quince-bg: #FFE3D6; /* generated */
  --quince-surface: #FFEFE8; /* generated */
  --quince-border: #D8BDB1; /* generated */
  --quince-primary-text: #856300; /* generated */
  --quince-on-primary: #2E1D15; /* generated */

  /* semantic */
  --quince-error: #B93F33; /* generated */
  --quince-success: #107A18; /* generated */
  --quince-warning: #7D4500; /* generated */
  --quince-info: #1C67C3; /* generated */
}

[data-theme="dark"] {
  --quince-primary: #F2B705;
  --quince-accent: #7A1F4B; /* generated */
  --quince-text: #F9E4F2; /* generated */
  --quince-text-soft: #BFAAB8; /* generated */
  --quince-bg: #2B1024; /* generated */
  --quince-surface: #34182C; /* generated */
  --quince-border: #4B2D42; /* generated */
  --quince-primary-text: #F2B705; /* generated */
  --quince-on-primary: #2B1024; /* generated */
  --quince-error: #FF7F6E; /* generated */
  --quince-success: #66C464; /* generated */
  --quince-warning: #FFB06B; /* generated */
  --quince-info: #70ADFF; /* generated */
}
```

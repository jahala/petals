# fernway: design system

<!-- petals wrote this brand; receipt.md says from what. A line marked generated is a choice petals made: put your own value in its place and delete the mark. -->

## 1. Visual Theme & Atmosphere

undecided

**Primary Attributes:**
undecided

## 2. Color Palette & Roles

| Role | Hex | Usage |
|------|-----|-------|
| Primary | #3D6748 | The one main action on a screen, links and selected states | <!-- generated -->
| Accent | #A3705F | The one thing to look at that is not an action; marks and fills, never words | <!-- generated -->
| Background | #C9DCCB | Page background | <!-- generated -->
| Text | #17261A | Headings and body | <!-- generated -->
| Error | #743439 | Something failed or will be lost | <!-- generated -->
| Success | #345016 | Something worked | <!-- generated -->

## 3. Typography Rules

| Level | Family | Weight | Size | Line Height | Letter Spacing |
|-------|--------|--------|------|-------------|----------------|
| h1 | Archivo Narrow | 500 | clamp(1.875rem, 3.22vw, 2.0625rem) | 1.1 | normal | <!-- generated -->
| h2 | Archivo Narrow | 500 | 1.75rem | 1.15 | normal | <!-- generated -->
| body | Public Sans | 400 | 1rem | 1.45 | normal | <!-- generated -->
| caption | Public Sans | 400 | 0.8125rem | 1.35 | normal | <!-- generated -->

## 4. Component Stylings

### Buttons
- **Primary:** Primary fill, On primary text, radius-sm, weight 600 <!-- generated -->
- **Secondary:** Border outline, Text words, radius-sm <!-- generated -->
- **States:** Hover, focus visible, active and disabled are each drawn <!-- generated -->

### Cards
- Surface fill, stroke-hairline border, radius-lg <!-- generated -->

### Inputs
- Background fill, stroke-hairline border, radius-sm, a visible label <!-- generated -->

## 5. Layout Principles

- **Spacing Scale:** 4px, 8px, 12px, 16px, 24px, 32px, 48px, 64px <!-- generated -->
- **Grid:** One column, up to two from 640px <!-- generated -->
- **Max Width:** 1120px <!-- generated -->
- **Whitespace Rhythm:** Things that belong together sit closer than things that do not. <!-- generated -->

## 6. Depth & Elevation

| Level | Shadow | Usage |
|-------|--------|-------|
| 0 | none | Flat content | <!-- generated -->
| 1 | `0 1px 2px rgba(23, 38, 26, 0.08)` | Resting panes | <!-- generated -->
| 2 | `0 4px 16px rgba(23, 38, 26, 0.12)` | Hover lift | <!-- generated -->
| 3 | `0 12px 32px rgba(23, 38, 26, 0.16)` | Floating panels | <!-- generated -->

## 7. Do's and Don'ts

### Do
- Give each screen one primary action <!-- generated -->
- Say a status with an icon or a word as well as its colour <!-- generated -->
- Keep reading text within 65ch <!-- generated -->

### Don't
- Use a colour, size or radius that has no token <!-- generated -->
- Use the accent for a second action <!-- generated -->
- Fake a weight or an italic the face does not ship <!-- generated -->

## 8. Responsive Behavior

| Breakpoint | Min Width | Layout | Columns |
|------------|-----------|--------|---------|
| Mobile | 0 | Stacked | 1 | <!-- generated -->
| Tablet | 640px | Pairs side by side | 2 | <!-- generated -->
| Desktop | 1024px | Navigation beside content | 2 | <!-- generated -->

## 9. Agent Prompt Guide

When generating UI or design output, follow these constraints:

1. **Colors:** Use only the palette defined in Section 2. Reference a colour by its token in `.brand/tokens.css` (`var(--fernway-primary)`), never by raw hex.
2. **Typography:** Apply the hierarchy from Section 3. Never introduce fonts outside the defined families.
3. **Components:** Follow the styling rules in Section 4. Reuse patterns before inventing new ones.
4. **Spacing:** Adhere to the spacing scale in Section 5. Never use arbitrary pixel values.
5. **Elevation:** Apply shadow tokens from Section 6 by semantic level, not raw values.
6. **Responsive:** Start with mobile layout from Section 8, then enhance for larger breakpoints.
7. **Assets:** Source logos and images from .brand/assets/. Never invent placeholder logos.
8. **Voice:** Consult .brand/voice.md for copy. See .brand/colors.md for detailed color specs.

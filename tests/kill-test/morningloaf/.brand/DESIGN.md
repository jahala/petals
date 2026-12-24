# Morningloaf: design system

<!-- petals wrote this brand; receipt.md says from what. A line marked generated is a choice petals made: put your own value in its place and delete the mark. -->

## 1. Visual Theme & Atmosphere

undecided

**Primary Attributes:**
- plain
- warm
- neither loud nor quiet

## 2. Color Palette & Roles

| Role | Hex | Usage |
|------|-----|-------|
| Primary | #853B00 | The one main action on a screen, links and selected states | <!-- generated -->
| Accent | #00769C | The one thing to look at that is not an action; type from 24px, marks and fills | <!-- generated -->
| Background | #FEF9F5 | Page background | <!-- generated -->
| Text | #27201B | Headings and body | <!-- generated -->
| Error | #741325 | Something failed or will be lost | <!-- generated -->
| Success | #0E5E12 | Something worked | <!-- generated -->

## 3. Typography Rules

| Level | Family | Weight | Size | Line Height | Letter Spacing |
|-------|--------|--------|------|-------------|----------------|
| h1 | Besley | 600 | 2.4375rem | 1.15 | normal | <!-- generated -->
| h2 | Besley | 600 | 1.9375rem | 1.2 | normal | <!-- generated -->
| body | Atkinson Hyperlegible Next | 400 | 1rem | 1.6 | normal | <!-- generated -->
| caption | Atkinson Hyperlegible Next | 400 | 0.8125rem | 1.5 | normal | <!-- generated -->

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

- **Spacing Scale:** 4px, 8px, 16px, 24px, 32px, 48px, 64px, 96px <!-- generated -->
- **Grid:** One column, up to two from 640px <!-- generated -->
- **Max Width:** 1200px <!-- generated -->
- **Whitespace Rhythm:** Things that belong together sit closer than things that do not. <!-- generated -->

## 6. Depth & Elevation

| Level | Shadow | Usage |
|-------|--------|-------|
| 0 | none | Flat content | <!-- generated -->
| 1 | `0 1px 2px rgba(39, 32, 27, 0.08)` | Resting panes | <!-- generated -->
| 2 | `0 4px 16px rgba(39, 32, 27, 0.12)` | Hover lift | <!-- generated -->
| 3 | `0 12px 32px rgba(39, 32, 27, 0.16)` | Floating panels | <!-- generated -->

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

1. **Colors:** Use only the palette defined in Section 2. Reference a colour by its token in `.brand/tokens.css` (`var(--morningloaf-primary)`), never by raw hex.
2. **Typography:** Apply the hierarchy from Section 3. Never introduce fonts outside the defined families.
3. **Components:** Follow the styling rules in Section 4. Reuse patterns before inventing new ones.
4. **Spacing:** Adhere to the spacing scale in Section 5. Never use arbitrary pixel values.
5. **Elevation:** Apply shadow tokens from Section 6 by semantic level, not raw values.
6. **Responsive:** Start with mobile layout from Section 8, then enhance for larger breakpoints.
7. **Assets:** Source logos and images from .brand/assets/. Never invent placeholder logos.
8. **Voice:** Consult .brand/voice.md for copy. See .brand/colors.md for detailed color specs.

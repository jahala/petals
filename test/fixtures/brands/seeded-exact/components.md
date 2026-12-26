# Surface & Motion: quince

<!-- petals wrote this brand; receipt.md says from what. A line marked generated is a choice petals made: put your own value in its place and delete the mark. -->

## Radius Scale

| Token | Value | Usage |
|-------|-------|-------|
| radius-xs | 4px | Tags | <!-- generated -->
| radius-sm | 8px | Buttons and fields | <!-- generated -->
| radius-md | 16px | Panels | <!-- generated -->
| radius-lg | 24px | Cards | <!-- generated -->
| radius-full | 999px | Pills, badges, dots | <!-- generated -->

## Border Strokes

| Token | Value | Usage |
|-------|-------|-------|
| stroke-hairline | 1px | Structural borders, dividers | <!-- generated -->
| stroke-emphasis | 2px | Emphasized borders, underlines | <!-- generated -->
| stroke-rule | 3px | Accent rules, markers | <!-- generated -->

## Shadow Recipes

Shadows take the tint of the text on a light page and of the background on a dark one, never pure black. <!-- generated -->

| Token | Value | Night | Usage |
|-------|-------|-------|-------|
| shadow-rest | `0 1px 2px rgba(46, 29, 21, 0.08)` | `0 1px 2px rgba(12, 5, 10, 0.4)` | Resting panes | <!-- generated -->
| shadow-lift | `0 4px 16px rgba(46, 29, 21, 0.12)` | `0 4px 16px rgba(12, 5, 10, 0.5)` | Hover lift | <!-- generated -->
| shadow-float | `0 12px 32px rgba(46, 29, 21, 0.16)` | `0 12px 32px rgba(12, 5, 10, 0.6)` | Floating artifacts | <!-- generated -->

## Motion Tokens

| Token | Value | Usage |
|-------|-------|-------|
| ease | cubic-bezier(0.2, 0, 0, 1) | Entrances and settles | <!-- generated -->
| dur-entrance | 0.3s | Section / card entrances | <!-- generated -->
| dur-micro | 0.15s | Hovers, color shifts | <!-- generated -->
| stagger-step | 0.05s | Sibling delay inside groups | <!-- generated -->

Rules:

- Motion explains a change. Nothing moves to get attention. <!-- generated -->
- `prefers-reduced-motion: reduce` MUST disable all entrances and staggers.
- Forbidden: bounce and overshoot, looping effects, parallax. <!-- generated -->

## Component Conventions

| Component | Convention |
|-----------|------------|
| Button (primary) | Primary fill, On primary text, radius-sm, weight 600 | <!-- generated -->
| Card | Surface fill, stroke-hairline border, radius-lg | <!-- generated -->
| Focus state | 2px solid Primary text outline, 2px offset | <!-- generated -->

## Applying in frameworks

The brand wins over framework defaults. Mirror tokens as CSS custom
properties; extend a CSS framework's theme (`borderRadius`, `boxShadow`,
`transitionTimingFunction`) instead of using stock utilities; override
component-library theme variables once at the theme layer.

# Component Analysis

- **Component name:** Cookies Banner

## Source

Figma file `Cookies Banner Template - Platforms Code`, set `Cookies Banner` (84:1607, 6 variants: RTL × Type).

## Anatomy

White box, padding 32, gap 16. Header: 40px icon circle, title 18/28 semibold, 32px close button, gap 8. Text 16/24 in gray 700, 8px above the link. Switches 16px apart. Buttons 32px high over the full width, 8px apart.

## Reuse

Button (Primary, Secondary Outline, Subtle, Close, all Medium), Link (Medium) and Switch with label. New here: the box, the icon circle and the three views.

## What Figma does not show

- **Place on the page.** `--fixed` puts the banner at the bottom with a 1px line above it. From 1344px the content keeps the page container width.
- **Phones.** Below 768px the padding is 16px, the page margin of the other templates.
- **What the buttons do.** The names and the message text define it: every answer leads to the message, Undo leads back.

## Notes

- The three optional switches are on at first, as drawn. Some privacy rules want them off until the visitor agrees: the entity decides, by removing `checked`.
- The default text says that browsing on means approval. This is the Figma text; the script still waits for a button.
- The manage text speaks of category headings to click, but Figma draws no such headings.
- The Arabic "رفض الكل" has a trailing space in Figma; it is removed.

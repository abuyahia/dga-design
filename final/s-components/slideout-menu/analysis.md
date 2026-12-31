# Component Analysis

- **Manifest path:** `final/s-components/slideout-menu/manifest.json`
- **Component name:** Slideout Menu

## Source

Figma page 23333:6177, sets `Slideout Menu` (8 variants) and `Slideout Menu Header` (2 variants), read through the Figma API.

## Detected Anatomy

Panel 346px wide with a 1px line on its reading end. Header 78px high with 16px padding: 32px icon circle, title 16/24, description 12/18, 20px close button. Body with 16px padding, 80px at the bottom, 16px gaps: four sections (12px between title and rows, rows 40px high), a divider between sections, a divider, two buttons 16px apart.

## Detected Axes

| Axis | Values | Implementation |
|---|---|---|
| Background Color | White, Gray | Default, `.slideout-menu--gray` |
| Style | Default, Custom Style | `.slideout-menu__nav`, `.slideout-menu__content` |
| RTL | False, True | Mirror |
| Show Featured icon, Show Description, Show Actions, Nav Header | Boolean | Leave the element out |
| Show Divider | Boolean | `.divider` after the header |
| Scroll Bar | Boolean | The scroll bar of the browser, styled |

## Reuse

Menu rows (`Menu list item` is the same Figma component), Button (Close x-Small, Secondary Outline, Primary), Divider, and `modal.js` for the dialog behaviour.

## Intentional Deviations From Figma

- The panel is as high as the screen. Figma draws 938px, and 912px for Custom Style.
- The backdrop (`--overlay-bg`), the slide and its duration are not in Figma; it only says that the panel slides in from the side. The edge is taken from the line, which lies on the right in LTR and on the left in RTL.
- The scroll bar is the native one, styled to the 8px thumb of Figma where the browser allows it. It appears only when the content is taller than the panel.

## Figma oddities

- "Description gose here." is a typo. It is kept in the showcase as sample text only.
- The scroll bar of Figma is a picture that is shown although nothing scrolls.

## Known Issues

- The close button is 20px, below the 24px target size of WCAG 2.2 (2.5.8). Its size is taken from Figma.

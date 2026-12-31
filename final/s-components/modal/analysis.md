# Component Analysis

- **Manifest path:** `final/s-components/modal/manifest.json`
- **Component name:** Modal

## Source

Figma page 172:4293, sets `Modal` (4 variants), `_Modal Header` (4), `_Modal Actions` (8), `_Modal Body` (6 with RTL), `_Swap Placeholder` (2), read through the Figma API. The manifest holds the LTR variants; the layer boxes of the RTL modal were read separately and are a mirror.

## Detected Anatomy

Box (padding 24, gap 8, radius 8), header (40px featured icon, title, close button), body (text with 16px below), actions (32px buttons, gap 8). The close button lies 14px from the top and end edge.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Mobile | False 600px, True 320px | `max-width: 767px` |
| Center Align | False, True | `.modal--center`, `.modal__actions--center` |
| Fill Container | False, True | `.modal__actions--fill` |
| Stack | False, True | `.modal__actions--stack`, automatic on mobile |
| Content | Text, Placeholder | `.modal__body--custom` |
| Size (placeholder) | Default, Small | `.swap-placeholder--sm` |
| Icon, close button, secondary, tertiary | Boolean | Leave the element out |

## Reuse

Buttons and the close button come from `final/components/button`. The featured icon has no component in this library, so the modal draws its circle.

## Intentional Deviations From Figma

- Backdrop: the page defines none (searched for overlay, backdrop and half-transparent layers). The existing `--overlay-bg` token is used.
- The stacked tertiary button is `Subtle` in Figma and `Secondary-Outline` in the row. One button serves both: when stacked its border turns transparent, which gives the same picture in every state except disabled.
- Stacked buttons are drawn bottom-up from the markup, so Tab visits tertiary, secondary, primary while the eye reads primary first.
- 600px and 320px are maximum widths. The modal keeps 16px from the screen edges.
- Without an icon the title ends 32px before the box edge, so it does not run under the close button. Figma lets them overlap.
- No opening animation: Figma shows none.
- `dashed` borders cannot set the 2,2 dash of the placeholder; the browser chooses the dash length.

## Figma oddities

- The mobile primary button has no icon while the other buttons have one. Icons are content here.
- Arrow icons inside the Arabic buttons still point right.
- The placeholder sets both languages in one text with a paragraph spacing of 14px (12px in Small); here it is the gap between two lines.

## Known Issues

- The size of the modal between 320px and 768px is not drawn in Figma; it stays at the 320px mobile width.

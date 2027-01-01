# Component Analysis

- **Manifest path:** `final/s-components/nav-drawer/manifest.json`
- **Component name:** Nav Drawer

## Source

Figma sets `Nav Drawer Item` (90 variants), `Nav Drawer` (12) and `Nav Drawer Header` (4), read through the Figma API. The manifest holds the LTR variants; item order, icon colours, fills and shadows were also read for RTL.

## Detected Anatomy

Panel 256px wide: header 72px, then a list with padding 16, 16, 80, 16 and no gap. An item is 36px high with radius 4. A 1px line runs along the reading end on white and gray.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Background Color | White, Gray, Green | default, `--gray`, `--green` |
| Overlay | False, True | `--overlay` on `<dialog>` |
| Type | Link, Parent, Divider | `<a>`, `<button aria-expanded>`, `__divider` |
| Level | 1, 2 | `__sublist` (start padding 40, regular weight) |
| Expanded | False, True | `aria-expanded` |
| On Color | False, True | Follows `--green` |
| State | Default, Hovered, Pressed, Focused, Selected, Disabled | `:hover`, `:active`, `:focus-visible`, `aria-current="page"`, `disabled` |
| RTL | False, True | Discarded: a mirror, handled by logical properties |

## State values

| State | Light: background / indicator | Green: background / indicator |
|---|---|---|
| Hovered | `#f3f4f6` / `#9da4ae` | white 20% / white 40% |
| Pressed | `#e5e7eb` / `#1f2a37` | white 40% / white 60% |
| Selected | `#e5e7eb` / `#1b8354`, label `#1b8354` semibold | white 30% / white |
| Focused | 2px `#161616` inside | 2px white inside |
| Disabled | text and icons `#9da4ae` | text and icons white 40% |

## Implementation Decisions

- The badge is Tag (x-small, neutral, rounded). The divider is a plain rectangle in Figma, so it is drawn here and needs no extra markup on green.
- The up chevron is the down chevron flipped; Figma's two paths are mirror images.
- `#074d31` (Figma "background-SA-Flag") is `--success-900`, matched by value.

## Figma Oddities

- White, no overlay: 80% white in LTR and solid white in RTL. Solid white is used; without blur a see-through "white" is not useful.
- Gray with overlay is 80% white, exactly like White with overlay. Both use `--overlay`.
- Focused parent on green has no ring in LTR but a white ring in RTL. The ring is used.
- The selected label turns green while its icon stays `#161616`. Kept as drawn.
- The badge keeps its normal colours when the item is disabled. Kept as drawn.
- With overlay the header covers the end line; without overlay the line runs over the header. The full line is used in both.
- The overlay shadow is shifted 4px to the right in both directions. Kept as drawn.
- Parent items have no Selected state. A group that holds the current page stays open instead.
- Hovered, pressed and focused are not drawn for a selected item: it keeps the selected look, with the focus ring.

## Intentional Deviations From Figma

- The modal version has a close button (`btn-close` from Button), which Figma does not show. Touch screen readers need it.
- No scrim is drawn behind the modal version, because Figma has none. The token `--nav-drawer-backdrop` is transparent.
- The scroll bar layer is switched off in Figma. The browser scroll bar is used with the Figma thumb colour.
- The external-link icon is switched off in Figma, where it is the old `old-link-external-02`. It is available as a 16px icon after the label, drawn with `link-square-02` (Stroke, Rounded), by decision of the owner.
- The logo is a placeholder in Figma, so the consumer supplies the image. The header divider, also switched off, is not built.
- There is no open or close motion; Figma has no motion data.

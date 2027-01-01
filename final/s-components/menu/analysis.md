# Component Analysis

- **Manifest path:** `final/s-components/menu/manifest.json`
- **Component name:** Menu

## Source

Figma page 5822:20153, sets `Menu list item` (72 variants) and `Menu` (2 variants), read through the Figma API. The manifest holds the LTR variants; RTL boxes and pictures were read separately.

## Detected Anatomy

Panel 241px wide, 1px border inside, radius 8. Sections with 8px padding, 12px between title and rows, 1px line below. Rows 40px high: 8px padding, 8px gaps, 24px icon, 16/24 label, trailing element.

## Detected Axes

| Axis | Values | Implementation |
|---|---|---|
| Trail element | None, Text, Icon, Button, Tag, Switch | Child of the item, see the contract |
| State | Default, Hovered, Pressed, Focused, Selected, Disabled | Pseudo-classes and ARIA |
| Lead Icon | Boolean | Leave `.menu__icon` out |
| RTL | False, True | Mirror; the arrow turns |

## State values

| State | Row | Label and icon |
|---|---|---|
| Default | none | `#161616` |
| Hovered | `#f3f4f6` | `#161616` |
| Pressed | `#e5e7eb` | `#161616` |
| Focused | 2px `#161616` inside | `#161616` |
| Selected | `#f3fcf6` | `#1b8354` |
| Disabled | none | `#9da4ae` |

Trailing text is `#6c737f`. Trailing icon and arrow stay `#161616` when selected. Disabled turns them `#9da4ae`; the tag gets 40% opacity.

## Reuse

Button (`btn--menu` opener, small Subtle icon button), Tag (small) and Switch are used as they are. The older panels in Breadcrumb and Pagination were checked: they are plain link lists with 14px text and other values, so they stay separate.

## Intentional Deviations From Figma

- Every row is 40px high. Only the LTR Switch row in its Default state is 50px (13px padding); its other five states and all RTL rows are 40px, so 50px is read as a mistake. The LTR panel is therefore 602px, like the RTL one, not 632px.
- The last section has no line. In Figma it lies on the panel border.
- The distance to the button (4px, as in Breadcrumb) and to the screen edge (8px) are not in Figma.
- The panel is at most 241px; long labels wrap.
- A check mark with `.menu__trail--check` appears only on the checked item. Figma draws it as a plain trailing icon.

## Figma oddities

- In RTL the group title starts 24px from the panel edge instead of 16px, because its unequal padding (8 and 16) is not mirrored. The LTR value is used in both directions.
- The section line `#cbd5e1` is a stray value with no token in this project; it is kept as a raw value in `--menu-section-border-color`.
- The Selected rows with a switch show it switched off. Here `aria-checked="true"` gives the selected row and a switch that is on.

## Known Issues

- Figma does not show the menu open below a button.

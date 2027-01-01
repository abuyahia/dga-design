# Component Analysis

- **Manifest path:** `final/s-components/filtration/manifest.json`
- **Component name:** Filtration

## Source

Figma page `Filtration`: sets `Filtration` (20 variants), `_Filtration list` (4), `_Multi Select Checkbox Filter` and `_Text Range`, read through the Figma API. Option states come from the set `Dropdown List Item`.

## Detected Anatomy

A 40px neutral button (filter icon, label, chevron). 16px below it, a row of applied filters: large selected chips, 8px apart. 16px below that, a 320px white panel with a 1px `#d2d6db` border and 4px corners. The panel has filter sections (padding 16 and 8) with a line between them, and a 56px row with two buttons.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Open | No, Yes | `aria-expanded` and `hidden` |
| Result | No, Yes | Applied filters shown or not |
| Placement | Left, Center, Right | default, `--center`, `--end` |
| Overlay (list) | False, True | `--overlay` |
| more options | False, True | Search field and "Show more" |
| RTL | No, Yes | `dir` on a parent |

## Reused Components

Button, Label, Divider, Search Box, Checkbox, Radio, Chip, Slider, Text Input, Input Affix and Date Picker. New here: the option row, the two chip icons and the layout.

## Implementation Decisions

- Checkbox rows, single choices and chips are native inputs, so the form sends them without a script.
- The option row shows hover, pressed, focus and disabled as in `Dropdown List Item`. The checkbox inside it shows no circle or ring of its own.
- Figma shows the button in its default look while the panel is open, so it is a plain neutral button, not the menu button.
- The date label is the section label, 16px above the field as in this Figma panel. Date Picker's own label has an 8px gap, so it is left out here.
- The radio uses this panel's label size (14/20), gap (12px) and dark selected label.

## Figma Oddities

- Placement is a physical side and does not mirror in RTL.
- Only one of the 20 variants (open, results, right, LTR) has a white background behind the group. It is not used. "Closed without results" exists for Center only.
- The LTR slider shows 70 on the left and 20 on the right, and its bar does not match the numbers. The RTL slider has the low value at the reading start; both directions do that here.
- The range fields are Max, then Min. The order is kept.
- The checkbox section has a 16px gap in LTR and 20px in RTL. 16px is used.
- Selected chips in a section differ from the others only by their icon.
- The Arabic count uses different digits in different places. The script writes 0–9.
- The open `Filtration` uses the list without a shadow; the list with a shadow is a separate variant.

## Deviations

- **Panel scroll:** a floating panel is at most one window high and its buttons stay in view. Figma draws a scroll bar but no limit. The scroll bar is the browser's thin one in the Figma colour; Figma draws 8px.
- **Added, not in Figma:** the text for a search without results, and the clear button in the search field, which comes from Search Box.
- **Applied filters** wrap to a new line when they do not fit.
- Below 320px the panel takes the available width.

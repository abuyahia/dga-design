# Component Analysis

- **Manifest path:** `final/s-components/structured-list/manifest.json`
- **Component name:** Structured List

## Source

Figma sets `Structured List Header Cell` (2), `Structured List Row Cell` (36), `Structured List Header` (2), `Structured List Row` (4) and `Structured List` (64), read through the Figma API. The manifest holds the LTR half; all 64 list variants were also read for dividers and checkbox positions, in both directions.

## Values

| Part | Figma |
|---|---|
| Header cell | 228×48, padding 0/16, Medium 12/18, `#384250` |
| Row cell | 228×64, compact 228×48, padding 8/16, Regular 16/24, `#161616` |
| Checkbox | Small (20px), 8px before the text |
| Dividers | 1px `#d2d6db`, drawn inside the cell |
| Contained | 1px `#d2d6db` inside, radius 8 |
| Hovered | background `#f9fafb` |
| Focused | 2px `#161616` inside the cell, no dividers |
| Disabled | background `#e5e7eb`, text `#9da4ae` |

## Divider rules

- The last column has no column divider.
- The header always keeps its column dividers and its bottom line, also when the body dividers are off.
- In a contained list the last row has no row divider.

## Implementation Decisions

- The dividers are cell borders and are subtracted from the padding, so the text never moves when they are switched off.
- In a contained list the frame border replaces the outer cell borders. The sizes stay 684×304 and 684×240.
- The fixed 228px columns became equal shares of the available width.
- Checkbox comes from `final/components/checkbox`. In a cell its hover circle and its own focus ring are off, because Figma shows only the cell state there.

## Figma oddities

- RTL, contained and selectable with column dividers (4 variants): the first three rows draw an extra column divider on the outer edge, on top of the frame. The last row and the LTR variants do not. Not built.
- `Structured List Row Cell` contains a hidden Avatar and a hidden second text line. They have no property and are off in every variant. Not built.
- The property is spelled "Lable AR" in the row cell.
- A disabled, selected cell and its checkbox have the same `#e5e7eb` colour, so only the check mark shows the box.
- There is no Pressed state for a cell.

## Intentional Deviations From Figma

- The table can scroll inside its frame when a long word does not fit. Figma has no small-screen design.
- The scroll region shows a 2px `#161616` focus outline. Figma does not draw it.

## Known Issues

- The check mark of a disabled checkbox is `#9da4ae` in `final/components/checkbox`; Figma shows it white in this list. Kept as the Checkbox component defines it.

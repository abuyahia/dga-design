# Component Analysis

- **Manifest path:** `final/s-components/metric/manifest.json`
- **Component name:** Metric

## Source

Figma sets `_Small Chart` (8), `_Large Chart` (8), `_Change` (4) and `Metric` (4), read through the Figma API. The chart shapes and icons are the paths exported from Figma, moved to a 0,0 origin.

## Values

| Part | Figma |
|---|---|
| Card | 360 wide, padding 16, gap 24, radius 16, white, two shadows |
| Height | 241 with the small chart, 293 with the large chart |
| Icon | 32px circle `#f3fcf6`, 16px icon `#067647` |
| Label | Medium 14/20, `#384250` |
| Value | Bold 36/44, `#1f2a37` |
| Change | 24px icon, Medium 14/20, `#067647` or `#b42318`, gap 2 (Type 01) or 4 (Type 02) |
| Note | Regular 14/20, `#6c737f`, on the bottom edge of the row |
| Chart line | 2px, round ends, `#067647` or `#b42318` |
| Chart area | `#079455` or `#d92d20` at 20%, fading to 0 at the bottom |
| Marker | 22px ring at 20% and 12px white dot, both with a 2px line |

## Implementation Decisions

- Figma draws the area with a mask. A gradient from 20% to 0% gives the same pixels without a mask.
- The large chart fills the card and keeps its proportions, so it also fits a narrow card.
- The gap between value and chart is 16px (the RTL value). LTR Figma has 24px, but that space is empty there: positions are the same.
- `Featured icon` is not a component of this library yet. Its circle is part of Metric until it exists.

## Figma oddities

- `_Change` Type 01 Negative still points up. Built with a down arrow, because colour alone must not carry the trend.
- RTL large card: value on the left, change on the right. RTL small card: value on the right. Built with the value at the reading start in both.
- The Arabic label is `#1f2a37`, the English one `#384250`. Built with `#384250`.
- The note sits on the bottom edge of the row, but in the RTL large card it is centred. Built on the bottom edge.
- `_Change` has no RTL version: the arrow stays left of the number. Kept.
- `_Large Chart` Realistic Positive has a marker line of 1.57px, and Realistic Negative is 63.81px high. Built with 2px and 64px.
- The ring has a white fill only in Wavy Positive. Built without a fill.
- The `Line` of Wavy Positive has a white fill property. It draws nothing useful and is not built.

## Intentional Deviations From Figma

- In a card narrower than 360px the small chart moves below the number, and the info row and the actions wrap. Figma has no such state.

## Known Issues

- None known.

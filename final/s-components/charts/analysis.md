# Component Analysis

- **Manifest path:** `final/s-components/charts/manifest.json`
- **Component name:** Charts

## Source

Figma sets `Line Chart` (2), `Bar Chart` (2), `Pie Chart` (48), `_Line Chart`, `_Bar Chart`, `_Legend`, `_Mark`, `_X-axis`, `_Y-axis`, `_Y-axis line`, `_X-axis label` and `_Y-axis label`, read through the Figma API. Line and bar shapes were read from the exported SVG.

## Values

| Part | Figma |
|---|---|
| All text | 14/20, `#384250`; axis titles Medium, the rest Regular |
| Legend | 8px mark, 8px to the text, 12px between items; at the end for line and bar, centred 24px below a pie |
| Grid | 1px `#f3f4f6`, nine lines over 153.5px |
| Y axis | Title 20px, gap 8, tick column 38px, gap 8, then the grid |
| Line | 2px, round ends, `#074d31`, `#1b8354`, `#b8eacb`; area under series 1 at 10%, fading to 0 |
| Wavy | Cubic curves with both control points halfway between two points |
| Bars | 32px wide, stacked, 6px top corners, on top of the zero line; `#1b8354`, `#54c08a`, `#e5e7eb` |
| Month labels | 16.5px below the zero line in the line chart, 7.5px in the bar chart |
| Pie | 240px, hole 50% |
| Pie, brand | `#1b8354`, `#54c08a`, `#b8eacb`, `#079455`, `#14573a`, `#074d31` |
| Pie, colour | `#f7d54d`, `#88d8ad`, `#fdb022`, `#53b1fd`, `#80519f`, `#f97066` |

## Implementation Decisions

- The table in the markup is the only source of data. `charts.js` draws from it and hides it on screen only.
- The drawing uses the real width of its container, so the text stays 14px at every size.
- The y axis has at most eight steps of 1, 2, 2.5 or 5 times a power of ten, and always includes zero.
- Slice 1 ends at six o'clock and the others follow counter-clockwise, as in every brand variant. The pie is not mirrored in RTL, as in Figma.
- `_Mark` Square=Yes draws a circle and Square=No a rounded square. The class `charts--square` gives the rounded square.

## Figma oddities

- The grid lines are 22px apart above 400 and 17px below it. A linear axis cannot do that; the steps here are equal. The first and the last line are where Figma has them.
- All three legend marks of the line chart are `#1b8354`. Built in the colour of each line.
- The line sample starts 2px after the grid in LTR and at the grid in RTL. Built at the grid.
- The gradual sample has uneven distances between its points. Built with equal distances.
- The bars start 11px after the axis with a 72px pitch in LTR, and have uneven distances in RTL. Built in equal bands.
- In RTL the month order is mirrored but the sample shape is not. Here the data follows its month.
- The x title of the line chart is 2px lower than its frame.
- The coloured pies with 4, 5 and 6 series have another slice order in each variant. Built with the brand order.
- The sample label "Fab" is a typing mistake for "Feb".

## Intentional Deviations From Figma

- Figma has fixed sample widths (512, 549, 515 and 606). The charts fill their container.
- Figma has three colours for line and bar charts. Colours 4 to 6 reuse the brand chart colours.
- Not in Figma, needed for real data: one point (a dot in the size of the legend mark), gaps, zero, negative values, shortened labels, tooltips and the empty ring (`#f3f4f6`, the colour of the pie background in Figma).

## Known Issues

- `#b8eacb` and `#e5e7eb` have a low contrast on white, as in Figma. The table carries the exact values.
- If the page changes its direction or language at runtime, call `update()`.

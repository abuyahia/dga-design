# Charts — Contract

Shows numbers as lines, stacked bars or a pie. The data is an HTML table inside the component; `charts.js` draws the chart from it.

## HTML

| Element | Role |
|---|---|
| `.charts[data-charts]` | `figure` around drawing and data |
| `.charts__data` | Holds one `table.table` with a `caption` that names the chart |
| `thead` | First cell: name of the categories, used as x title. Next cells: one series each |
| `tbody` | One row per category: `th[scope="row"]`, then one number per series |

A pie has one value column, and every row is a slice. Load `table.css`, `charts.css` and `charts.js`.

## Modifiers

| Class | Use |
|---|---|
| `.charts--line` | Straight lines; add `.charts--wavy` for curves |
| `.charts--bar` | Stacked bars |
| `.charts--pie` | Pie; add `.charts--donut` for the hole and `.charts--color` for the coloured palette |
| `.charts--square` | Square legend marks |
| `.charts--with-table` | Keeps the table visible below the drawing |

| Attribute | Use |
|---|---|
| `data-y-title` | Title of the y axis; no attribute, no title |
| `data-x-title` | Other text for the x title, or `false` for none |
| `data-legend="false"` | No legend |
| `data-value` on a cell | Exact number when the cell text is not a plain number, such as "1.2 million" |

## Data rules

- Numbers may use Arabic digits, thousands separators and `%`. An empty cell is a gap, not zero. In a pie it also leaves the legend; the other parts keep their colours.
- At most six series, or six slices. With more, or without any number, or with a negative slice, the table is shown instead of a drawing.
- A pie with total zero is an empty grey ring. A single point is a dot.
- Long category names are skipped or shortened to fit; the table and the tooltip keep the full name.

## Accessibility

- The drawing is `aria-hidden`; assistive technology reads the table. Do not hide the table yourself.
- Tooltips work with a mouse only. When users need the exact values on screen, use `.charts--with-table`.
- Series differ by colour only in the drawing. Name the important message in the text next to the chart.

## RTL

The y axis stands at the reading start and the first category is next to it. The pie is the same in both directions. This needs only `dir="rtl"` on a parent. Digits stay Latin, as in Figma.

## JavaScript

`charts.js` starts on every `[data-charts]`. `PlatformCharts.mount(element)` starts a chart that is added later and returns `{update}`; call `update()` after a change of the table, the direction or the language. The chart redraws by itself when its width changes. Without JavaScript the table is shown.

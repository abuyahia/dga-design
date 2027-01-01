# Table — Component Contract

```
contract_version: 1.0.0
component_id: table
status: beta
category: data-display
figma: Components Library — Platforms Code, node 5698-36892
```

## Purpose

Presents tabular data (indicators, quarterly figures, schedules) with native
table semantics. Use it only for data that has real rows and columns; use List
or Heavy Content metadata lists for label/value pairs.

## Structure

- `div.table-wrapper[role=region][tabindex=0][aria-labelledby]` — scrolls
  horizontally inside its container so the page never scrolls sideways; it is
  focusable so keyboard users can scroll it.
- `table.table` with a required visible `caption.table__caption`.
- `thead.table__head` → `th.table__header-cell[scope=col]`.
- `tbody.table__body` → `td.table__cell`; optionally the first cell is
  `th.table__cell.table__cell--row-header[scope=row]`.
- Cell text is wrapped in `<bdi>` so numbers and mixed-direction values stay
  readable in RTL and LTR.

## Implemented (from Figma)

Default variant: 48px header on `--gray-100` with 12/18 `--gray-700` text,
weight 500, column dividers between header cells, 64px body rows with 16/24 text and
1px `--gray-300` row dividers, 8×16 cell padding. Tokens: `--table-*` in
`token.css`. Logical properties only; RTL needs no separate styles.

| Class | Use |
|---|---|
| `.table-wrapper--contained` | 1px border and 8px corners around the table. The border is inside the 48px and 64px rows |
| `.table--striped` | Every second row on `--gray-50` (Figma: Alternating rows) |
| `.table--equal` | Columns of one width, at least 100px each; long headings wrap. Set `--table-columns` to the number of columns |

When a heading above the table already shows its name, add `sr-only` to the caption; the table keeps its name for assistive technology.

Source of the three modifiers and of the header weight: the statistics page of the e-Participation Template (`lfR0rfX3WLG3uFQcI6uEgk`, node 207:21298).

## Not yet implemented

Compact variant, row selection (checkbox), sortable headers and row action
buttons. The pasted Figma export was truncated before them; add them from a
complete export. Selection and sorting also require JavaScript and a real data
use case.

## Rendering

`scripts/table_markup.py` → `render_table({'id', 'caption', 'columns', 'rows',
'row_headers', 'contained', 'striped', 'equal', 'caption_hidden'}, render)`. The
last five are optional booleans. All text is escaped; every row must have one
cell per column.

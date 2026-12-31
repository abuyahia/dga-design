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
column dividers between header cells, 64px body rows with 16/24 text and
1px `--gray-300` row dividers, 8×16 cell padding. Tokens: `--table-*` in
`token.css`. Logical properties only; RTL needs no separate styles.

## Not yet implemented

Compact, Alternating rows and Contained variants, row selection (checkbox),
sortable headers and row action buttons. The pasted Figma export was truncated
before those variants; add them from a complete export. Selection and sorting
also require JavaScript and a real data use case.

## Rendering

`scripts/table_markup.py` → `render_table({'id', 'caption', 'columns', 'rows',
'row_headers'}, render)`. All text is escaped; every row must have one cell per
column.

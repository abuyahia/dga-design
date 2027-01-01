# Structured List — Contract

Shows a small set of related facts under short column headings, or lets the user pick single cells.

## Structured List or Table

| | Structured List | Table |
|---|---|---|
| Use | A few short facts, or cells to choose from | Data to compare, sort, filter or page through |
| Header | No background, medium 12px text | Grey background |
| Lines | Row and column dividers can each be switched off | Fixed dividers |
| Selection | Per cell | Per row |

## Why these elements

- Read-only: a native `table`. Every value belongs to a row and to a column heading, and screen readers read that heading with the value. A `dl` holds one name for each group of values, so it cannot describe rows with several columns.
- Selectable: the same table with one native checkbox in each cell. Figma puts a Checkbox in every cell, so each cell is an independent choice and more than one can be on.

## HTML

| Element | Role |
|---|---|
| `.structured-list` | Frame and scroll region: `role="region"`, `tabindex="0"`, `aria-label` |
| `.structured-list__table` | `table` with its own name (`aria-label` or a `caption`) |
| `.structured-list__header-cell` | `th scope="col"` |
| `.structured-list__heading`, `__heading-text`, `__icon`, `__help-icon` | Optional header icons, both decorative |
| `.structured-list__row`, `.structured-list__cell` | `tr` and `td` |
| `.structured-list__option` | `label` around the control and `.structured-list__option-text`; it covers the whole cell |

The checkbox markup comes from `final/components/checkbox`, size `--sm`. It is a `span.checkbox` here, because a label cannot hold another label.

## Modifiers

| Class | Use |
|---|---|
| `--compact` | Rows of 48px, not 64px |
| `--contained` | Frame with an 8px radius; the last row loses its divider |
| `--no-row-divider`, `--no-col-divider` | Hide the body dividers; the header keeps its own |

## Accessibility

- The option text names the checkbox. Add `aria-describedby` with the id of the column heading when the text alone is not clear.
- Tab moves between cells, Space selects. The focused cell shows a 2px frame.
- Disabled cells: `disabled` on the input and `checkbox--disabled` on its `span`.
- Do not put links or buttons in a selectable cell: the label covers them.

## Small screens

The columns share the width and the text wraps. If a long word does not fit, only the list scrolls, not the page.

## RTL

`dir="rtl"` on a parent is enough: columns, dividers and checkboxes follow the reading direction.

## JavaScript

None. Listen for the native `change` event.

# Table — extracted Figma specification

Source: Components Library — Platforms Code (Community), node `5698-36892`,
variant `RTL=False, Alternating rows=False, Compact=False, Contained=False`.
The pasted plugin export was truncated at 50,000 characters, so only the
default variant's header and the first rows were available. Compact,
Alternating rows and Contained variant values are **not yet received**.
Alternating rows and Contained were taken later from node 207:21298 of the e-Participation template file; see `table.contract.md`. Compact is still missing.

| Part | Figma value | Token |
|---|---|---|
| Header row height | 48 | `--space-48` |
| Header background | #F3F4F6 | `--gray-100` |
| Header bottom stroke / column dividers | 1px #D2D6DB | `--gray-300` |
| Header text | 12/18, #384250 | `--fs-text-xs` / `--lh-text-xs`, `--gray-700` |
| Cell padding | 8 block × 16 inline, gap 8 | `--space-8`, `--space-16` |
| Body row height | 64 | `--space-64` |
| Body text | 16/24, #161616 | `--fs-text-md` / `--lh-text-md`, literal (same as accordion/button) |
| Row divider | 1px #D2D6DB bottom | `--gray-300` |
| Body column divider | only after the selection column | — |
| Cell content types | text, Link (#1B8354 16/24), Tag, Status Tag, checkbox, sort icon (20×20), row action icon button (32×32) | reuse Link, Tag, Status Tag, Checkbox, Button |

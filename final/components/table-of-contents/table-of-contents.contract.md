# Table of Contents — Component Contract

```
contract_version: 1.0.0
component_id: table-of-contents
status: stable
category: navigation
```

## Purpose

Provides an in-page outline for long content. Each item is an anchor whose fragment matches the `id` of a page section. Native links remain functional without JavaScript.

## Structure

- `.table-of-contents` is a `nav` with a descriptive accessible label.
- `.table-of-contents__header` contains the context label and page title.
- `.table-of-contents__list` is an ordered list whose visual numbering is removed.
- `.table-of-contents__link` targets one section in the current page.
- `.table-of-contents__list-item--nested` marks a subsection: a neutral line 16px from the edge, and the text 32px from it.

## States (Figma: TOC Item)

| State | Bar on the edge | Background | Text |
|---|---|---|---|
| Default | None | None | `--gray-700` |
| Hovered | `--gray-400` | `--gray-100` | `--color-text-strong` |
| Pressed | `--gray-800` | `--gray-200` | `--color-text-strong` |
| Current | `--sa-600` | None | `--color-text-strong`, semibold |
| Focused (keyboard) | None, also on the current entry | Inner outline of 2px | As before the focus |

The bar stays on the edge of the list at both levels. Figma also has a third level (H4), which is not built yet.

The active link uses `aria-current="location"`. The optional template script updates this state when a link is activated or the reader scrolls. The server-rendered first item provides a useful initial state.

- A section is marked when its heading reaches 160px from the top of the window.
- The last sections of a page may never reach that line. They share the scrolling that is left, so each of them is marked in turn and the last one is marked at the end of the page.
- The entry opened by a click or by the address stays marked while its section is in place.
- When the contents scroll in their own box, the marked entry is kept in view there.

## Accessibility and behavior

- Use native anchor links and valid, unique section IDs.
- Keep the navigation before the article sections in DOM order.
- Use `aria-current="location"` on one link at a time.
- Do not use tab roles: items navigate within the document and do not switch panels.
- Section targets use `tabindex="-1"` so fragment navigation can move programmatic focus when needed.
- The component uses logical properties and needs no separate RTL markup.

## Responsive use

The component owns its internal presentation only. Its parent decides whether it appears beside or above the content. In the heavy page of the Content Page template it is 222px wide: a sticky column from 1024px, and a normal block above the text below that.

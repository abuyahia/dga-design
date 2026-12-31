# Component Analysis

- **Manifest path:** `final/s-components/second-nav-header/manifest.json`
- **Component name:** Second Nav Header

## Source

Figma sets `Second Nav Header` (4 variants) and `sub-header-Item` (4 variants), read through the Figma API. The manifest holds the LTR variants; the RTL gray variant was also read for order and positions.

## Detected Anatomy

A 1440×40 bar with 32px side padding. A 32px row holds the items (gap 16) and the tools (gap 6), 16px apart. A 1px line sits on the bottom edge, inside the 40px.
An item is a 24px icon, a 4px gap and 16/24 regular text. The four items are weather, date, time and location. The four tools are medium subtle icon buttons: microphone, zoom out, zoom in and an eye.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Style | Gray, Primary | default, `--primary` |
| Item Style | Default, On-color | Follows the bar |
| Show Divider | True, False | `--no-divider` |
| Show Content, Actions, Item 2–4, Action 2–4 | True, False | Leave the element out |
| RTL | No, Yes | Discarded: a mirror, handled by logical properties |

## Values

| | Gray | Primary |
|---|---|---|
| Background | `#f3f4f6` | `#1b8354` |
| Text and item icons | `#384250` | `#ffffff` |
| Line | `#d2d6db` | white 30% |

## Implementation Decisions

- The tools reuse Button. The line is a border that reads the Divider colour tokens, so no extra element is needed.
- The item icon has an accessible name, because "2:30 PM" or "Cloudy" alone does not say what it is.

## Figma Oddities

- In RTL the tools keep their LTR order (microphone on the left). Here they follow the reading direction like the items.
- The RTL time icon is `time-02`, the LTR one is `time-04`. The LTR icon is used in both.
- The tools are named Button 1, 2, 5 and 3 in Figma.

## Intentional Deviations From Figma

- Figma shows only the 1440px width. On narrow screens the row wraps with a 4px row gap, and side padding is 16px below 768px. This is a project decision, not a Figma value.

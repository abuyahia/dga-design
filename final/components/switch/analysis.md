# Component Analysis

- **Manifest path:** `final/components/switch/manifest.json`
- **Component name:** Switch

## Source

Figma sets `Switch` (20 variants) and `Switch Label` (4 variants), read through the Figma API. The manifest holds every variant.

## Detected Anatomy

`Track` (48×24) and `Thumb` (16×16, 4px from the outer edge). `Focus Ring` is an extra 56×32 layer that appears on hover, press and focus.
`Switch Label` adds a label row, helper text and an alert message with a 16px icon.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| On | False, True | `:checked` |
| State | Default, Hovered, Pressed, Focused, Disabled | `:hover`, `:active`, `:focus-visible`, `:disabled` |
| Trail switch | False, True | `.switch-field--trailing` and markup order |
| RTL | False, True | Discarded: a mirror, handled by logical properties |

## State values

| State | Off (border and thumb) | On (track) | Ring |
|---|---|---|---|
| Default | `#0d121c` | `#1b8354` | — |
| Hovered | `#4d5761` | `#14573a` | 4px `#f3f4f6`, round |
| Pressed | `#6c737f` | `#104631` | 4px `#f3f4f6`, round |
| Focused | `#0d121c` | `#1b8354` | 2px, radius 2: off `#0d121c`, on `#161616` |
| Disabled | border `#9da4ae`, thumb `#d2d6db` | `#d2d6db`, no thumb shadow | — |

## Implementation Decisions

- The ring and halo are one pseudo-element, not markup.
- The border stays 1px when the switch is on and takes the track colour. The result looks the same as Figma and the thumb offset stays constant.
- The label field takes the available width up to 382px, the Figma frame width.

## Intentional Deviations From Figma

- The thumb slides and colours fade; Figma has no motion data. Both stop under `prefers-reduced-motion`.
- The hidden check icon inside the thumb is not built: it is switched off in every Figma variant.

## Known Issues

- Figma uses two different blacks for the focus ring (off and on). Both values are kept as drawn.
- Figma has no disabled label colour, so the label keeps its normal colour.

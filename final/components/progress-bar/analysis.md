# Component Analysis

- **Manifest path:** `final/components/progress-bar/manifest.json`
- **Component name:** Progress Bar

## Source

Figma sets `Progress Bar` (48 variants) and `Circular Progress Bar` (40 variants), read through the Figma API. The manifest holds the LTR half; the RTL half was compared with it.

This is not `progress-indicator`, which shows the steps of a journey.

## Detected Anatomy

- Linear: Label (the Label component), track with fill, helper row with a 16px icon. Large also has the percentage inside the fill, at its end.
- Circular: `Track` ring, `Tail` arc with round ends inside its length, and a centred column with the percentage or a state icon, and a text from 120px up.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Size (linear) | Small, Medium, Large | `--sm`, base, `--lg` |
| Size (circular) | 64, 80, 120, 160, 200px | `--xs`, `--sm`, base, `--lg`, `--xl` |
| Style | Primary, Neutral | base, `--neutral` |
| Percentage, Success, Error | 20%, 50%, 100% - Success, 0% - Error | `--progress-bar-value`, `--success`, `--error` |
| RTL | No, Yes | Logical properties for the bar; the ring is the same in both directions |

## Values

| Linear | Bar | Radius | Label | Helper |
|---|---|---|---|---|
| Small | 4 | 4 | 14/20 | 12/18 |
| Medium | 8 | 4 | 16/24 | 14/20 |
| Large | 16 | 8 | 16/24 | 14/20 |

| Circular | Ring width | Percentage | Text | Icon |
|---|---|---|---|---|
| 64 | 3.84 | Bold 14/20 | — | 24 |
| 80 | 7.2 | Bold 18/28 | — | 32 |
| 120 | 9.6 | Bold 24/32 | 14/20 | 40 |
| 160 | 14.4 | Bold 30/38 | 16/24 | 48 |
| 200 | 20 | Bold 36/44 | 20/30 | 64 |

Ring width = radius × (1 − inner radius ratio in Figma). Fill: `#1b8354`, neutral `#384250`, success `#079455`, error `#d92d20`. Texts: `#384250`, success `#067647`, error `#b42318`. Track `#f3f4f6`.

## Figma oddities and the rule chosen

- **Label size in Medium:** 16/24 while running, 14/20 in success and error. Built as 16/24 in every state, so nothing jumps when the process ends.
- **Gap in Medium Neutral** (20% and 50%) is 8px; every other variant has 4px. Built as 4px.
- **Track colour** is `#d2d6db` or `#e5e7eb` in the success and error variants. It is never visible, because the fill covers the whole track. Built as `#f3f4f6`.
- **"20%"** is drawn 60px wide on a 320px track (18.75%). Built as a true 20%.
- **"0% - Error"** shows a full red bar with the text "0%". Built that way: the error state fills the bar and keeps the real value.
- **Small** has a separate background layer; the other sizes put the fill inside the track. No visible difference.

## Not defined in Figma

- **Direction of the ring.** Only 50% is drawn: the top half, the same in LTR and RTL. The arc layer has start angle 90°, end angle -90° and rotation 90°, which is from the right, over the top, to the left. The code uses that for every value, in both directions. No picture of another value exists to confirm it.
- Values between 1% and 100% other than 20% and 50%. In Large the fill never gets narrower than its text, so very small values look a little longer than they are.
- Motion: the fill and arc move with the normal transition and stop moving under `prefers-reduced-motion`.

## Known Issues

- White 12px text on `#079455` (Large, success) has a contrast of about 3.9:1, below 4.5:1. The colours are from Figma. The value is also in `aria-valuenow` and the result in the helper text.
- The Large text line is 18px high in a 16px bar, as in Figma. The digits fit.

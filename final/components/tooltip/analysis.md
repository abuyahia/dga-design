# Component Analysis

- **Manifest path:** `final/components/tooltip/manifest.json`
- **Component name:** Tooltip

## Source

Figma page 5286:30929, sets `Tooltip` (52 variants) and `Help Icon` (48 variants), read through the Figma API. The manifest holds the 26 and 24 LTR variants; the layer boxes of all RTL variants were read separately and compared.

## Detected Anatomy

`Content` (padding 8, gap 8, radius 4) with a 18px `Feedback Icon`, a title and a text. `Beak` is a 28×6 frame outside the content with a 12×6 shape.
`Help Icon` is a 20px icon in a 28px frame; the tooltip frame touches that frame, so the beak is 4px from the icon.

## Detected Axes

| Axis | Values | Implementation |
|---|---|---|
| Inverted | False, True | `.tooltip--inverted` |
| Beak placement | None, Top, Bottom, Left, Right | `data-beak` |
| Beak Alignment | Start, Center, End | `data-beak-align` |
| Open | False, True | `:popover-open` |
| Placement, Alignment | Top/Bottom/Left/Right, Start/Center/End | `data-placement`, `data-align` |
| Title, Icon | Boolean | Leave the element out |
| RTL | False, True | Text and icon only, see below |

## Values

| Part | Default | Inverted |
|---|---|---|
| Box | `#ffffff` | `#1f2a37` |
| Title, 12/18 semibold | `#1f2a37` | `#f9fafb` |
| Text, 12/18 regular | `#384250` | `#f3f4f6` |
| Icon | `#384250` with a white mark | same |

Help icon: `#9da4ae` closed, `#384250` open.

## RTL decision

The pictures and the layer boxes show that RTL mirrors only the content. Left and Right stay on their side, and Start is the left end in both directions. The code keeps this. The beak is placed with `mask-position` and the popup with `translate`; both count from the physical left, so no RTL rule is needed.

## Intentional Deviations From Figma

- The hint is as wide as its text up to 240px. Figma draws a fixed 240px frame and calls it the maximum width.
- The shadow belongs to the box; the beak has none. Figma puts the effect on the group.
- No animation: the Figma prototype changes at once on hover.
- Flip and shift at the viewport edge are not in Figma. They are needed so the text is never cut off at 320px.
- The focus ring of the help icon is not in Figma; it uses the shared focus tokens.

## Figma oddities

- `Beak Alignment` exists for `Beak placement=None` only as Start; it has no effect.
- In the side variants the box is 234px because the 6px beak is counted in the 240px.
- The beak layer has two names, `Polygon` and `Polygon 1`.

## Known Issues

- The closed help icon `#9da4ae` has about 2.5:1 contrast on white, below the 3:1 that WCAG 1.4.11 asks for. The value is kept as drawn.
- The question-mark icon is the Figma `Feedback Icon` (Neutral-?). It is inlined because the library has no Feedback Icon component here.

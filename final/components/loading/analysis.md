# Component Analysis

- **Manifest path:** `final/components/loading/manifest.json`
- **Component name:** Loading

## Source

Figma set `Loading` (84 variants), read through the Figma API, including the exact arc data and the prototype links between the frames.

## Detected Anatomy

`Track`: a full ring. `Tail`: a quarter of the same ring with round ends that stay inside the quarter.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Size | xx Small, x Small, Small, Medium, Large, x Large, xx Large | `--2xs`, `--xs`, `--sm`, base, `--lg`, `--xl`, `--2xl` |
| Style | Neutral, Primary, On-Color | base, `--primary`, `--on-color` |
| Indicator | 1, 2, 3, 4 | Frames of the animation, not variants |

## Values

| Size | Box | Inner radius ratio | Ring width |
|---|---|---|---|
| xx Small | 20 | 0.80 | 2 |
| x Small | 24 | 0.83 | 2.04 |
| Small | 28 | 0.86 | 1.96 |
| Medium | 32 | 0.81 | 3.04 |
| Large | 36 | 0.83 | 3.06 |
| x Large | 40 | 0.85 | 3 |
| xx Large | 44 | 0.82 | 3.96 |

Figma stores the ring as a ratio. Ring width = radius × (1 − ratio); the exact results are kept in the tokens.

| Style | Track | Tail |
|---|---|---|
| Neutral | `#f3f4f6` | `#161616` |
| Primary | `#f3f4f6` | `#1b8354` |
| On-Color | white 30% | white |

## Animation

The frames go 1 → 2 → 3 → 4 → 1: top right, bottom right, bottom left, top left. Each link is a linear Smart Animate of 250ms after a delay of 1ms. That is one clockwise turn in one second, built as one linear CSS rotation of 1000ms.

## Implementation Decisions

- The geometry comes from CSS (`r`, `stroke-width`, `stroke-dasharray`), so one markup serves all sizes.
- Medium is the size without a modifier. The default variant in Figma is xx Small.
- The status text is not in Figma; it is needed for screen readers.

## Intentional Deviations From Figma

- The four delays of 1ms are left out (1000ms instead of 1004ms).
- The ring stops under `prefers-reduced-motion`; Figma says nothing about this.

## Known Issues

- The ratio changes from size to size without a clear rule (Small has a thinner ring than xx Small). Kept as drawn.
- Medium has a corner radius of 1000 on its frame, the other sizes have none. It has no visible effect.
- The Neutral and Primary tracks are `#f3f4f6`, so they are almost invisible on a grey background.

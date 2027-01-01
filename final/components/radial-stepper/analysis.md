# Component Analysis

- **Manifest path:** `final/components/radial-stepper/manifest.json`
- **Component name:** Radial Stepper

## Source

Figma sets `Radial Stepper` (30 variants) and `Circular Stepper` (120 variants), read through the Figma API. The manifest holds the LTR half; texts, colours and arcs of the RTL half were read too.

## Detected Anatomy

A `Circular Stepper` (track, arc, centred count) and a text column: previous step (hidden by default), step name, description, next step.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Size | 40, 48, 64, 80, 120px | `--xs`, `--sm`, base, `--lg`, `--xl` |
| Style, On-Color | Primary, Neutral, On-Color | base, `--neutral`, `--on-color` |
| Indicator | 1 to 4 of 4 | `--radial-stepper-value`, `--radial-stepper-total` |
| RTL | Mirrored | Logical properties; the arc is mirrored with `:dir(rtl)` |

## Values

| Size | Ring width | Count (Bold) | Name (SemiBold) | Other texts (Regular) |
|---|---|---|---|---|
| 40 | 2.4 | 8.75/12.5 | 12/18 | 10/14 |
| 48 | 2.88 | 10.5/15 | 14/20 | 12/18 |
| 64 | 3.84 | 14/20 | 14/20 | 12/18 |
| 80 | 7.2 | 18/28 | 16/24 | 14/20 |
| 120 | 9.6 | 24/32 | 20/30 | 14/20 |

Ring width = radius × (1 − inner radius ratio in Figma). Gap between ring and text 8, between texts 4, end padding 16.

| Part | Primary | Neutral | On-Color |
|---|---|---|---|
| Arc | `#1b8354` | `#161616` | white |
| Track | `#e5e7eb` | `#e5e7eb` | white 30% |
| Count | `#384250` | `#384250` | white |
| Name | `#1f2a37` | `#1f2a37` | white |
| Description | `#384250` | `#384250` | white 80% |
| Previous, next | `#6c737f` | `#6c737f` | white 70% |

## Figma oddities and the rule chosen

- **Direction:** the arc runs counter-clockwise in LTR and clockwise in RTL, in all 120 variants. This is unusual, but it is drawn the same way everywhere, so it is kept.
- **120px Primary, LTR:** the description is `#6c737f`. All other variants, also 120px Primary in RTL, have `#384250`. Built as `#384250`.
- **Neutral, 4 of 4, 40px** has other start and end angles than its neighbours. The closed ring looks the same.
- The count is moved by up to 1px between styles. Built centred.
- "On-Color=True" exists only with Style=Primary, and uses the On-Color ring.

## Implementation Decisions

- Any number of steps works; Figma draws only four.
- `final/components/progress-indicator` draws its own ring summary on mobile (a border, 64px). It was looked at and not changed.

## Intentional Deviations From Figma

- The arc length changes with the normal transition, and at once under `prefers-reduced-motion`. Figma has no motion data.

## Known Issues

- Texts of 8.75, 10 and 10.5px are very small. They come from Figma and are kept.

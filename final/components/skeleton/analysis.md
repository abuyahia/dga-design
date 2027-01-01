# Component Analysis

- **Manifest path:** `final/components/skeleton/manifest.json`
- **Component name:** Skeleton

## Source

Nine Figma sets, read through the Figma API: `_Skeleton Circle`, `_Skeleton Square`, `_Skeleton Rectangle`, `_Skeleton Line` (building blocks with Animation State Start and End), `Skeleton Circle`, `Skeleton Square`, `Skeleton Rectangle`, `Skeleton Line` (published shapes) and `Skeleton Component` (5 compositions). There are no RTL variants.

## Gradient and animation

| State | 0% | 50% | 100% |
|---|---|---|---|
| Start | `#e5e7eb` | `#d2d6db` | `#9da4ae` |
| End | `#9da4ae` | `#d2d6db` | `#e5e7eb` |

- The gradient runs straight from left to right; its paint has 20% opacity in every shape.
- Prototype: 600ms wait, then a linear dissolve of 600ms to the other state, and the same way back. One loop is 2400ms.
- It is a dissolve between two still pictures, not a moving gradient. It is built as two layers whose opacity changes.

## Detected Axes

| Shape | Values | CSS |
|---|---|---|
| Circle | 24, 48, 64, 80, 120, 170, 240 | `--2xs` to `--2xl` |
| Square | same; radius 2, 2, 4, 4, 8, 8, 16 | `--2xs` to `--2xl` |
| Rectangle | height 24, 32, 40; long 320, short 59, 75, 90; radius 4 | `--sm`, base, `--lg`, `--short` |
| Line | 277×22, 277×14; radius 8 | base, `--sm` |

| Composition | Layout |
|---|---|
| Chart and Content | 280 wide, centred, gap 24: circle 240, three lines with gap 12 |
| Image Content and Button | 280 wide, gap 24: picture 280×221, three lines, rectangle 59×24 |
| Image Profile Content and Button | The same with circle 24 and a line 67×14, gap 4 |
| Image Button and Text | 336 wide, gap 11: circle 48, then a line 277×14 and a rectangle 75×32 with gap 10 |
| Icon and List | 245 wide: square 48, then after 32 three lines 165×14 with gap 12 |

## Figma oddities and the rule chosen

- **Rectangle radius:** the building block has 8 for Short and 4 for Long. All published rectangles and all compositions use 4. Built as 4.
- **Square 170:** the building block has radius 8 and is named "282px-Card" although it is 170px; the published one has a frame with radius 8 and a shape with 16 inside. Built as 8.
- **Square 24:** the published frame has no radius, the shape inside has 2. Built as 2.
- **Middle stop** is at 49.5% or 50.5% in some circles and squares. Built as 50%.
- **Wait** is 800ms instead of 600ms in three rectangle variants. Built as 600ms.
- Published circles start with the End state, all other shapes with Start. Built with one start state, so that shapes side by side move together.
- **Icon and List** is 70px high in Figma, but its content is 66px. Built with the height of the content.

## Implementation Decisions

- Long rectangles, lines and compositions fill their container up to the Figma width, so they fit small screens.
- `--image` is the 280×221 picture of two compositions; in Figma it is a stretched square.

## Intentional Deviations From Figma

- No animation under `prefers-reduced-motion`.
- In forced colours the shapes get an outline, because 20% grey may be invisible there.

## Known Issues

- The shapes are very light (`#fafafb` to `#ebedef` on white) and hard to see on grey surfaces. The opacity is from Figma and kept.

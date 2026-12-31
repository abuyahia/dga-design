# Component Analysis

- **Manifest path:** `final/s-components/carousel/manifest.json`
- **Component name:** Carousel

## Source

Figma sets `Carousel` (3), `Carousel Controls` (6) and `Carousel Arrows` (60), read through the Figma API. The two arrow icons are the exported paths.

## Values

| Part | Figma |
|---|---|
| Dots, Arrows | Padding 32 and 24, gap 24 |
| Dots Only | No padding, 20px high |
| Arrows to content | 44px, centred on the content |
| Dots | 16, 12 or 8px, 8px apart; `#1b8354` selected, `#e5e7eb` not selected |
| Dots container | Padding 12; 4 and 12 in Dots Only |
| Arrow | Circle of 48, 40 or 32px; icon 24, 16 and 16px |
| Primary | `#1b8354`, hover `#166a45`, pressed `#104631`, disabled `#e5e7eb`; white icon |
| Subtle | No fill, hover `#f3f4f6`, pressed `#e5e7eb`; icon `#161616` |
| Disabled icon | `#9da4ae` |
| Focus | 3px ring `#161616`, 2px away from the circle |

## Implementation Decisions

- The slides are a scroll-snap row. Swiping, scrolling and the arrow keys of the browser work without JavaScript; dots and arrows need `carousel.js` and are not shown without it.
- The arrows are not a Button variant: they are round and have another focus ring and other icon sizes.
- `Icon only=True` exists only with `Style=Subtle` and `Icon only=False` only with `Style=Primary`, so it is one modifier.
- At the first and last slide an arrow has `aria-disabled` instead of `disabled`, so it keeps the keyboard focus.
- No autoplay: Figma shows none.
- The row is 8px larger than the content on each side, so focus rings inside a slide are not cut. The content stands exactly where Figma has it.

## Figma oddities

- In `Subtle, Medium` the focus ring is inside the circle layer, in the others next to it. The result is the same.
- One disabled variant has a hidden focus ring. Not built.
- Only medium dots are used inside `Carousel`.

## Intentional Deviations From Figma

- Figma shows both arrows active at the first slide. Here the arrow without a target slide has the Disabled state of `Carousel Arrows`.
- Figma has no RTL version. The row starts at the reading start, "previous" stands there, and the icons are mirrored.
- Below 768px the arrows stand under the slides, 8px apart. Figma has no narrow version, and 44px gaps leave no room for content.
- Figma has no focused dot. The ring of the arrows is used.

## Known Issues

- Dots of 12px with 8px gaps give a target of 20 by 28px, less than the 24px of WCAG 2.5.8. Large dots reach 24px.
- `#e5e7eb` dots have a low contrast on white, as in Figma.

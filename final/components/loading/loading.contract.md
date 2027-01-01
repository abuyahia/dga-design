# Loading — Contract

Shows that a process is running and that its length is not known. When the progress is known, use Progress Bar. When the shape of the coming content is known, use Skeleton.

## HTML

| Element | Role |
|---|---|
| `.loading` | Square box; `role="status"` |
| `.loading__spinner` | `svg` of the ring; `aria-hidden="true"` |
| `.loading__track`, `.loading__indicator` | Two empty `circle` elements, track first; CSS sets their geometry |
| `.sr-only` | Text for assistive technology, in the page language |

## Modifiers

| Class | Use |
|---|---|
| `.loading--2xs`, `--xs`, `--sm`, (medium), `--lg`, `--xl`, `--2xl` | 20, 24, 28, 32, 36, 40, 44px |
| (none), `.loading--primary`, `.loading--on-color` | Neutral, Primary, on a coloured surface |

## Accessibility

- Put the `role="status"` element in the page first and add its text when loading starts, so the change is announced.
- If visible text next to the ring already says the state, put `role="status"` on the parent and `aria-hidden="true"` on `.loading`.
- Set `aria-busy="true"` on the region that is loading, and remove it when the content is there.
- With `prefers-reduced-motion: reduce` the ring stands still. Show visible text for waits longer than a moment.

## RTL

The ring looks the same and turns clockwise in both directions, as in Figma, which has no RTL variants.

## JavaScript

None. Remove the element when the process ends.

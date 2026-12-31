# Skeleton — Contract

Holds the place of content that is loading, in about its final shape. Use it when the layout of the content is known. For a short wait or an unknown result, use Loading. When the progress is known, use Progress Bar.

## HTML

| Element | Role |
|---|---|
| `.skeleton` | One empty shape; always with a shape class |
| `.skeleton-group` | A ready composition, or your own column of shapes |
| `.skeleton-group__lines` | Column of lines |
| `.skeleton-group__profile` | Small picture with a name |

## Modifiers

| Class | Use |
|---|---|
| `.skeleton--circle`, `.skeleton--square` | With `--2xs`, `--xs`, `--sm`, (none), `--lg`, `--xl`, `--2xl`: 24, 48, 64, 80, 120, 170, 240px |
| `.skeleton--square.skeleton--image` | Full width, 221px high |
| `.skeleton--rectangle` | With `--sm`, (none), `--lg`: 24, 32, 40px high. Full width up to 320px, or `--short`: 59, 75, 90px |
| `.skeleton--line` | Text line, 22px high; `--sm` is 14px. Full width up to 277px |
| `.skeleton-group--chart`, `--media`, `--list` | Compositions with a centred, side by side, or list layout |

To make lines wider, set `--skeleton-line-width` on a parent.

## Accessibility

- The shapes mean nothing to a screen reader. Put `aria-hidden="true"` on `.skeleton-group`, or on each `.skeleton` outside a group.
- Put `aria-busy="true"` on the region that is loading, and set it to `false` when the real content is in place.
- Say that something is loading with one `role="status"` element outside the busy region, and change its text when loading ends.
- Never put links, buttons or real text inside a skeleton. Remove it, do not only cover it.
- If the user had the focus in the region, put it back on a sensible element after loading.

## Motion

The two gradient states dissolve into each other in a loop of 2.4 seconds. With `prefers-reduced-motion: reduce` the shapes stand still.

## RTL

Layouts follow `dir` on a parent. The gradient is the same in both directions; its two states are mirror images of each other.

## JavaScript

None.

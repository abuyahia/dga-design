# Tooltip — Contract

A short hint for one control. It repeats or explains what the control does; it never holds information the user cannot do without, and never a link or a button.

## HTML

| Element | Role |
|---|---|
| `.tooltip-anchor[data-tooltip]` | Wrapper around one trigger and one hint |
| Trigger | First child: a native button, link or form control with `aria-describedby="<id of the hint>"` |
| `.help-icon` | Ready trigger: a 20px question-mark button with a 28px pointer target; needs `aria-label` |
| `.tooltip` | The hint, `role="tooltip"` and a unique `id` |
| `.tooltip__icon`, `.tooltip__title`, `.tooltip__text` | Icon and title are optional |

`.tooltip` also works alone as a static box. Give it no `role` then.

## Options

| Attribute or class | Values |
|---|---|
| `data-placement` on the anchor | `top` (default), `bottom`, `left`, `right`: the side of the trigger |
| `data-align` on the anchor | `center` (default), `start`, `end`: which end of the hint sits over the trigger |
| `.tooltip--inverted` | Dark box |
| `data-beak`, `data-beak-align` on a static `.tooltip` | Side and position of the beak; the script sets them on a popup |

## Behaviour

- Opens on hover and on keyboard focus, and on tap or click of the trigger.
- Stays open while the pointer is over the trigger or the hint, so the text can be read and selected.
- Closes on Escape (focus does not move), when the pointer leaves, on blur, and on a press outside. Only one hint is open at a time.
- Escape closes only the hint, not a dialog around it.
- The popup is a native `popover` in the top layer: `overflow: hidden` parents do not cut it. If the wanted side has no room it flips; then it shifts to stay 8px inside the viewport, and the beak keeps pointing at the trigger.
- The width is the text width up to 240px.

## JavaScript

`tooltip.js` mounts every `[data-tooltip]`. For markup added later call `PlatformTooltip.mount(anchor)`; it returns `{open, close, isOpen}`. `tooltip:toggle` bubbles from the anchor with `detail.open`.

Without JavaScript, or without popover support, CSS opens the hint under the trigger. Escape does not work then.

## RTL

Text and icon follow `dir`. Left, Right, Start and End are physical sides in both directions, as in Figma: Start puts the beak near the left (or top) corner. On an Arabic page a trigger near the right edge therefore needs `data-align="end"`, or the script shifts the hint.

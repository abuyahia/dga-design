# Search Box — Contract

One field for a search query. Put it in `<form role="search">`; submitting and showing results belong to the page.

## HTML

| Element | Role |
|---|---|
| `.search-box[data-search-box]` | Root; the attribute mounts the script |
| `.label` | Visible label from the Label component; without it the input needs `aria-label` |
| `.search-box__field` | Border box; carries background, border, shadow and underline |
| `.search-box__icon` | Decorative search icon |
| `.search-box__input` | `input[type="search"]` with a non-empty `placeholder` |
| `.search-box__clear` | Clear button with `aria-label`; write it with `hidden`, the script removes it |
| `.search-box__divider` | `.divider.divider--vertical` between clear and voice; only together with the voice button |
| `.search-box__voice` | Optional real button with `aria-label` |
| `.tooltip-anchor[data-tooltip][data-placement="bottom"]` | Tooltip component around the voice button; the `.tooltip` has only a `.tooltip__title` with the button name, and the button has `aria-describedby` with its `id` |
| `.search-box__helper` | Optional help text, linked with `aria-describedby` |

Load `label.css` with `search-box.css`. With a voice button also load `divider.css`, `tooltip.css` and `tooltip.js`; without one they are not needed.

## Modifiers

| Class | Use |
|---|---|
| `.search-box--md` | 40px field (default is 48px) |
| `.search-box--filled-darker` | Gray field without a border, for white surfaces |
| `.search-box--filled-lighter` | Near-white field without a border, for gray surfaces |

The field is at most 320px wide, the Figma width. Set `--search-box-max-width` on a parent to change that.

## States

State comes from native attributes and focus: `readonly`, `disabled`, `:hover`, `:active`, `:focus-within`. There are no state classes. With `readonly` or `disabled`, also set `disabled` on the voice button.

## JavaScript

`PlatformSearchBox.mount(root)` returns `{input, clear}`. Calling it again returns the same object. `[data-search-box]` elements mount on load.

- Clear empties the input, returns focus to it, and fires a native `input` event, then `search-box:clear` (bubbles).
- The voice button has no behaviour here. Listen for its `click` event. Leave the button out when the page has no speech input.
- Without JavaScript the field works and the clear button stays hidden.

## Accessibility

- Tab order: input, clear (when shown), voice.
- The Tooltip component opens the voice hint on hover, keyboard focus and click. Escape closes it. It also opens on hover when the button is disabled.
- Icon buttons have a 28px target.

## RTL

`dir="rtl"` on a parent mirrors the order. The icons are not mirrored, as in Figma.

# Number Input — Contract

A field for a small number that people often change by one step. For codes, phone numbers and other digits that are not amounts, use Text Input.

## HTML

| Element | Role |
|---|---|
| `.number-input[data-number-input]` | Root; the attribute mounts the script |
| `.label` | Label component; add `.label--disabled` when the field is disabled |
| `.number-input__field` | Border box with background, border, shadow and underline |
| `.number-input__button[data-number-step="up"]` | Increase button, first in the field |
| `.number-input__input` | `input[type="number"]` with `min`, `max`, `step` as needed |
| `.number-input__button[data-number-step="down"]` | Decrease button, last in the field |
| `.number-input__helper` | Optional help or error text, linked with `aria-describedby` |

Load `label.css` with `number-input.css`.

## Modifiers

| Class | Use |
|---|---|
| `.number-input--md` | 32px field (default is 40px) |
| `.number-input--filled-darker` | Gray field without a border |
| `.number-input--filled-lighter` | Near-white field without a border; buttons have no fill |

## States

State comes from native and ARIA attributes: `disabled`, `readonly`, `aria-invalid="true"`. There are no state classes. Write `disabled` on both buttons too when the field is read-only or disabled, so the first paint is right; the script keeps them in step.

## Width

The field is 183px wide, the Figma width, and grows with a long value up to its container.

## JavaScript

`PlatformNumberInput.mount(root)` returns `{input, step(1 | -1), update()}`. Calling it again returns the same object. `[data-number-input]` elements mount on load.

- A click moves to the next value on the `min`/`step` grid. An empty field counts as 0. `step="any"` moves by 1.
- After a click the input fires native `input` and `change`, then the root fires `number-input:change` with `detail.value` (bubbles).
- The buttons are disabled at `min` and `max`. If the focused button becomes disabled, focus moves to the input.
- After setting `input.value` from code, call `update()`.
- Without JavaScript the field still accepts typing and the arrow keys; the buttons do nothing.

## Accessibility

- Native spinbutton: Arrow Up and Arrow Down change the value.
- Each button name has the action and the field label, for example "Increase: Visitors".
- The component does not validate. Set `aria-invalid` and the error text yourself.

## RTL

`dir="rtl"` on a parent puts the increase button at the right, as in Figma. Digits and the minus sign always read left to right.

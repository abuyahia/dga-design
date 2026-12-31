# Switch — Contract

Turns one setting on or off, and the change applies at once. For a choice that is submitted with a form, use Checkbox.

## HTML

| Element | Role |
|---|---|
| `.switch` | 48×24 box around the control |
| `.switch__input` | `input[type="checkbox"][role="switch"]`; owns keyboard, pointer, form value and state |
| `.switch__track` | Decorative track, thumb and halo; `aria-hidden="true"` and directly after the input |
| `.switch-field` | Optional wrapper with label, helper text and error |
| `.switch-field__row` | A `<label>`, so the text also toggles the switch |
| `.switch-field__label`, `__helper`, `__error` | Texts; helper and error are linked with `aria-describedby` |

## Modifiers

| Class | Use |
|---|---|
| `.switch-field--trailing` | Switch at the end of the row; put the label before the switch in the markup |

State comes from native attributes only: `checked`, `disabled`. There are no state classes.

## Accessibility

- A switch without `.switch-field` needs `aria-label` or `aria-labelledby`.
- With an error, set `aria-invalid="true"` and link the message with `aria-describedby`.
- Keep the label the same in both positions; `role="switch"` announces on and off.
- Space toggles the switch, Tab moves to it. Enter is not a switch key.
- The control is 24px high, the minimum target size; the label extends the target.

## RTL

The thumb starts at the reading start and moves to the reading end. This needs only `dir="rtl"` on a parent.

## JavaScript

None. Listen for the native `change` event to apply the setting.

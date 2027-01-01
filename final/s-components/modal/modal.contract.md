# Modal — Contract

Asks for an answer or a short task before the user goes on. For a message that needs no answer use Notification Toast or Inline Alert.

## HTML

| Element | Role |
|---|---|
| Opener | Any button with `data-modal-open="<dialog id>"` and `aria-haspopup="dialog"` |
| `dialog.modal[data-modal]` | Native dialog with `aria-labelledby` (title); add `aria-describedby` when the body is one short text |
| `.modal__header` | Optional `.modal__icon`, the `.modal__title`, optional close button |
| `.modal__close` | `btn-close` from Button with `data-modal-close` and `aria-label` |
| `.modal__body` | Text or any component |
| `.modal__actions` | Buttons `btn--md`, always in the order tertiary, secondary, primary |

Every modal needs a visible way to close: the close button or an action with `data-modal-close`.

## Modifiers

| Class or attribute | Use |
|---|---|
| `.modal--center` | Centres header and body |
| `.modal__body--custom` | Body holds a component: no space below it |
| `.modal__tertiary` | On the first button: keeps it at the start of the row |
| `.modal__actions--center`, `--fill`, `--stack` | Centred row, equal widths, or one button per line |
| `data-modal-dismiss="backdrop"` | A press on the backdrop closes the modal. Leave it out when the user could lose typed data |

Below 768px the modal is at most 320px wide and the actions stack with the primary button on top.

## Behaviour

- `showModal()` makes the page behind inert, keeps Tab inside and closes on Escape.
- Focus starts on the first control. Put `autofocus` on another control when that is better, for example the least harmful action.
- After closing, focus returns to the opener.
- A long body scrolls between header and actions, and gets `tabindex="0"` while it scrolls.
- The page behind does not scroll.

## JavaScript

`modal.js` serves every `data-modal-open` button. `PlatformModal.mount(dialog)` returns `{open(opener), close(value), dialog}`.

| Event on the dialog, bubbles | Detail |
|---|---|
| `modal:open` | `opener` |
| `modal:close` | `returnValue`: the `value` of the pressed `data-modal-close` button, empty after Escape, close button or backdrop |

Without JavaScript the modal does not open. Do not put content there that exists nowhere else.

## RTL

Only `dir="rtl"` on a parent. The close button and the primary button move to the left.

## Swap placeholder

`.swap-placeholder` (and `--sm`) marks a slot in documentation. It is not for product pages.

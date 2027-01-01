# Slideout Menu — Contract

A panel with links, or with custom content, that slides in over the page from a button. For actions on one element use Menu; for a short task or question use Modal.

## HTML

| Element | Role |
|---|---|
| Opener | `<button aria-haspopup="dialog" data-modal-open="<id>">` |
| `dialog.slideout-menu` | The panel, with `id`, `data-modal`, `data-modal-dismiss="backdrop"` and `aria-labelledby` set to the title |
| `.slideout-menu__header` | Heading and close button |
| `.slideout-menu__icon` | Optional 16px icon in a 32px circle, decorative |
| `.slideout-menu__title` | Heading element |
| `.slideout-menu__description` | Optional line under the title |
| Close button | `btn-close btn-close--xs` from Button with `data-modal-close` and `aria-label` |
| `.slideout-menu__body` | Everything below the header; this part scrolls |
| `nav.slideout-menu__nav` | Navigation with `aria-label` |
| `.slideout-menu__section`, `__label`, `__list` | Section with `aria-labelledby`, its heading, a `<ul>` of rows |
| `.slideout-menu__content` | Custom content instead of the nav; fills the space above the actions |
| `.slideout-menu__actions` | Optional row of buttons |

Place an `<hr class="divider">` between the sections and before the actions. For a line under the header, place one after `.slideout-menu__header`.

## Rows

Rows are links, `<a class="menu__item" href>` in an `<li>`, with the trailing elements of Menu. They have no `menuitem` role: this is site navigation, so Tab moves through the links. The current page has `aria-current="page"`.

For a second action beside the link use `<li class="menu__row">` with the link and a `.menu__action` button that has its own `aria-label`.

## Variants

| Class | Result |
|---|---|
| none | White background |
| `.slideout-menu--gray` | Gray background |

## Styles and script

Load `button.css`, `divider.css`, `menu.css` and `slideout-menu.css`, and `final/s-components/modal/modal.js`. There is no script of its own: opening, closing, backdrop presses, focus return and the `modal:open` and `modal:close` events are described in the Modal contract. `modal.css` is not needed.

## Behaviour

- Focus moves into the panel, stays there, and returns to the opener after closing.
- Escape, the close button and a press on the backdrop close the panel. Remove `data-modal-dismiss` to ignore the backdrop.
- The page behind does not scroll.
- The panel slides in and out. With `prefers-reduced-motion: reduce` it appears and disappears at once.
- Below 346px the panel takes the full width.

## RTL

Only `dir="rtl"` on a parent. The panel opens from the reading start: left in LTR, right in RTL.

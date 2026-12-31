# Nav Drawer — Contract

Side navigation with two link levels. It sits in the page, or opens above it as a modal dialog.

## HTML

| Element | Role |
|---|---|
| `.nav-drawer` | Panel. A `<div>` in the page, a `<dialog>` for the modal version |
| `.nav-drawer__header` | Optional 72px header with the logo and, in the modal version, the close button |
| `.nav-drawer__logo` | Link to the home page around the logo image |
| `.nav-drawer__nav` | `<nav>` with its own `aria-label`; it scrolls when the content is taller |
| `.nav-drawer__list` | `<ul>` of level 1 |
| `.nav-drawer__sublist` | `<ul>` of level 2, directly after its parent button |
| `.nav-drawer__item` | `<a href>` for a page, `<button type="button" aria-expanded aria-controls>` for a parent |
| `.nav-drawer__icon`, `__label`, `__chevron` | Parts of an item: 16px icon, text, 16px chevron (parents only) |
| `.nav-drawer__divider` | Empty `<li aria-hidden="true">` that draws a line |

A badge is `tag tag--xs tag--rounded` from Tag, after the label. On green add `tag--on-color`. For a badge such as `+99` set `dir="ltr"` on `tag__text`, so the plus sign stays first in Arabic.

## Modifiers

| Class | Use |
|---|---|
| (none) | White background |
| `.nav-drawer--gray` | Half-transparent white over a gray page |
| `.nav-drawer--green` | Green background with light items |
| `.nav-drawer--overlay` | Shadow and blur; use it with `<dialog>` |

There are no state classes. State comes from `aria-current="page"`, `aria-expanded`, `disabled` and `aria-disabled="true"`.

## Attributes for JavaScript

| Attribute | Use |
|---|---|
| `data-nav-drawer` | On the panel: mount it |
| `data-collapsed` | On a parent button: start closed. A group that holds the current page stays open |
| `data-nav-drawer-open="id"` | On any button: open the dialog with this id |
| `data-nav-drawer-close` | On a button inside the dialog: close it |

`window.PlatformNavDrawer.mount(root)` mounts panels added later. It is safe to call twice.

`nav-drawer:toggle` bubbles from the group button or the dialog, with `detail = { type: 'group' | 'drawer', expanded }`.

## Accessibility

- Tab moves through items; Enter and Space open and close a group; Enter follows a link.
- In the modal version focus stays inside, Escape and a click outside close it, and focus returns to the button that opened it.
- Give the dialog an `aria-label`, and include the close button: touch screen readers have no Escape key.
- A disabled link has no `href` and uses `role="link" aria-disabled="true"`.
- Icons are decorative. For an external link give the icon `role="img"` and an `aria-label`.

## Without JavaScript

Write every parent with `aria-expanded="true"`, so all links are visible. The modal version needs JavaScript; keep the same links somewhere else on the page.

## RTL

The indicator, icons, border and dialog position follow the reading direction. Set `dir="rtl"` on a parent.

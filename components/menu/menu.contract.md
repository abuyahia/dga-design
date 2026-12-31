# Menu — Contract

A list of actions or quick choices opened from a button. For site navigation use links in Navigation Header, Nav Drawer or Slideout Menu; for a form value use Select.

## HTML

| Element | Role |
|---|---|
| `.menu-anchor[data-menu]` | Wrapper: first the button, then the panel |
| Button | `btn btn--menu` from Button with `aria-haspopup="menu"` and `aria-expanded="false"` |
| `.menu` | `role="menu"` with `aria-label` or `aria-labelledby` |
| `.menu__section` | `role="group"` with `aria-labelledby`; a line separates sections |
| `.menu__label` | Group title, optional |
| `.menu__group` | Holds the rows, `role="none"` |
| `.menu__item` | One row, see below |
| `.menu__icon`, `.menu__text` | Optional 24px icon, label |

`data-align="end"` on the anchor lines the panel up with the end of the button.

## Item types

| Item | Markup |
|---|---|
| Action | `<button type="button" role="menuitem">` |
| Link | `<a href role="menuitem">` |
| One of a group | `role="menuitemradio"` with `aria-checked`; choosing it closes the menu |
| On or off | `role="menuitemcheckbox"` with `aria-checked`; the menu stays open |

## Trailing elements

| Figma | Markup |
|---|---|
| Text | `.menu__trail.menu__trail--text` |
| Icon | `.menu__trail`; add `.menu__trail--check` for a mark that shows only while the item is checked |
| Tag | `tag tag--sm` from Tag |
| Switch | `<div role="menuitemcheckbox" tabindex="0">` with an `inert` Switch inside |
| Button | `.menu__row[role="none"]` with the item and `.menu__action`, a second `role="menuitem"` |

ARIA allows no control inside a menu item, so the two interactive cases work like this:

- **Switch.** The whole row is the control and carries `aria-checked`. The switch is a picture of that state: `inert` keeps it out of the tab order, the accessibility tree and pointer events. `menu.js` keeps the picture in step. The row is a `<div>` because a button may not contain an input.
- **Button.** The trailing button does something else than the row, so it is its own menu item beside it, with an `aria-label` that names both the action and the item. If the arrow is only decoration, use a plain item with `.menu__trail--arrow`.

## States

Selected comes from `aria-checked="true"`, or `aria-current` on a link. Disabled is `aria-disabled="true"`: the item keeps its place in the arrow order and does nothing. There are no state classes.

## Keyboard

| Key | Result |
|---|---|
| Enter, Space, Down arrow on the button | Opens, focus on the first item |
| Up arrow on the button | Opens, focus on the last item |
| Down, Up | Next, previous item; wraps around |
| Home, End | First, last item |
| Arrow to the reading end or start | From an item to its trailing button and back |
| Letters | Next item that starts with them |
| Enter, Space | Acts |
| Escape | Closes, focus returns to the button |
| Tab, Shift+Tab | Closes and moves on from the button |

A press outside closes the menu. Escape closes only the menu, not a dialog around it.

## JavaScript

`menu.js` mounts every `[data-menu]`. `PlatformMenu.mount(anchor)` returns `{open('first' | 'last'), close(), isOpen}`.

| Event on the anchor, bubbles | Detail |
|---|---|
| `menu:select` | `item`, `checked` (`null` for a plain action) |
| `menu:toggle` | `open` |

The panel is a native `popover` in the top layer. It flips above the button when there is no room below, stays 8px inside the viewport and scrolls when it is taller.

Without JavaScript CSS shows the panel while focus is on the button or inside, and Tab moves through the items.

## RTL

Only `dir="rtl"` on a parent. The arrow icon turns with `:dir(rtl)`.

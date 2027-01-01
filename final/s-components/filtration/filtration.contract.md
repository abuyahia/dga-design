# Filtration — Contract

A filter button, the list of applied filters and a filter panel. The panel is a real `GET` form, so filtering works without JavaScript.

## HTML

| Element | Role |
|---|---|
| `.filtration` | Root. Add `data-filtration` to use the script; `data-open` starts open |
| `.filtration__trigger` | `btn btn--neutral`. Write it with `hidden`; the script shows it. Do not add `btn--menu`: the button keeps its default look while the panel is open |
| `.filtration__results` | `<ul>` with an `aria-label` and `data-remove-label="Remove {name}"`. It holds one `<template>` with a chip |
| `.filtration__panel` | `<form method="get">` with an `id` and an `aria-label` |
| `.filtration__section` | One filter. `--compact` uses the 16px gap (checkbox list, date) |
| `.filtration__divider` | `<hr class="divider">` between two sections |
| `.filtration__custom` | Slot for your own content |
| `.filtration__actions` | Submit button and `type="reset"` button |

Every section starts with a `label label--semibold`. The set of controls after it has `role="group"`, or `role="radiogroup"` for one choice, and `aria-labelledby` pointing to that label.

## Section types

| Type | Controls |
|---|---|
| Checkbox list | `.filtration__option` with `checkbox checkbox--xs checkbox--neutral` |
| Single choice | `.filtration__option` with a radio `.filtration__native` and `.filtration__check` |
| Radio | `radio radio--brand filtration__radio` |
| Chips | `chip chip--primary chip--md chip--rounded filtration__chip` around a checkbox `.filtration__native` and two icons |
| Slider | `slider slider--range slider--md filtration__slider` |
| Range fields | `.filtration__range` with two `text-input text-input--md` and `input-affix` |
| Date | `date-picker` with `data-date-picker`, without a label inside it: the section label points to the field with `for` |

Give every control a `name` and a `value`. A radio with an empty `value` means "any": it is not counted as a filter, and Clear goes back to it. Disabled options use `disabled`; add `checkbox--disabled` for a checkbox and `aria-disabled="true"` on a chip label.

## Modifiers

| Class | Use |
|---|---|
| (none) | Panel in the page, aligned to the reading start |
| `.filtration--center`, `.filtration--end` | Position of the button and the applied filters |
| `.filtration--overlay` | Panel floats over the page with a shadow |

Figma places the group on a physical side in both directions. For "Left" on an Arabic page use `.filtration--end`; for "Right" use the default.

Set `--filtration-panel-max-height` or `--filtration-overlay-max-height` on the root to change where the panel starts to scroll. A floating panel is at most one window high. Do not put it in a parent that clips its content.

## JavaScript

`window.PlatformFiltration.mount(root)`. It runs by itself on `[data-filtration]`.

- **Applied filters.** The values the page loads with are the applied filters, so the server must render them checked or filled. The script lists them as chips. Choosing something in the panel changes the count only; the chips change on apply. Removing a chip empties its control and submits the form.
- **Filtering without a reload.** Call `preventDefault()` in your own `submit` listener on the form and read `new FormData(form)`. The chips then update, and a floating panel closes.
- **Clear** empties every control. It does not submit.
- **Long lists.** `data-filtration-more="3"` on the button shows the first three options; write all options in the HTML. Put the number inside `<span data-filtration-rest>`. `data-filtration-search` on a Search Box filters the options; its field has no `name`. Load `search-box.js` too. Write both with `hidden`.
- **Counts.** `data-filtration-count` in the submit button; `data-filtration-selected="({n} selections)"` with `data-one` in a section label. A slider counts once, and only when it was moved.
- **Names.** A chip shows the control's label. Set `data-filtration-name` on the control to change it.

| Event (bubbles) | `detail` |
|---|---|
| `filtration:change` | `{ reason: 'input' \| 'remove' \| 'clear', count }` |
| `filtration:toggle` | `{ expanded }` |

A slider always sends its values, moved or not.

**Date Picker.** Load `date-picker.js` before `filtration.js`; the panel reads the starting date from it. The form sends the date as `YYYY-MM-DD`. A date counts as one filter, also a range. A date that Date Picker refuses is not counted, and the browser does not submit the form until it is corrected or cleared.

## Keyboard

Native keys for all controls. The button opens and closes with Enter and Space. A floating panel closes with Escape and focus returns to the button; it also closes on an outside click or when focus leaves the component. The first Escape in a filled search field only empties that field, and with an open calendar Escape closes the calendar first. After "Show more", focus moves to the first new option. After a chip is removed, focus moves to the next chip, or to the button.

## Without JavaScript

The panel is visible in the page with all options, and the submit button works. The filter button, applied chips, option search and "Show more" stay hidden. The reset button returns to the values the page loaded with, and the slider bar and numbers do not follow the thumbs. The date is a text field and is sent as typed.

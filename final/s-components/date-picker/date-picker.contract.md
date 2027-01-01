# Date Picker — Contract

A text field for a date, with a calendar to choose from. It takes one date or a range. The calendar is Gregorian.

## HTML

| Element | Role |
|---|---|
| `.date-picker[data-date-picker]` | Root; the attribute mounts the script |
| `.date-picker__fields` | Holds one group, or two for a range; the calendar opens under it |
| `.date-picker__group` | Label and field |
| `.label` | Label component; add `.label--disabled` when the field is disabled |
| `.date-picker__field` | Border box |
| `.date-picker__toggle` | Optional calendar button before the text; `tabindex="-1"` and an `aria-label` |
| `.date-picker__input` | `input[type="text"]`, `inputmode="numeric"`, with `name` and a placeholder that shows the format |
| `.date-picker__helper` | Optional help or error text, linked with `aria-describedby` |

The script builds the calendar. Load `label.css`, `button.css` and `menu.css` with `date-picker.css`.

## Modifiers

| Class | Use |
|---|---|
| `.date-picker--filled-darker` | Gray field without a border |
| `.date-picker--filled-lighter` | Near-white field without a border |
| `.date-picker--inline` | The calendar is always visible; the fields are optional |

## Options on the root

| Attribute | Meaning | Default |
|---|---|---|
| `data-range` | Choose a start and an end; needs two inputs | one date |
| `data-value` | Starting value: `2026-03-19` or `2026-03-19/2026-03-28` | text in the inputs |
| `data-format` | Text in the field: `DD`, `MM`, `YY`, `YYYY` in any order | `DD/MM/YY` |
| `data-min`, `data-max` | First and last allowed date, `YYYY-MM-DD` | none |
| `data-disabled-dates` | Closed dates, `YYYY-MM-DD`, separated by spaces | none |
| `data-disabled-weekdays` | Closed weekdays, 0 is Sunday: `5 6` | none |
| `data-months` | `2` shows two months | `1` |
| `data-presets` | Quick options, in this order: `today`, `this-week`, `last-week`, `this-month`, `last-month`, `last-3-months`, `last-7-days`, `last-30-days`, `last-90-days`. One-date pickers accept only `today` | none |
| `data-actions` | Adds Cancel and Submit; the value changes only on Submit. Not for `--inline` | off |
| `data-locale` | Language of the names, for example `ar` | closest `lang` |
| `data-week-start` | 0 to 6, or `locale` | `0` (Sunday, as in Figma) |
| `data-today` | Date treated as today, for tests | device date |
| `data-label-*` | Replaces a built-in text: `dialog`, `open`, `previous`, `next`, `year`, `start`, `end`, `apply`, `cancel`, `presets`, `invalid` | Arabic or English |

Use `data-format="DD/MM/YYYY"` for birth dates and other dates far from today: with two digits the picker takes the closest year, at most 20 years ahead.

## Value

The text field shows the date in the format. The script moves its `name` to a hidden input that holds `YYYY-MM-DD`, so the form always sends that. Typing accepts any separator, no separator, and Arabic digits.

A date that does not exist, is closed, or puts the end before the start sets `aria-invalid="true"` and a native validation message, and sends `date-picker:invalid`. The page shows its own error text. Range days between the two ends are not checked against closed days.

## JavaScript

`PlatformDatePicker.mount(root)` returns `{open(), close(), value, setValue(...dates)}`. Calling it again returns the same object.

| Event on the root | When |
|---|---|
| `date-picker:change` | The value changed; `detail.value` is a date, or `[start, end]`. After the first click of a range, `end` is empty |
| `date-picker:invalid` | A typed date was refused; `detail.input`, `detail.text` |
| `date-picker:open`, `date-picker:close` | The calendar opened or closed |

`min`, `max`, closed days and `today` are read at every drawing, so the page can change the attributes. The other options are read once. Without JavaScript the field is a normal text field.

A form reset brings back the starting date. If the page cancels the `reset` event, the date stays; empty it with `setValue('')`.

## Keyboard

| Key | Action |
|---|---|
| Arrow Down in the field | Opens the calendar and moves into it |
| Arrow keys | One day or one week; Left and Right follow the screen in both directions |
| Home, End | First and last day of the week |
| Page Up, Page Down | Month; with Shift, year |
| Enter, Space | Chooses the date |
| Escape | Closes the year list, then the calendar; focus returns to the field |
| Arrow keys, Page Up, Page Down, Home, End in the year list | Move; Enter or Space chooses |

A click on the field opens the calendar and keeps the focus in the field, so typing still works. A click or focus outside closes it.

## Accessibility

- The field is a combobox that opens a dialog. The dialog is not modal.
- Each date is a button with its full date as name. Closed dates stay reachable with the arrow keys and have `aria-disabled="true"`.
- The month name is a polite live region.

## Responsive

The date cells are 56px and shrink with the calendar. Two months stack when the window is too narrow for both. Below 768px the quick options are above the calendar. The calendar opens in the top layer and stays inside the window.

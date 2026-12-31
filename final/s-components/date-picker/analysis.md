# Component Analysis

- **Manifest path:** `final/s-components/date-picker/manifest.json`
- **Component name:** Date Picker

## Source

Figma sets `Date Picker` (6 variants), `Date cell` (41), `_Date field` (144) and `_Year Dropdown` (4), read through the Figma API. Hidden layers (quick options, second calendar, actions, leading icon) were read too.

## Detected Anatomy

Label, date field, helper text; popup with month name, year button, two arrows, weekday row and six weeks. Hidden options: quick options, second calendar, Cancel and Submit, a row with input fields.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Range | False, True | `data-range` |
| Picker | False (field), True (calendar) | field and popup |
| Field Style | Default, Filled Darker, Filled Lighter | modifiers |
| Field State | Default, Hovered, Pressed, Focused, Read-only, Disabled | pseudo-classes and native attributes |
| Error, Filled | False, True | `aria-invalid`, value or placeholder |
| Date: Selected, Today, Nex/Prev Month | False, True | `data-selected`, `aria-current="date"`, `data-outside` |
| Date State | Default, Hovered, Pressed, Focused, Disabled | pseudo-classes, `aria-disabled` |
| Date Null | True | Not needed |
| RTL | False, True | Discarded: a mirror, handled by logical properties |

## Date colours

| Date | Text | Default | Hovered | Pressed | Disabled |
|---|---|---|---|---|---|
| In the month | `#161616` | none | `#e5e7eb` | `#d2d6db` | text `#9da4ae` |
| Other month | `#6c737f` | none | `#f3f4f6` | `#e5e7eb` | text `#9da4ae` |
| Today | `#1b8354` bold, 2px border | none | `#dff6e7` | `#b8eacb` | text and border `#9da4ae` |
| Selected | `#ffffff` | `#1b8354` | `#166a45` | `#104631` | `#b8eacb` |
| Selected, other month | `#14573a` | `#88d8ad` | same | same | `#b8eacb`, text `#ffffff` |

Focus is a 56px square with radius 4 and a 2px outside ring. Today and selected together is bold and gets a second ring in the colour of the fill. The range band is `#dff6e7`.

## Implementation Decisions

- The popup opens 4px under the field. Figma does not show the popup and the field together; 4px is the distance Figma uses between the year button and its list.
- The popup opens in the browser top layer (`popover`), so a parent with `overflow: hidden` cannot cut it. It opens over the field when there is no room below, and stays inside the window.
- Names of months and weekdays come from `Intl`, always with the Gregorian calendar and Latin digits, as in Figma. The week starts on Sunday in both languages, as in Figma.
- Quick options are Menu items and use `menu.css`. "Last 7 days" and the like include today.
- Months change with the arrows and with Page Up and Page Down. Figma has no month list.
- The year list holds the years from `min` to `max`, or from 100 years back to 10 years ahead.
- The group label text is 18px high in a 20px box, so its line height is 20px.
- The button texts Cancel and Submit and the quick option names are the Figma texts. Figma has them only in English; the Arabic texts are ours.

## Intentional Deviations From Figma

- Read-only, disabled and field error colours follow Figma. The focused field shows no ring; only a read-only field shows the shared 2px ring, because it has no underline.
- The range band ends exactly in the middle of the first and last date. In Figma it goes 4px further, hidden under the circle.
- Each range cell reaches 1px under the next one, so no line shows between cells at 110% or 150% zoom. The visible band is the same.
- The second ring of a date that is both today and selected is 2px from the circle. Figma has 2.4px, which Chrome rounds to 2px.
- The thin native scrollbar replaces the drawn 16px scrollbar of the year list, only its colour is set.
- When the date cells are smaller than 46px, the weekday names shrink with them (12.6px in a 36px cell), so Arabic names do not touch. Below 768px the month name has 8px padding instead of 16px.
- Weekday names in Arabic come from `Intl`: "اثنين". Figma writes "إثنين".
- The hidden input row inside the popup is not built. The fields outside do the same work.
- The third action button ("Button", hidden in Figma) is not built.
- Transitions are added; Figma has no motion data. They stop under `prefers-reduced-motion`.

## Known Issues In Figma

- The helper text says the date is detected as Hijri or Gregorian, and each date cell has a hidden second date ("1/9"). No Hijri calendar is drawn. It is not built, and the showcase does not use this text because it would promise something that does not work.
- The calendar says "January 2024" but its days are those of March 2024 (the 1st is a Friday and the month before has 29 days).
- The Disabled field keeps a dark leading icon (`#161616`) and a dark helper text. Built as drawn.
- With Error=True, the Read-only and Disabled fields keep the gray border and the gray helper text, so the error is not visible. Built as drawn.
- Weekday names use `#64748b` and the action bar border `#cbd5e1`. Neither is in the colour palette, so they are raw values in the component tokens.
- The selected year is 36px high and the others 37px. All are 37px.
- The year list has the shadow `0 8 8 -4` and `0 20 24 -4`, which is close to `--shadow-lg` but not equal, so it has its own token.

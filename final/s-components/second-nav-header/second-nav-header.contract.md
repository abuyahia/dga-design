# Second Nav Header — Contract

A thin bar above the main navigation. It shows short local information (weather, date, time, place) and a few page tools.

## HTML

| Element | Role |
|---|---|
| `.second-nav-header` | `<section>` with an `aria-label`; 40px high |
| `.second-nav-header__content` | `<ul>` of information items; optional |
| `.second-nav-header__item` | `<li>` with an icon and a text |
| `.second-nav-header__icon` | 24px SVG with `role="img"` and an `aria-label` that says what the value is |
| `.second-nav-header__actions` | `role="group"` with an `aria-label`; optional |

Actions are Button: `btn btn--subtle btn--icon-only btn--md`, each with an `aria-label`. On the primary style use `btn--subtle-on-color` in place of `btn--subtle`.

## Modifiers

| Class | Use |
|---|---|
| (none) | Gray background, dark text |
| `.second-nav-header--primary` | Green background, white text |
| `.second-nav-header--no-divider` | Hides the bottom line |

## Data

The component makes no network calls and invents nothing. The page supplies every value and what each tool does. Write dates and times with `<time datetime="…">`. If a value changes while the page is open, change the text in place and do not announce it every minute.

## Responsive

Items and tools wrap to new lines when they do not fit, and the bar grows. Nothing is hidden. Below 768px the side padding is 16px.

## RTL

Items start at the reading start and tools end at the reading end. Set `dir="rtl"` on a parent. For a value in the other language, such as `3-Sep-2024` on an Arabic page, set `dir="ltr"` on its text.

## JavaScript

None.

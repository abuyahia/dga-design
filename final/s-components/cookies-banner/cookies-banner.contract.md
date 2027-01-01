# Cookies Banner — Contract

Asks the visitor for the cookie choice, and lets them change it later.

## HTML

Copy `template.html` and put it at the start of `<body>`, after the skip link, so that keyboard users reach it before the page it covers. `scripts/build_cookies_banner.py` generates it; `banner('en', …)` gives the English text.

| Element | Role |
|---|---|
| `section.cookies-banner[data-cookies-banner][hidden]` | The banner, a named region. The script shows it |
| `.cookies-banner__view[data-cookies-view]` | One view: `default`, `manage` or `message`. Only one is visible |
| `.cookies-banner__header` | `.cookies-banner__icon`, `.cookies-banner__title`, `btn-close` |
| `.cookies-banner__content` | `.cookies-banner__text` and the optional privacy link |
| `.cookies-banner__options` | One `switch-field` per category; its `name` is the category |
| `.cookies-banner__actions` | Buttons `btn--md`, one per line |

The link, the secondary and tertiary buttons and the close button are optional, as in Figma. Replace `#privacy` with the address of the policy. The link needs a real page behind it before use.

## Modifier

`.cookies-banner--fixed` keeps the banner at the bottom of the screen, above the page. While it is visible the script sets `padding-block-end` on `body` and `scroll-padding-block-end` on the root to its height, so the end of the page and focused controls stay reachable. Only one fixed banner is open at a time. Without it the banner is a normal block.

## Behaviour

| `data-cookies-action` | Result |
|---|---|
| `accept` | Allows all categories, shows the message |
| `reject` | Allows only the disabled (necessary) category, shows the message |
| `manage` | Shows the switches |
| `confirm` | Takes the switches as they are, shows the message |
| `undo` | Deletes the choice, returns the switches to the markup and asks again |
| `close` | Hides the banner. This is not a choice: without one the banner comes back on the next page |

- `data-cookies-key="name"` stores the choice in `localStorage` and shows the banner only until there is one. Without a key nothing is stored and the banner opens only through the button or `open()`.
- Any button with `data-cookies-open="<banner id>"` opens the banner again; add `data-cookies-open-view="manage"` to go to the switches. Put one in the footer, so visitors can change their mind.
- The banner does not trap focus: the page stays usable. When the view changes, focus moves to the new title, and its text is read. Closing returns focus to the button that opened the banner.

## JavaScript

`cookies-banner.js` sets no cookies. **The page must not load optional cookies before it gets the choice.**

| Event, bubbles | Detail |
|---|---|
| `cookies:choice` | `action`, and `choices` such as `{necessary: true, performance: false, …}` |
| `cookies:undo` | The choice was deleted: stop the optional cookies |
| `cookies:close` | `choices`, or `null` when the visitor chose nothing |

`PlatformCookies.mount(element)` returns `{choices, open(view), close()}`. Read `choices` on every page to know what was allowed before.

Without JavaScript the banner stays hidden.

## RTL

Only `dir="rtl"` on a parent.

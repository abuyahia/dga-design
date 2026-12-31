# Notification — Contract

A strip across the full width of the page or section with one short message. It stays until the user closes it or the reason is gone.

## Which message component

| Component | Look and place | Use |
|---|---|---|
| Notification | Coloured strip, full width, one line, line along the bottom; in the page flow, usually above the content | A message about the whole page or service: maintenance, an outage, a new rule |
| Inline Alert | Bordered card with a bar at its start, a round icon, title, text and actions; inside the content | A message about one part of the page, such as a form |
| Notification Toast | White card 484px wide with a shadow, floating over the page | A short answer to an action, gone after a moment |

## HTML

| Element | Role |
|---|---|
| `.notification` | Strip with the live region role; `data-notification` mounts the script |
| `.notification__content` | Row that wraps on small screens |
| `.notification__icon` | Optional, decorative; each style has its own |
| `.notification__lead` | Optional bold start, for example "Important:" |
| `.notification__message` | The message |
| `.notification__actions` | Optional: Link (`.link--neutral.link--md.link--inline`), then Button (`.btn--neutral.btn--md`) |
| `.btn-close.notification__close` | Optional close button (Button component, medium) |

## Modifiers

`.notification--critical`, `--warning`, `--success`, `--info`. Without a modifier the style is Neutral.

## Accessibility

- `role="alert"` for critical and warning, `role="status"` for success, info and neutral.
- Live regions speak only when they change. For a message that is there when the page loads, the reading order must be right: put it before the content it is about.
- The close button needs an `aria-label` in the page language.
- Say the kind of message in the text ("Error:", "Important:"). Colour and icon are not enough.
- Do not move the focus to a notification when it appears.

## Dismissing

- The close button hides the notification. Enter and Space work, because it is a native button.
- If the focus was inside, it goes to the element in `data-notification-return` (a selector), or to the element that had the focus before, or to the close button of another notification.
- `notification:dismiss` is sent before hiding and can be cancelled with `preventDefault()`. `notification:show` is sent after showing. Both bubble.
- To remember the choice of the user, listen to `notification:dismiss`. The component stores nothing.
- Without the script the message stays readable, but the button does nothing. Leave the button out in that case.

```js
const note = PlatformNotification.mount(element);
note.dismiss();
note.show();
```

## Small screens

The message moves under the lead text, and the actions under the message. The close button stays in the top corner.

## RTL

Follows `dir` on a parent. The markup order stays the same.

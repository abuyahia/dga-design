# Progress Indicator — Component Contract

```
contract_version: 1.0.0
component_id: progress-indicator
status: stable
category: navigation
```

## Purpose

Shows a user's position in a short, ordered process. The desktop form presents the full vertical list; small screens present the current step and total in a compact radial summary.

## Structure and states

- Use a `nav` with a clear accessible label and an ordered list.
- Each `.progress-indicator__item` carries a one-based `data-progress-step`.
- Apply `.is-complete` to finished steps and `.is-current` plus `aria-current="step"` to exactly one current step.
- Keep step titles and descriptions concise. The order in the DOM is the process order in both RTL and LTR.
- The compact view repeats the current title and description because the full list is visually hidden on small screens.
- Only the name of the current step is medium, as in the official Form template. The `--status` lists keep all names medium.

## Radial Stepper on small screens

`radial.html` is the same list with the Radial Stepper component as its compact view: "2 of 3",
the current step and the next one. It is what the official Form template shows on phones, so use it
for new pages and load `radial-stepper.css` with it. Slots: `label`, `items`, `current_index`,
`total`, `count`, `current_title`, `current_description` and `next` (a `p.radial-stepper__next`, empty on the
last step). Each step is rendered as its own page; `progress-indicator.js` serves `template.html` only.

## Behavior

The component is useful without JavaScript. A form assembly may update classes, `aria-current`, compact text, and its live status when navigation controls change the current step. It must not claim that form data was submitted.

## Responsive use

The parent controls placement. Use the vertical form in a side column on larger screens and place the compact form before the form content below 768px.

## Status variant

`status.html` renders a read-only phase display for records such as projects
and consultations: `div.progress-indicator.progress-indicator--status[role=group]`
with an `aria-label`, the same `item.html` steps, `.is-complete` / `.is-current`
and exactly one `aria-current="step"`. It has no JavaScript and no compact
radial summary; the full vertical list is visible on every viewport. Use the
default `nav` variant only for navigable form steps.

## Rich read-only steps

`card-item.html` is an item for `--status` lists whose steps carry more than two
lines of text. Slots: `current_attribute`, `state_label` (visually hidden state
text), `action` (one button or link inside `span.progress-indicator__action`; it stands beside the text and moves below it on small screens) and `details` (any disclosure). Add
`.is-complete`, `.is-current` or `.is-upcoming` to the item. Two layouts, always
together with `--status`:

- `progress-indicator--cards`: every step is a bordered card without a connector;
  add `progress-indicator--raised` for a shadow instead of the border.
- `progress-indicator--linked`: a numbered chain of equal items in the brand
  colour. Use `.is-current` for the marker colour only and leave out `aria-current`.

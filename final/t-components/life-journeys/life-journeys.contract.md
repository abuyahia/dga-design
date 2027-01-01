# Life Journeys — Template Contract

```
contract_version: 1.0.0
template_id: life-journeys
status: waiting for approval
source: Figma, Life Journeys Template - Platform Code (see reference.json)
```

## Purpose

A literal conversion of the official Life Journeys template to HTML, built on the
components of `final/components` and `final/s-components`. It belongs to no product
or sector: names, logos and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/*.html` | The eight pages. Generated: edit `scripts/build_life_journeys.py`, then run it |
| `life-journeys.css` | Layout of the template only (`lj-` classes). Every control keeps its component class |
| `life-journeys.js` | Address-bar links to tabs and dialogs, onboarding steps, rating form, partner row |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, Navigation Header and Digital Stamp as classic scripts so the pages open from `file://` |
| `assets/` | Icons and pictures of the Figma file |
| `reference.json` | Every screen with its Figma node |

## Pages and states

`journeys-member.html` takes `#current`, `#all` or `#completed`. The detail pages take
`#steps`, `#requirements` or `#services`. `#onboarding`, `#onboarding-2` and
`#onboarding-3` open the introduction on `journeys.html`. `#rating` opens the
"Completed-popup" of Figma on `journey-completed.html`: link to it when the last step ends.

## Behavior

- "قيم هذه الرحلة" is the Service Rating component with journey texts: the form opens
  inside the page, not in a dialog. Connect it with `PlatformFeedback.setSubmitHandler`.
- Connect the popup of a completed journey to a server with `LifeJourneys.setRatingHandler(async answers => true)`.
  `answers` holds `access`, `experience` (1 to 5) and `comment`. Without a handler the
  page says that nothing was sent.
- Without JavaScript all tab panels are readable one after another and the links work.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Ring for "1 من 6" | Quarter circle (sample) | One sixth, the true value |
| Current carousel dot | First from the left | First from the right, the start in Arabic |
| Menu items | Arrow without any menu content | Plain links that keep the arrow |
| "متطلبات الخدمة" | Closed only, content not drawn | Opens the first three listed requirements |
| Large titles in the hero | Letter spacing -2% | Browsers do not apply it to joined Arabic letters |
| Platform labels in introduction 2 | Indigo, used nowhere else | Gray 800 of the text |
| Below 1280px | No frames | Our own layout: one column, cards 2 then 1. Header and footer on phones follow the mobile frames of About The Entity |

The Digital Stamp number is the sample of Figma. Replace it before use.

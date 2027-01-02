# Help & Support — Template Contract

```
contract_version: 1.0.0
template_id: help-support
status: approved 2027-01-02
source: Figma, Help & Support Template (see reference.json)
```

## Purpose

A literal conversion of the official Help & Support template to HTML, built on the components
of `final/components` and `final/s-components`. The page lists the support channels as cards.
Each card tells what the channel is for, when it is available and how soon it answers. Names,
logos and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/help-support.html`, `pages/help-support-en.html` | The page in Arabic and English |
| `help-support.css` | Layout of the template only (`help-support-` classes). Every control keeps its component class |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts |
| `reference.json` | The four Figma frames: desktop and mobile in each language |

The pages are generated: edit `scripts/build_help_support.py`, then run it. Its `channels()`
writes the cards, each one with `topic_card()` of `scripts/template_frame.py`.

## How to use it on a platform

1. Write one card for each channel you offer: its icon, title, text and address. Any number of cards works.
2. Give each channel a title of its own. The title is also the name of the arrow button, so two cards with the same title sound alike to a screen reader. The sample repeats its titles as Figma does.
3. Put the address of the channel in the `href` of the arrow. The sample links go to `#main`.
4. The lines "توفر الخدمة" / "Service availability" and "زمن الاستجابة" / "Response time" are optional: leave them out where they say nothing, as in the card of the FAQs.
5. Take each icon from the Figma library with its stated name, size and style, and add it to `final/icons/`.

## Cards

```html
<li class="card service-card">
  <span class="service-card__icon" aria-hidden="true"><svg>…</svg></span>
  <div class="card__content">
    <h2 class="card__title">اتصل بنا</h2>
    <p class="card__body">…</p>
    <p class="card__body t-card__fact"><strong>توفر الخدمة:</strong> طوال الأسبوع.</p>
  </div>
  <div class="card__actions t-card__actions"><a class="btn btn--secondary-solid" href="…" aria-label="اتصل بنا">…</a></div>
</li>
```

- Every card has the size of the largest one, on all screens (Figma, page "Instructions - الإرشادات", slide 4). A long text in one card makes all of them taller.
- The arrow stands at the end edge of the card, at the bottom.

## Accessibility

- The cards are a list, and each title is a heading of the second level.
- Only the arrow is a link. It is named by the title of its card; the icon is hidden from screen readers.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Breadcrumb | "رابط" / "Link" twice | The home page, then the title of the page |
| Title of the second and fifth card in Arabic | "الاسئلة الشائعة" | "الأسئلة الشائعة", with the hamza |
| Empty lines in the card of the FAQs | Two, to reach the height of the others | None: the grid gives all cards the same height |
| Footer on phones | No legal links; two links repeated in Arabic; a short line under one title; the English entity name passes the margin | The shared footer, as listed in `about-entity.contract.md` |
| Between 430px and 1440px | No frames | One column below 768px, two below 1024px, three from there |

The Digital Stamp number is a sample. Replace it before use.

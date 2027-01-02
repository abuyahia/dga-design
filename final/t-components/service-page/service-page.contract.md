# Service Page — Template Contract

```
contract_version: 1.0.0
template_id: service-page
status: approved 2027-01-02
source: Figma, Service Page Template (see reference.json)
```

## Purpose

A literal conversion of the official Service Page template to HTML, built on the components
of `final/components` and `final/s-components`. The page describes one service: its title,
description and start button, three tabs (steps, conditions, documents) with a video, a card
of facts and contacts, related services, a contact card, the rating of the service and the
feedback of the page. Names, logos and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/service-page.html`, `pages/service-page-en.html` | The page in Arabic and English |
| `service-page.css` | The video box, and what differs from the journey page. Every control keeps its component class |
| `service-page.js` | Starts the video |
| `../life-journeys/` | The layout of the introduction, the tabs and the card (`life-journeys.css`), the tabs by address (`life-journeys.js`), and the logos of payment and of the application stores (`assets/`) |
| `../_shared/` | Page frame of all templates |
| `reference.json` | The four Figma frames: desktop and mobile in each language |

The pages are generated: edit `scripts/build_service_page.py`, then run it.

## How to use it on a platform

1. Replace the texts, and link "بدء الخدمة" / "Get Started" to the service. The sample links go to `#main`.
2. Keep the description short: one or two lines (Figma guide, slide 4).
3. Write one `<li>` for each step. **The contents of the second and third tabs are ours**: Figma shows the first tab only. A tab that the service does not need is deleted with its panel.
4. Write the facts of the service in the card: audience, duration, channels, cost, payment, phone and email. Delete a row that does not apply.
5. Link each store badge to your application, or delete the block of the applications.
6. Put the services that are really related in the cards. The sample repeats one card eight times, so that the widest row stays filled. `data-stops` holds the number of dots.
7. The rating and the number of reviews are samples. `data-` attributes and the events of both blocks are in the contract of Feedback.

## Video

The sample has no file, and the button says so. Add yours inside `<video>`:

```html
<video class="service-video__player" aria-label="فيديو خطوات الخدمة" poster="cover.jpg" preload="none" controls playsinline>
  <source src="steps.mp4" type="video/mp4">
  <track kind="captions" src="steps-ar.vtt" srclang="ar" label="العربية" default>
</video>
```

- **Captions are needed** for people who cannot hear the sound. `poster` is the picture before the start.
- The round button starts the video, then the controls of the browser replace it, and the focus moves to them.
- A file that cannot be played shows a message, and the button comes back.
- Without JavaScript the browser shows its own controls.
- No video: delete `.service-video`.

## Accessibility

- The tabs work with the arrow keys, and each one has an address: `service-page.html#conditions`.
- The steps are an ordered list, and the facts are a description list.
- The card is named "معلومات الخدمة" / "Service information", and the play button by what it plays.
- The cards move with the dots, by touch and with the arrow keys. They never move by themselves.
- The phone number and the email keep their left-to-right direction in Arabic.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Breadcrumb | "رابط" / "Link" twice | The home page, then the title of the page |
| Spelling | "Building premit"، "الاسئلة"، "الالكتروني"، "ايام"، "اجراء" | "Building permit"، "الأسئلة"، "الإلكتروني"، "أيام"، "إجراء" |
| Phone frames | Other words in places: "الوزارة", "Terms of Use", and a shorter English description | The words of the desktop frames |
| Text of the related services on the Arabic phone | Runs off the screen | Wraps to three lines |
| End of the pale band on phones | 56px above the end of the introduction in English, 36px in Arabic | 36px in both |
| Dots in Arabic | The first dot on the left is active | The first dot is on the right, where reading starts |
| Second and third tabs, and the video after the start | Not drawn | Short samples of ours, and the controls of the browser |
| Footer on phones | No legal links; two links repeated in Arabic | The shared footer, as listed in `about-entity.contract.md` |
| Between 430px and 1440px | No frames | The card stands under the steps below 1280px |

The Digital Stamp number is a sample. Replace it before use.

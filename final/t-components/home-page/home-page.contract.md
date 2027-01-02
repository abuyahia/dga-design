# Home Page — Template Contract

```
contract_version: 1.0.0
template_id: home-page
status: approved 2027-01-02
source: Figma, Home Page Template (see reference.json)
```

## Purpose

A literal conversion of the official Home Page template to HTML, built on the components of
`final/components` and `final/s-components`. The page holds a first section with four slides,
about us with four numbers, services, news and partners. Names, logos and texts are the samples
of the Figma file.

## Pages

Each page is there in Arabic and in English (`-en`).

| Page | First section | Second header | Footer |
|---|---|---|---|
| `pages/home-page.html` | Photo under a dark green layer | Yes | Compact, green |
| `pages/home-page-gradient.html` | Green gradient | No | Compact, green |
| `pages/home-page-illustration.html` | Illustration on gray | No | Compact, gray |
| `pages/home-page-long-footer.html` | Photo | Yes | Long, green |

`home-page.html#search` opens the search panel. Every page has it.

## Files

| File | Role |
|---|---|
| `home-page.css` | The gradient and the illustration, the search panel, the news row of phones and the footers. Every control keeps its component class |
| `home-page.js` | Opens and closes the search panel, and prepares the news and partner rows of phones |
| `assets/` | Icons, the logo of the Year of Artificial Intelligence and the illustration, exported from this Figma file |
| `../life-journeys/` | The sections (`life-journeys.css`), the partner arrows (`life-journeys.js`), and the photos, number icons and second-header icons (`assets/`) |
| `../_shared/` | Page frame of all templates |
| `reference.json` | The Figma frames of each page |

The pages are generated: edit `scripts/build_home_page.py`, then run it. The service cards come
from `scripts/build_service_page.py`.

## How to use it on a platform

1. Choose one page of the four. The first section and the footer are independent: any footer fits any first section.
2. Replace the photo: `.home-hero--photo { background-image: … }` with its dark layer, so that the white text stays readable. The four slides share one picture.
3. Write the slides. The first title is the `h1` of the page, the others are `h2`. Delete the slides you do not need; the dots follow.
4. Replace the numbers, the cards and the partner logos. The sample repeats one card, so that the widest row stays filled.
5. The news holds six cards: three are shown on wide screens, four on tablets, and all six in the row of phones. Write the most important first.
6. Link the buttons. The sample links go to `#main`.
7. Long titles on phones: the button may stand under the text of its section. Then do the same in every section (Figma guide).
8. The compact footer suits most sites, the long one sites with many links.
9. The logo of the year is coloured on light surfaces and white on dark ones. Delete it when the year ends.

## Search panel

- The search action of the header opens it, the field takes the focus, and the action looks selected.
- It closes with its button, with Escape, with a click outside, and when the focus moves on to the page.
- The form sends `q` to `search-general.html` of the Search Page template. Change `action` and the links of the suggestions to your search page. The sample of that template shows its own word: the server of a real site reads `q` and answers with the results.
- The clear button of the field appears only when there is text in it.
- The voice button has no behaviour until the page listens for its `click`. Delete it when there is no speech input.
- Suggestions while typing (Figma guide) need the search service of the platform. They are not part of the template.
- Without JavaScript the action is a link to `#search`, which shows the panel.

## Accessibility

- The rows move with the dots, by touch and with the arrow keys. They never move by themselves.
- The illustration and the photos of the news are decorative: they have an empty `alt`. Write one when a picture says something.
- The search action tells whether the panel is open (`aria-expanded`), and gets the focus back when it closes. On phones, where the action is inside the menu, the menu button gets it.
- The partner row can be scrolled with the keyboard, and the first and last logos can be scrolled out from under the arrows.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Illustration in Arabic | Mirrored, so the map of the Kingdom is reversed | Not mirrored, at the same side |
| Spelling | "قسم الاخبار"، "اجراء"، "تابعنا على" named "تواصل معنا" on the phone | "قسم الأخبار"، "إجراء"، "تابعنا على" |
| Menu of the English search frame | "Item 7" twice | Seven items |
| Dots in Arabic | The first dot on the left is active | The first dot is on the right, where reading starts |
| Numbers on the Arabic phone | The second pair stands above the first | The order of the desktop |
| News on the Arabic phone | The sentence four times | Twice, as on the desktop |
| Services on the English phone | The text and the button pass the edge of the screen | The text wraps, the button stands beside the title |
| Title in Arabic | 2% closer letters | The browser keeps the letters of Arabic joined at their own distance |
| Compact footer on phones | No legal links, two links repeated in Arabic | The shared footer, as listed in `about-entity.contract.md` |
| Long footer on phones | Three groups with other words | The six groups of the desktop frame, in the layout of the phone frame |
| Accessibility tools of the long footer | Three in the English desktop frame, four in the others | Four |
| Illustration, search panel and photo on phones, and widths between 430px and 1440px | No frames | Ours: the illustration stands above the text on phones |
| Page feedback | Shown in the guide, not in the frames | Not in the pages. Add it with `page_feedback()` of `scripts/template_frame.py` |

The Digital Stamp number is a sample. Replace it before use.

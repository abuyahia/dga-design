# Page Not Found — Template Contract

```
contract_version: 1.0.0
template_id: page-not-found
status: approved 2027-01-02
source: Figma, Page Not Found Template (see reference.json)
```

## Purpose

A literal conversion of the official Page Not Found template to HTML, built on the
components of `final/components` and `final/s-components`. It tells the visitor that the
address does not exist, and gives the way back to the home page. Names, logos and texts
are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/page-not-found.html`, `pages/page-not-found-en.html` | The page in Arabic and English |
| `page-not-found.css` | Layout of the template only (`nf-` classes). The button keeps its component class |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts |
| `reference.json` | The four Figma frames: desktop and mobile in each language |

The pages are generated: edit `scripts/build_page_not_found.py`, then run it.

## How to use it on a platform

1. The server must answer with the status `404`, not `200` and not a redirect to the home page.
2. The page is shown at the address the visitor asked for, which can be at any depth. Write the addresses of styles, scripts, images and links from the root of the site (`/assets/…`), not relative to the page. Addresses inside the CSS files stay as they are.
3. Link the button to the home page of the same language.
4. Keep the message short and clear, without technical words, as the guide of the Figma file asks.

The guide allows a second action, "الرجوع للصفحة السابقة" / "Go Back". It is not in the
frames, so it is not in the pages. To add it, put a second button (`btn--secondary-outline`)
after the first one inside `.nf-actions`; the platform connects it to the previous page. A visitor who
opened the address directly has no previous page: hide the button for them.

## Behavior

- The language link of the header opens the same page in the other language. Other links go to `#main`; replace them with the real addresses.
- The drawing is the number as text with 15 decorative icons, which screen readers skip. The title of the page (`h1`) is the message.
- The drawing is the same in both languages and is not mirrored. It gets smaller on narrow screens.
- The page has no script of its own, no last-modified line above the footer and no page feedback, as in the frames.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Title of the browser tab | Not stated | "404 - الصفحة غير موجودة" / "404 - Page Not Found" |
| Space under the button on phones | 97px | 96px, the nearest spacing token |
| English texts of the header and footer | "About [name of the portal" without its bracket; two spaces in "Item  1" | Bracket closed; one space |
| Clock of the Arabic second header | Another clock drawing than in the English frame | The icon of the Second Nav Header component in both |
| Footer titles on phones | SemiBold: all five in English, the last two in Arabic | Medium, as in the desktop frames |
| Footer on the Arabic phone frame | Links repeated from "ملخص", and "تواصل معنا" above the social links | The texts of the desktop frame |
| Sitemap, RSS and app links on phones | Empty space | The links stay |
| Header actions on phones | Not drawn | Inside the opened menu |
| "Developed and Maintained by" on the English phone frame | Runs past the page margin | Wraps to a second line |
| Line under "الاتصال والدعم" / "Contact & support" on phones | Shorter than the other two | Full width like the others |
| Between 430px and 1440px | No frames | The phone layout below 768px, the desktop layout from 768px |

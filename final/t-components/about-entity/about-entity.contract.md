# About The Entity — Template Contract

```
contract_version: 1.0.0
template_id: about-entity
status: approved 2027-01-02
source: Figma, About The Entity Template (see reference.json)
```

## Purpose

A literal conversion of the official About The Entity template to HTML, built on the
components of `final/components` and `final/s-components`. The page is a landing page:
each card leads to one topic about the entity. Names, logos and texts are the samples
of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/about.html`, `pages/about-en.html` | The Arabic and the English page. Generated: edit `scripts/build_about_entity.py`, then run it |
| `about-entity.css` | Layout of the template only (`ae-` classes). Every control keeps its component class |
| `assets/` | The eleven topic icons of the Figma file |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts |
| `reference.json` | The four Figma frames: desktop and mobile in each language |

## Behavior

- The language link of the header opens the same page in the other language.
- The arrow button of a card takes the card title as its accessible name. Replace `#main` with the address of the topic.
- The grid has three columns, two below 1024px and one below 768px.
- The page needs no script of its own. The template has no state.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Footer on the Arabic phone frame | Two links repeated from "ملخص", and "تواصل معنا" above the social links | The texts of the desktop frame |
| Sitemap, RSS and app links on phones | Empty space | The links stay |
| Header actions on phones | Not drawn | Inside the opened menu |
| "Developed and Maintained by" on phones | Runs past the page margin | Wraps to a second line |
| Line under "الاتصال والدعم" on phones | 256px, shorter than the other two | Full width like the others |
| Logo in the phone header | 20px from the middle of the screen | In the middle, as in the phone frames of the Content, Search and Page Not Found templates |
| Clock of the Arabic second header | Another clock drawing than in the English frame | The icon of the Second Nav Header component in both |
| "Item  1" | Two spaces | One space |
| Menu items | Arrow without any menu content | Plain links that keep the arrow |
| Large Arabic title | Letter spacing -2% | Browsers do not apply it to joined Arabic letters |
| Between 430px and 1440px | No frames | Our own layout. The header stays on one line down to 961px: closer items below 1366px, icon-only actions below 1280px |

The Digital Stamp number is the sample of Figma. Replace it before use.

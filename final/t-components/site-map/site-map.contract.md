# Site Map — Template Contract

```
contract_version: 1.0.0
template_id: site-map
status: approved 2027-01-02
source: Figma, Site Map Template (see reference.json)
```

## Purpose

A literal conversion of the official Site Map template to HTML, built on the components
of `final/components` and `final/s-components`. One page lists the pages of the platform
as a tree of links. Names, logos and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/site-map.html`, `pages/site-map-en.html` | The page in Arabic and English |
| `site-map.css` | Layout of the template only (`site-map-` classes). Every link keeps its component class |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts |
| `reference.json` | The four Figma frames: desktop and mobile in each language |

The pages are generated: edit `scripts/build_site_map.py`, then run it.

## How to write the tree

```html
<ul class="site-map-tree" role="list">
  <li><a class="link link--primary link--md" href="/services">الخدمات</a>
    <ul role="list">
      <li><a class="link link--primary" href="/services/permits">التصاريح</a></li>
    </ul>
  </li>
</ul>
```

- A page under another page is a `<ul>` inside the `<li>` of that page. Never skip a level.
- The main pages use the medium link (`link--md`); all pages under them use the small one.
- The marks come from the CSS: a dot for a main page, a ring for a page under it. Do not write them in the text. Each level starts 16px further in, and a fifth level works the same way.
- Use the same names and the same order of levels as the breadcrumb of each page, as the guide of the Figma file asks.
- Keep the names clear and different from each other: "رابط الصفحة" and the like are samples.
- **A link that leaves the platform gets the icon `link-square-02` after its name.** The guide requires it; the frames hold no such link. The generator adds it to every address that starts with `http`. By hand, put the icon inside the link, after the name, with `class="site-map-external" width="16" height="16" role="img" aria-label="موقع خارجي"` (English: `external site`).

## Behavior

- The language link of the header opens the same page in the other language. Other links go to `#main`; replace them with the real addresses.
- Screen readers announce nested lists and their length. They skip the marks.
- A name longer than the line wraps, and its mark stays on the first line.
- The page has no script of its own.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Breadcrumb | "رابط" / "Link" twice | The home page, then the title of the page |
| Seventh link of the Arabic frames | No mark before it, and its row is 4px shorter | The ring, as in the English frames |
| Nineteenth link of the English frames | "Sub-sub-sub Page Link" directly under "Sub Page Link": a level is skipped | "Sub-sub Page Link", as in the Arabic frames |
| Ring before the small links | The character "◦" | Drawn in the CSS at the same size and place: the font of the project has no such character. On screens of normal density its line is 1px instead of half a pixel |
| English texts of the header and footer | "About [name of the portal" without its bracket; two spaces in "Item  1" | Bracket closed; one space |
| Clock of the Arabic second header | Another clock drawing than in the English frame | The icon of the Second Nav Header component in both |
| Footer titles on phones | SemiBold in English, and the last two in Arabic | Medium, as in the desktop frames |
| Footer on the Arabic phone frame | Two links repeated from "ملخص", and "تواصل معنا" above the social links | The texts of the desktop frame |
| Sitemap, RSS and app links on phones | Empty space | The links stay |
| Header actions on phones | Not drawn | Inside the opened menu |
| "Developed and Maintained by" on the English phone frame | Runs past the page margin | Wraps to a second line |
| Line under "الاتصال والدعم" / "Contact & support" on phones | Shorter than the other two | Full width like the others |
| Between 430px and 1440px | No frames | The phone layout below 768px, the desktop layout from 768px |

The Digital Stamp number is the sample of Figma. Replace it before use.

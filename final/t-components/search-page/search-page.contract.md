# Search Page — Template Contract

```
contract_version: 1.0.0
template_id: search-page
status: approved 2027-01-02
source: Figma, Search Page Template (see reference.json)
```

## Purpose

A literal conversion of the official Search Page template to HTML, built on the
components of `final/components` and `final/s-components`. Services appear as cards, in
a list or in three columns. Results from the whole site (news, services, articles)
appear as links. Names, logos and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/search-services.html`, `pages/search-services-en.html` | Services as a list of cards |
| `pages/search-services-grid.html`, `pages/search-services-grid-en.html` | Services in three columns |
| `pages/search-general.html`, `pages/search-general-en.html` | Results of any kind, as links |
| `search-page.css` | Layout of the template only (`sp-` classes). Every control keeps its component class |
| `search-page.js` | Marks the searched words through `../_shared/highlight.js`, and runs the sample |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts |
| `reference.json` | The ten Figma frames: desktop and mobile of the pages in each language |

The pages are generated: edit `scripts/build_search_page.py`, then run it.

## How to use it on a platform

The search box and the filter are GET forms (`q`, `type`, `sort`), and the sort button and the
page numbers are links (`q`, `sort`, `page`). A server that reads these values needs no
JavaScript.

1. Remove `data-sp-sample` from `.sp-page`. The sample searches only the results written in the page.
2. Write the searched words in the field (`value`), in `[data-sp-query]` of the title and in the hidden `q` of the filter form. Write the order in its hidden `sort`. Add every value in use (`type`, `sort`) to the sort link and to the page links. A new search starts without filter and order; to keep them, add them to the search form as hidden fields.
3. Write the order in `data-sp-sort`: empty (not sorted), `asc` or `desc`, its name in `[data-sp-order]`, and the address of the next order in the link.
4. Render the page numbers around the current page. On the first and last page the arrow has no `href` and carries `aria-disabled="true"` and `role="link"`.
5. Put `data-sp-text` on each text where the searched words are marked. An icon inside it stays.
6. For results while typing, listen to `search-page:input` (`detail.query`), replace the items of the list, then call `SearchPage.update(root, query, count)` with the `.sp-page` element. It updates the title, the number, the filter, the links and the marks. Write the page numbers of the new results yourself.
7. Connect the voice button. It stays visible as in Figma (decided 2027-01-02), but the Search Box component has no speech recognition of its own. A platform without voice search removes it with its divider and tooltip.

Optional parts of a result: the date can be left out. A link to another site gets the
`link-square-02` icon of the Link component, and a file its icon or extension, as the
guide of the Figma file asks.

## Behavior

- **Search.** Results follow the typing, and each typed word is marked in yellow in titles and descriptions; the words need not stand together. Capitals, hamza and tashkeel make no difference. The clear button appears with the text while the field has the focus. The text stays in the field after the search. The title and the number of results follow, and the number is announced to screen readers.
- **Filter.** The Filtration component as a floating panel. Applied filters appear as chips under the buttons; each one can be removed. "Clear Filter" empties the choices, and "Apply" confirms it, as the component does. A search for a missing option shows "No Data Found".
- **Sort.** Each press changes the order and the icon: both arrows before sorting, arrow down for ascending, arrow up for descending.
- **Pages.** "…" opens the list of the hidden pages; Escape or a press outside closes it. In the sample every page shows the same results, and the pages disappear while the results are filtered. A page inside "…" shows its green bar on that button.
- The language link of the header opens the same page in the other language. Other links go to `#main`; replace them with the real addresses.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Descending icon | `sort-by-up-02` exists only inside a picture of the guide and cannot be exported | The exported `sort-by-down-02`, turned upside down in CSS (accepted 2027-01-02) |
| Filter options | 22 options with the same name, "Option (22)" | General: the three types of the page with their real numbers. Services: six options |
| Arrow to the previous page on page 1 | Same look as the others | Switched off, in the disabled look of the component |
| Arabic general page, field | "البحث", no microphone | "بحث" with the microphone, as in the other frames |
| Microphone and search icon | 16px from the edge in some frames | 8px, as the Search Box component |
| Sort icon before use | Differs between languages for the same page | Services: not sorted. General: ascending |
| Arabic pages on phones | Sides of 16px under a field of 32px, 40px above the title and under the page numbers; 60px between the general results | The spacing of the English frames in both languages |
| General pages on phones | Three tags "Label" / "وسم", and one sentence in the first English result | The tags and texts of the desktop page |
| Footer on phones | No legal links; two links repeated in Arabic; a short line under one title | The shared footer, as listed in `about-entity.contract.md` |
| Description on phones | Four lines, while the guide asks for two | Two lines on desktop, four on phones |
| English general page, under the pages | 18px less than in the other frames | The same space on every page |
| Color of the marked words in links | The green of the link on yellow, 4.4:1 | A darker green of the system, 6.1:1 |
| Dates in Arabic | "20-Nov-2024" | "20-نوفمبر-2024", as in the header |
| Typing mistakes | "اجراء"; two spaces in the Arabic title; no space between repeated sentences; "لاتوجد"; "أزالة" | "إجراء"; one space; a space; "لا توجد"; "إزالة" |
| Page numbers | As wide as their digits | The same, through `--pagination-item-lg-min-width`; the component alone is 40px wide |
| Between 430px and 1440px | No frames | Our own layout: two columns from 768px, three from 1024px; the filter and sort buttons stand under the title below 1024px |

The 50 results and the 999 pages are samples of Figma and do not add up. The Digital
Stamp number is also a sample. Replace them before use.

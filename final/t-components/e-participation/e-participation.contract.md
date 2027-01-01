# e-Participation — Template Contract

```
contract_version: 1.0.0
template_id: e-participation
status: approved 2027-01-02
source: Figma, e-Participation Template (see reference.json)
```

## Purpose

A literal conversion of the official e-Participation template to HTML, built on the
components of `final/components` and `final/s-components`. A landing page leads to
eight topic pages. Names, logos, numbers and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/<name>.html`, `pages/<name>-en.html` | Nine Arabic and nine English pages. Generated: edit `scripts/build_e_participation.py`, then run it |
| `e-participation.css` | Layout of the template only (`ep-` classes). Every control keeps its component class |
| `e-participation.js` | Connects the tabs to the address bar and the filters to their charts |
| `assets/` | The statistics and social media icons of the Figma file |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts |
| `reference.json` | The Figma frame of each page in each language |

Pages: `e-participation`, `policy`, `consultations`, `co-creation`, `open-data`,
`complaints`, `voice-reports`, `statistics`, `social-media`.

## Behavior

- The cards of the landing page open the topic pages. All other cards and links go to `#main`; replace them with the real addresses.
- The language link of the header opens the same page in the other language.
- **Open data.** The tabs write their name in the address (`open-data.html#open-data-library`), so a link can open a tab; the tab list scrolls to it. Going back to the address without a name opens the first tab. Without JavaScript all sections show one after the other, each with its title.
- **Charts.** Every chart draws the numbers of its own table. Change the table, not the drawing. Without JavaScript the table shows.
- **Filter.** The chosen values stay in the chart, the others leave it. With no choice all values show. The choice stays in the page and is not sent to a server. Without JavaScript the filters stay hidden and the whole table shows.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Breadcrumb of the topic pages | "رابط" / "Link" | The landing page, then the current page |
| Numbers of the charts | Drawings without numbers | Values read from the shapes. Lines have one point for each month, so they are smoother |
| Dots of the line chart legend | One colour | The colour of each line |
| Open data: tabs two to seven | No content | One sample sentence for each |
| Filter panel | Closed button only | The Filtration component with the values of the chart |
| English titles of the two "useful" charts | "Was the page useful" on both | "The page was useful" and "The page was not useful", as in Arabic |
| "Month" under the most visited pages chart | Centre of the panel | Centre of the chart, as in the other charts |
| Legend of the "useful" charts | English at the start edge; Arabic with the second line first | Centred, in reading order |
| First column of the cities table | "الدولة" / "Country" | "المدينة" / "City" |
| Typing mistakes | "ساسية", "لتوجية", "Fab", "44.65" without % | "سياسة", "لتوجيه", "Feb", "44.65%" |
| First row of the service charts | 347px, cuts the space under the month | Full height |
| Space between the two rows of service charts in English | 24px | 32px as in Arabic |
| Arabic co-creation and policy text | 40px inside the title | On the line of the title |
| Arabic open data page | Empty space down to 533px | Height of its text |
| English complaints page | 8px more above and below the cards | As in Arabic |
| Large numbers and long Arabic titles | Letter spacing -2% | Browsers do not apply it to joined Arabic letters |
| Below 1440px | No frames | Our own layout: two columns below 1024px, one below 768px. The tabs scroll sideways when they do not fit |

Left as in Figma, to be decided by the owner of the text: the English complaints page
is titled "Feedback and Ideas" while its card says "Complaints and Suggestions", and
the statistics page has another title than its card in both languages.

The Digital Stamp number is the sample of Figma. Replace it before use.

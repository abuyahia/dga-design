# FAQ — Template Contract

```
contract_version: 1.0.0
template_id: faq-page
status: approved 2027-01-02
source: Figma, FAQ Template (see reference.json)
```

## Purpose

A literal conversion of the official FAQ template to HTML, built on the components of
`final/components` and `final/s-components`. It has two versions: a simple list of
questions, and a list with search, filter and categories. Names, logos and texts are the
samples of the Figma file.

The guide of the Figma file recommends search and categories above 20 questions.

## Files

| File | Role |
|---|---|
| `pages/faq.html`, `pages/faq-en.html` | Title, questions and contact card |
| `pages/faq-categories.html`, `pages/faq-categories-en.html` | The same with search, filter, categories and the rating of each answer |
| `faq-page.css` | Layout of the template only (`faq-` classes). Every control keeps its component class |
| `faq-page.js` | Search, categories, filter and rating. The simple version does not load it |
| `../_shared/` | Page frame of all templates; `highlight.js` marks the searched words and `runtime/core.js` opens the questions |
| `reference.json` | The eight Figma frames: desktop and mobile of both versions in each language |

The pages are generated: edit `scripts/build_faq_page.py`, then run it.

## How to use it on a platform

1. Write each question as an Accordion inside `.faq-list`, all of them in the page. The search works on the questions of the page, without a server.
2. In the second version each item carries `data-faq-item`, `data-faq-category` and `data-faq-type`. Put `data-faq-text` on each text that is searched and marked.
3. Each tab carries the category in `data-faq-category` and points to the same panel with `data-panel`. The first tab is "All", with an empty value: the guide requires it.
4. The options of the filter (`name="type"`) use the values of `data-faq-type`. Write the number of questions of each option.
5. Search, filter, categories and rating are each optional: remove the block, and the rest keeps working.
6. Connect the rating: `FaqPage.setRatingHandler(async ({question, useful}) => true)`. `question` is the value of `data-faq-rate`. Return `true` only when the server has the rating. Without a handler the page says that nothing was sent, like Page Feedback.
7. Connect the voice button, or remove it with its divider and tooltip: the Search Box component has no speech recognition of its own.
8. Set the address of the contact button.

Pagination is optional in the guide and hidden in every frame, so the pages do not have it.

## Behavior

- **Questions.** All start closed. Several can stay open together.
- **Search.** Questions follow the typing, and each typed word is marked in yellow in questions and answers. Capitals, hamza and tashkeel make no difference. Typing moves to "All"; a category chosen after that narrows the results. The number of questions is announced to screen readers. Without a result the page shows "No Data Found".
- **Categories.** All of them show on a wide screen. A phone shows five places at most, "…" included; its menu holds the rest, and a category chosen there takes the last place. The same happens on any screen when the names do not fit. Arrows, Home and End move between all categories.
- **Filter.** The Filtration component as a floating panel. Applied filters appear as chips under the field; each one can be removed.
- **Rating.** "Yes" or "No" under the answer, then a message in the same place. A failed rating keeps the buttons and says so.
- **Without JavaScript** every answer is open, and the categories and rating are hidden. Search and filter are GET forms (`q`, `type`) for a server that reads them.
- The language link of the header opens the same page in the other language. Other links go to `#main`; replace them with the real addresses.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Names of the categories | The same name for all: "تصنيف", "Category" (one "category") | Numbered, so each tab can be told from the others |
| English categories on desktop | Four and "…" | All five, as in the Arabic frame and the guide |
| Filter options | "Option (22)" in the pictures of the guide | One option for each sample question, with its real number |
| Menu of "…" | A vertical tab list with sample names | The Menu component, as the Tab contract asks, with the categories that have no place in the row |
| English "…" | Three dots as text | The icon button of the component, as in the Arabic frame |
| Microphone and search icon | 16px from the edge on one side | 8px, as the Search Box component |
| Rating of the answer | A picture of the guide; 8px after the English question, 24px after the Arabic one | 24px in both languages |
| Typing mistakes | A space before two Arabic questions; "الاجابه"; "الاول" | No space; "الإجابة"; "الأول" |
| Applied filters on desktop | Hidden in the frames | One row fits above the tabs without moving them, as in the picture of the guide. More rows move them |
| Arabic title | 268px wide | 10px wider: browsers do not tighten joined letters |
| Menu button on phones | At the end edge | At the start edge: the shared header, as in the other official templates |
| Footer on phones | No legal links; two links repeated in Arabic; a short line under one title; the English entity name passes the margin | The shared footer, as listed in `about-entity.contract.md` |
| Between 430px and 1440px | No frames | The phone layout below 768px, the desktop layout from there |

The Digital Stamp number is a sample. Replace it before use.

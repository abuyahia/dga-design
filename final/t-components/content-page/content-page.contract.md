# Content Page — Template Contract

```
contract_version: 1.0.0
template_id: content-page
status: approved 2027-01-02
source: Figma, Content Page Template (see reference.json)
```

## Purpose

A literal conversion of the official Content Page template to HTML, built on the
components of `final/components` and `final/s-components`. The standard page is for
ordinary texts. The heavy page is for long texts and adds a table of contents.
Names, logos and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/content-page.html`, `pages/content-page-en.html` | The standard page in Arabic and English |
| `pages/heavy-content-page.html`, `pages/heavy-content-page-en.html` | The heavy page in Arabic and English |
| `content-page.css` | Layout of the template only (`cp-` classes). Every control keeps its component class |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts |
| `reference.json` | The eight Figma frames: desktop and mobile of each page in each language |

The pages are generated: edit `scripts/build_content_page.py`, then run it.

## How to write a page

- A section is `.cp-section` with one `h2`; a subsection is `.cp-subsection` with one `h3` inside it. The number of a subsection comes from the CSS: do not write it in the title. It is visual only and is not part of the name of the heading.
- The blocks of a section stand in `.cp-flow`, 16px apart. `.cp-flow--tight` makes it 8px (section 5 of the heavy page).
- Lists are the List component in its three types. Use the ordered type only when the order matters.
- `.cp-media` is the place of an image or a video. Put the `<img>` or `<video>` inside it, and remove its `role` and `aria-label`. An image fills the box and may be cropped at its edges; a video is shown whole.
- A link inside a sentence has no icon. A link on its own line has the link icon.

## Behavior

- The language link of the header opens the same page in the other language.
- **Table of contents.** Each entry opens its section, and the entry of the section being read is marked, down to the last one. From 1024px it stands beside the text and stays in view while the page scrolls; below that it stands above the text. Without JavaScript the links still work, and the first entry stays marked.
- All other links go to `#main`; replace them with the real addresses.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Breadcrumb | "رابط" / "Link" twice | The home page, then the title of the page |
| Table of contents | Ends at section 5, while the page has six sections | All six sections |
| Table of contents on desktop | A still picture; no scrolling behavior is stated | Stays in view while the page scrolls |
| Second level of the Arabic ordered list | "أ-" on every line | "أ-", "ب-", "ت-", as the List component counts |
| Arabic standard page, above section 1 | 11px more than in the other frames | 32px as in the other frames |
| Link under section 4 of the Arabic standard page | At the far left | Under the text, at its start, as in the Arabic heavy page |
| Section titles | Named "heading 3" and "heading 4" in the text | `h2` and `h3` under the `h1` of the page, as the TOC Item component names them |
| Long text of section 3, Arabic standard page | One sentence pasted inside another | The same number of whole sentences |
| Typing mistakes | "typlical"; no space between some repeated sentences; "disabledWhen" | "typical"; a space; "disabled. When" |
| Link inside the sentence on phones | Lies over a gap in the text | Part of the sentence, so the line breaks differ |
| Large Arabic title | Letter spacing -2% | Browsers do not apply it to joined Arabic letters |
| Between 430px and 1440px | No frames | Our own layout |

"[اسم الصفحة]" and "Page Title" above the table of contents are the placeholders of
Figma: write the name of the page there. The Digital Stamp number is the sample of
Figma. Replace both before use.

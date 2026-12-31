# Municipality V1 QA — 2026-10-01 (revision 2: delivery readiness)

Status: **PASS**

## Coverage

- 64 generated HTML routes cover all 26 REQUIRED V1 page types, plus the policy page (RECOMMENDED) and a `city` profile preview (`city-home.html`, noindex).
- Demo records: 6 municipalities, 8 services, 6 notices (open / closing soon / closed), 5 projects (study / design / execution / completed), 3 consultations (open / analysing / outcome), 5 news items, 5 regulations & guides, 5 open datasets, 6 indicators, 6 issue categories × 3 types.
- Default Home profile: `regional`; the same renderer builds the `city` order.

## Revision 2 — delivery readiness

Fixes after the self-review (see chat review): imagery, navigation, footer, card hierarchy, production mode, live hand-offs, build-date statuses, customization guide, persisted browser gate.

| Item | Result |
|---|---|
| Imagery | 14 original flat illustrations (`assets/illustrations/`, project-owned) on projects, municipalities, notices, consultations, news and the Home hero; replaceable per record via `image` |
| Navigation | 7 top-level items (Home via the logo); one line at 1280px on every page |
| Footer | empty tools group removed; search and news moved into groups |
| Cards | whole-card link, `text-lg` titles, thumbnails; notices as row cards |
| Production mode | `settings.mode = production` hides demo notes; `platforms.*.url` activates every hand-off (services, notices, consultations, report links incl. `{type}` template); `reference_date = build` computes statuses at build time; Hijri map regenerated automatically when Node is present |
| Delivery guide | `CUSTOMIZATION.md` (identity, stamp, images, content, production switch, validation, CMS) |
| Browser gate | `tests/browser-municipality-v1.mjs` (`node tests/browser-foundation.mjs municipality`): **162/162** — 24 pages × RTL/LTR × 320/768/1280 (fit, one h1, styles, images loaded, alt present) plus filters, URL presets, task facet, tabs, whole-card focus, mobile menu + Escape, search, reduced motion, no-JS completeness |
| Authority regression gate | `node tests/browser-foundation.mjs authority`: **68/68** after the shared fixes |

Reuse correction: the notices "how to participate" blocks used hand-rolled `<details>`; they now render `final/components/accordion-new/item.html` (collapsed after enhancement, fully visible without JS); the notice detail shows its single procedure inline. `check_locked_contract.py` now rejects hand-rolled `<details>`/`<table>` in product templates. Browser gate: 162/162.

Grid system: every page grid now uses `.ds-grid` on the DGA 4/8/12-column tokens (gutters 16/32/32, container 1216): card grids 1/2/3, tasks and indicators `.ds-grid--quarters` 1/2/4, said/did `.ds-grid--halves` 1/2/2. Shared news, programs and resource listings moved to `.ds-grid` (Authority HTML gains the class; layout is 3 columns on desktop). All ad-hoc `grid-template-columns`/`minmax(rem)` page grids and their media queries were removed from product and composite CSS. Browser gate asserts columns per row and gutters at each breakpoint.

Shared listing fix: resource libraries (regulations, open data; also Authority knowledge) showed fixed 360px cards in one narrow column; cards now fill their cells at every width, libraries use a 3/2/1-column grid, and card titles keep heading typography. Browser gate adds a `cardsFill` check.

Shared fixes in this revision: contact channel list overflowed at 768px (`minmax(0,1fr)` + shrinkable text; Authority/Ministry contact pages benefit), optional images in the shared Editorial contract (records without images render exactly as before), `.record-card__media`/`.record-detail__media` styles.

## Final validation

- `python3 -B -m unittest discover -s tests -q`: 138 passed (23 in `test_municipality_v1.py`, 7 in `test_municipality_data.py`, plus shared-extension tests).
- `python3 scripts/audit.py --strict`: 0 errors, 0 warnings (309 inherited component rules NOT RUN, as before).
- `python3 scripts/check_locked_contract.py municipality --git`: PASS — no locked selectors, no raw colors/px, no Foundation copies, shell files unchanged.
- Browser (Chrome DevTools, local static server):
  - Horizontal overflow: none on all 64 pages at 320, 768 and 1280 px (RTL), and on 9 representative pages in LTR.
  - One `h1` per page and no image without `alt` on 22 representative pages; no console errors.
  - Filters: notices (type/status/municipality/reference search/URL `?kind=`), projects, consultations, municipalities; service task facet (`?task=`); empty states verified.
- Internal link/fragment/download graph: closed, no missing targets.
- Isolation: no reference to `products/authority`, `products/ministry` or their demo identities in the output.

## Regression builds

- Legacy/no argument, `--product ministry`, `--product authority`: pass. Their **HTML is byte-identical** to the M00 baseline except the authority `leadership.html` stylesheet path (Executive Profile promoted to `sections/`).
- Shared CSS/JS changed in their outputs (bug fixes and inert additions): `content-collections.css/.js`, `organization.css`, `service.css/.js`, `progress-indicator.css`, `home.js`, `token.css` (Table tokens appended).

## Foundation bugs found and fixed while building

| Bug | Also affected | Fix |
|---|---|---|
| Record cards and organization cards kept their 360px width in narrow viewports → horizontal page scroll at 320px | Authority news, knowledge, programs, organization | `--card-width:100%` below 768px; `minmax(0,1fr)` columns for `record-card` and `record-collection__list`; lighter nesting indent in the organization tree on mobile |
| `home.js` threw on every page of products that use a search page (no dialog) | Authority (every page) | Search enhancement runs only when the dialog exists |
| Shared contracts carried Authority wording/paths: detail breadcrumbs, resource download path | Any second product | `breadcrumb_parent`; downloads allowed under any `assets/products/<id>/downloads/` |

## Known limitations

- In the shipped demo configuration the hand-offs stay inactive (no URLs); setting `platforms.*.url` activates them (verified with a production build).
- Demo attachments have no `url`, so they are listed without download; adding `url` makes them downloads.
- Some demo wording lives in the demo data itself (e.g. «(نموذج عرض)» in titles, «بيانات تجريبية» in sources); it disappears when the client replaces the content, not via `mode`.
- A service whose platform has no URL in production still shows the shared "preview" launch note; configure every platform used by services before going live.
- Table: only the default Figma variant exists (compact / alternating / contained pending a full export).
- Locked-contract check reports pre-existing violations in other products (not changed here): Authority `regulatory.css` selects `.page-intro` and `.inline-alert`; Ministry `minister-profile.css` selects `.list`.

RECOMMENDED / OPTIONAL items not built in V1: leadership directory, fees & fines guide, planning & building hub page (the `city` home links to its parts), events, ideas platform, media gallery, engineering offices, interactive map, near-you, planning applications and contracts registers, careers.

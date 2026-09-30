# Research agent prompt

Fill `{SITE_URL}`, `{SITE_KEY}`, `{CATEGORY}`, `{OUT_PATH}`, `{SCHEMA_PATH}`.

---

You are researching ONE real reference website for a new government website
product category: **{CATEGORY}**. Your research will be combined with other
sites to design an independent product. Study information architecture,
content, page types and user journeys. Do not evaluate only visuals. Do not
copy long text.

Site: {SITE_URL}
Site key: {SITE_KEY}

## How to fetch

1. Use `curl -sL -m 30 -A "Mozilla/5.0" <url>` and extract structure with
   python3 (html.parser / regex) — nav menus, footer, headings, section
   classes, links. Save raw HTML in the scratchpad, not the repo.
2. Try sitemap sources: `/sitemap.xml`, a "خريطة الموقع" page linked in the
   footer, and the main menu.
3. If a page is blocked, empty, or JS-rendered, use the Chrome DevTools MCP
   tools (load them via ToolSearch: `select:mcp__chrome-devtools__navigate_page,mcp__chrome-devtools__take_snapshot,mcp__chrome-devtools__new_page`)
   and take an accessibility snapshot.
4. Visit the homepage plus ~12–20 representative inner pages: about, leadership,
   services listing + 2 service details, e-services, news listing + detail,
   projects/initiatives, investment, urban planning/building, open data,
   participation/reports, contact, FAQ, sub-municipalities, and anything
   sector-specific you discover.

## What to produce

Write ONE JSON file to `{OUT_PATH}` that validates against `{SCHEMA_PATH}`
(read it first). Arabic labels stay in Arabic. Be concrete: real menu labels,
real section order, real field names. Record fetch limits honestly in
`evidence.limits`. Do not invent data you did not observe.

Then validate: `python3 -c "import json;json.load(open('{OUT_PATH}'))"`.

## Return

Reply with at most 15 lines: pages visited count, top-level nav labels, the
5 most sector-specific findings, and fetch limits. No JSON dump.

---

## Benchmark mode (international references)

Used when `{MODE}` = benchmark. Local references define the sector model;
benchmark references are best-in-class sites (any country/language) used to
resolve gaps and raise quality. In benchmark mode:

- Write to `research/benchmark/<site-key>.json`.
- Still fill the core schema sections, but keep them brief (top-level nav,
  homepage sections, page inventory of relevant types only).
- Put the main effort into `benchmark_findings`: one entry per focus question
  in `{FOCUS}`, with the evidence URL, the observed structure/fields, and a
  recommendation expressed in terms of this product (not the source site).
- Translate labels to Arabic in parentheses where helpful; keep originals.

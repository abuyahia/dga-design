---
name: category-template-builder
version: 0.3.0
description: Build a complete sector website product (a "category" such as municipality, university, hospital, ministry, authority) on top of this repository's Foundation. Researches several real reference websites of the category in parallel, synthesizes an independent product model, then builds the product under products/<id>/ while keeping the locked shell (Digital Stamp, Navigation Header, Footer) and all Foundation components unchanged. Use when the user asks to create a new template category, sector kit, or "تصنيف جديد" / "قالب لتصنيف", or gives several real sector websites to model a product on.
---

# Category Template Builder

Turns "build a template for category X" into a complete product under
`products/<product-id>/`, following the approved 14-step process in
`docs/template-category-creation-workflow.md` (source of truth for step content).
This skill adds: parallel automated research, a fixed research schema, a locked
contract, and review gates.

Reference implementations to imitate (format, depth, file names):
`products/municipality/` (built end-to-end with this skill — best template),
`products/authority/` and `products/ministry/`.

## Phases and gates

| Phase | Steps | Output (under `products/<id>/`) | Gate |
|---|---|---|---|
| 0. Intake | 1–2 | `research/references.json` (real `product.json` is created in Phase 4) | Category name + 3–5 reference URLs |
| 1. Research | 3 | `research/<site>.json`, `<id>-reference-research.md` | — |
| 2. Model | 4–7 | `<id>-blueprint.md`, `<id>-demo-organization.md` | **STOP: user review** |
| 3. Mapping | 8–9 | `<id>-existing-vs-new.md`, `<id>-v1-build-plan.md` | **STOP: user review** |
| 4. Build | 10 | `pages/`, `templates/`, `content/demo/`, navigation/footer JSON | per-package validation |
| 5. Integrate + QA | 11–12 | `<id>-v1-qa.md` | locked-contract check passes |

Never start Phase 4 before both gates are approved. If the user delegates
("complete it, don't come back"), keep going but record every deviation in the
build plan's execution log and the QA file.

## Phase 1 — Research (parallel)

1. Launch one subagent per reference site **in a single message** (parallel).
   Prompt: `references/research-agent-prompt.md` with `{SITE_URL}`, `{SITE_KEY}`,
   `{CATEGORY}`, `{OUT_PATH}` filled in.
2. Each agent writes `products/<id>/research/<site-key>.json` conforming to
   `references/site-research.schema.json` and returns only a short summary.
3. Fetch strategy: `curl -sL -A "Mozilla/5.0"` first; if blocked or content is
   JS-rendered, fall back to Chrome DevTools MCP (navigate + snapshot).
4. After all agents finish, synthesize (in the main thread) the comparative
   report `<id>-reference-research.md` with the same section structure as
   `products/authority/authority-reference-research.md`: executive summary,
   scope/method/evidence limits, per-reference analysis, comparison matrix,
   shared patterns, non-default patterns, product conclusions, sources.

5. Validate every file: `python3 .claude/skills/category-template-builder/scripts/validate_research.py products/<id>/research/*.json products/<id>/research/benchmark/*.json`.

### Phase 1b — International benchmark (optional, recommended)

After local synthesis, list the open gaps (patterns absent or weak in local
references). Propose 3–4 best-in-class international sites that cover those
gaps, then run the same parallel agents in **benchmark mode** (see the prompt
file) with the gaps as `{FOCUS}` questions. Only one agent may use the Chrome
browser at a time; the rest use curl. Append a "Benchmark" section to the
research report: per gap, what the benchmarks do and the recommendation for
this product. Local references decide *what* the sector needs; benchmarks
decide *how well* to present it.

Research studies IA, content, page types and journeys — never copy text,
identity, or visual design.

## Locked contract (applies to every phase)

`references/locked-contract.md`. In short: the product must not modify or
restyle the shell (Digital Stamp, Navigation Header, Footer, skip link), Page
Intro / Breadcrumb, Foundation components, or tokens. Products configure them
through data (`navigation.json`, `footer.json`, `product.json`) only.

## Build rules

- Follow `AGENTS.md` reuse order (Reuse → Safe variant → New) for every page;
  the `gov-template-builder` skill covers single-page work.
- Page Specifications in the blueprint are authoritative; report gaps, do not
  silently simplify.
- Demo organization is fictional; content original and internally consistent.
- Build: `python3 scripts/build_site.py --product <id>`.
- Before any shared change, snapshot hashes of every existing product build and
  compare after each shared extension (package M00 pattern). Builds are
  deterministic, so any diff is a real regression.
- Dates: keep ISO dates in records; generate `content/demo/hijri.json` with
  `scripts/build_hijri_map.mjs` (Umm al-Qura) instead of adding fields to
  shared contracts. Pin a `reference_date` in product settings so date-derived
  statuses build deterministically.

## Phase 4 — Build mechanics

Read `references/build-mechanics.md` before writing renderers. In short:
- Page registry `pages/*.json` → `{id, route, renderer, content}`; listing
  content lives in `content/demo/<id>-page.json` (never reuse a collection's
  file name).
- One product adapter (`templates/adapter.py`, `apply(data, content_root)`)
  loads collections, resolves relations and appends detail pages; a
  `search.py` adapter runs last. Register both in
  `PRODUCT_DATA_ADAPTER_REGISTRY`.
- Product renderers expose `validate(page, asset_root)` and
  `render(page, render, asset_root, asset_prefix)`; each renders its own Page
  Intro. Declare `styles` (product CSS), `shared_styles`
  (e.g. `styles/composites/content-collections.css`), `scripts`
  (e.g. `styles/composites/content-collections.js`) and use `shared_module`
  for renderers that live in `sections/`.
- Prefer keeping sector relations in product data over adding fields to shared
  contracts.

## Phase 5 — Validation (all mandatory)

1. `python3 -B -m unittest discover -s tests -q` and a product test file
   modelled on `tests/test_municipality_v1.py`.
2. `python3 scripts/check_locked_contract.py <id> --git` → PASS.
3. Baseline comparison of existing products (HTML must stay byte-identical
   unless a promotion is intended and explained).
4. Browser sweep with Chrome DevTools (serve `dist/products/<id>/` with
   `python3 -m http.server`): horizontal overflow on every page at 320/768/1280,
   LTR spot check, one `h1`, console errors, filters via URL parameters.
   Snippets in `references/build-mechanics.md`.
5. `python3 scripts/audit.py --strict` (build the default site first so
   showcase runtime paths exist; register new components in `docs/inventory.json`).
6. Write `<id>-v1-qa.md`, update `docs/component-registry.md`.
7. Self-review as the client would (screenshots of home, a listing, a detail,
   mobile) against the "Delivery readiness" list in `references/build-mechanics.md`
   before reporting the product as deliverable.

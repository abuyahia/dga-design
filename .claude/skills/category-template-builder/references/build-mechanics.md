# Build mechanics and lessons (from the municipality run)

## Product layout

```text
products/<id>/
  product.json              schema_version 1; source_config ../../site/government.json
  navigation.json           navigation_label, navigation[], search_route
  footer.json               footer_navigation_label, footer_note, footer_groups, footer_tools, footer_legal_links
  pages/index.json          ordered list of page files
  pages/<id>.json           {id, route, renderer, content}
  content/demo/             collections (<name>.json), page content (<id>-page.json), settings.json, hijri.json
  templates/                adapter.py, search.py, validator.py, <family>.py renderers, <product>.css
  assets/                   downloads/, images; copied to assets/products/<id>/
```

Register the product in `scripts/build_site.py`: `PRODUCT_RENDERER_REGISTRY`,
`PRODUCT_DATA_ADAPTER_REGISTRY` (adapter first, search last) and
`PRODUCT_EXCLUSIVE_PAGE_REGISTRY` (only registered pages are built). The build
requires `index.html` and `services.html`.

## Renderer contract

- `validate(page, asset_root)` raises `ValueError` with a clear message.
- `render(page, render, asset_root, asset_prefix)` returns section markup and
  renders the page's single Page Intro (`render_page_intro`, and
  `detail_breadcrumb_items` for detail pages).
- One module can serve list + detail with `page['view']`.
- Put shared helpers in a sibling module imported after
  `sys.path.insert(0, str(Path(__file__).resolve().parent))`.
- Detail pages set `nav_current` (listing route) and `breadcrumb_parent`.

## Pitfalls met and fixed

| Symptom | Cause | Fix |
|---|---|---|
| Cards stacked or 360px wide | `content-collections.css` / `service.css` only load for their own sections | declare them in the renderer's `shared_styles` |
| Horizontal scroll at 320px | Card has `width: var(--card-width)` = 360px; grid items keep `min-width:auto` | redefine `--card-width` on product containers; use `minmax(0,1fr)` columns |
| JS filters did nothing | product renderers had no script hook | `scripts: ('styles/composites/content-collections.js',)`; filters are `data-filter-*` + `data-record` attributes; URL params with the same names preselect |
| Section heading centred without a link | shared `.section-heading` layout | render a plain `h2` when there is no "view all" link |
| Shared contracts contained another product's wording | Authority labels/paths hardcoded | add a backward-compatible parameter with the old value as default |
| Hijri dates missing | new dates added after generating the map | rerun `scripts/build_hijri_map.mjs` |

## Browser sweep snippet (Chrome DevTools `evaluate_script`)

```js
async () => {
  const idx = await (await fetch('search.html')).text();
  const pages = [...new Set(['index.html', ...[...idx.matchAll(/href="([a-z][a-z0-9-]*\.html)"/g)].map(m => m[1])])];
  const out = [];
  for (const width of [320, 768, 1280]) for (const p of pages) {
    const f = document.createElement('iframe');
    f.style.cssText = `position:fixed;top:0;left:0;width:${width}px;height:800px;visibility:hidden`;
    document.body.append(f);
    await new Promise(r => { f.onload = r; f.src = p + '?v=' + Date.now(); });
    await new Promise(r => setTimeout(r, 40));
    const sw = f.contentDocument.documentElement.scrollWidth;
    if (sw > width + 1) out.push([width, p, sw]);
    f.remove();
  }
  return out.length ? out : 'no overflow';
}
```

For LTR, set `f.contentDocument.documentElement.dir = 'ltr'` after load.

## Delivery readiness (lessons from the municipality self-review)

A product is not client-ready until all of these exist:

1. **Imagery.** Every card family has an `image` slot. When no client photos
   exist, ship original flat illustrations generated for the product
   (see `products/municipality/assets/illustrations/`, 16:9 SVG, alt="" because
   the title carries meaning). Never leave the default government hero photo.
2. **Navigation ≤ 7 top-level items** (the logo is Home) and verify it stays on
   one line at 1280px on every page — the active item is wider.
3. **Footer `footer_tools`** is for tool controls; do not put plain links there.
4. **Card titles** use a product link class (inherits heading size, whole-card
   link via `::after`), not `.link` (small, `max-content` width).
5. **Production switch** in product settings: `mode` (demo notes on/off),
   `platforms.*.url` (activates hand-offs), `reference_date: "build"`. Validate
   that every hand-off label is declared in `platforms`.
6. **Customer guide** (`CUSTOMIZATION.md`): identity, digital stamp
   (`registered` + raqmi URL), images, content files, production switch,
   validation commands, CMS export contract.
7. **Persisted browser gate**: `tests/browser-<id>-v1.mjs` registered as a mode
   in `tests/browser-foundation.mjs`; run with headless Chrome on port 9337:
   `node tests/browser-foundation.mjs <id> . /tmp/gate.json`. Re-run the
   Authority gate after any shared CSS change.

Grid/flex overflow rule of thumb: any grid whose items contain long text needs
`grid-template-columns: minmax(0,1fr)`; any flex child holding text needs
`min-inline-size: 0`.

**Self-review must cover pages rendered by shared renderers too** (news,
resources, portfolio, contact), not only product renderers: they are what the
client sees and shared defaults may be wrong (e.g. fixed 360px cards in a
single-column list). The browser gate checks `cardsFill` — every `.record-card`
in a grid is at least as wide as its track — so this regression cannot return.

**Page grids use the grid system, never local columns.** Card and tile grids
are `.ds-grid` (1/2/3 on the 4/8/12-column tokens), `.ds-grid--quarters`
(1/2/4) or `.ds-grid--halves` (1/2/2) from `styles/base/layout.css`; gutters come
from `--grid-*-gutter`. Product CSS may only lay out the *inside* of a component
(e.g. a row card's 1:3 thumbnail/body split). If a layout is missing, add a
variant to `layout.css` with its spans in `token.css`, not a product grid.

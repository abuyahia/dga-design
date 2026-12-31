# Locked contract

A category product composes the Foundation; it never forks it.

## Locked (product may configure via data only)

| Element | Source | Product control |
|---|---|---|
| Shell: skip link, Digital Stamp, Navigation Header, Footer | `templates/government/page.html`, `partials/site-header/`, `partials/site-footer/`, `final/s-components/digital-stamp/`, `final/s-components/navigation-header/`, `final/s-components/footer/` | `navigation.json`, `footer.json`, `product.json` |
| Page Intro + Breadcrumb | `sections/page-intro/`, `final/components/breadcrumb/`, `scripts/page_intro_markup.py`, `scripts/breadcrumb_markup.py` | variant + data |
| Foundation components | `final/components/*/`, `final/s-components/*/` | markup contract + documented variants |
| Tokens | `token.css`, `templates/government/tokens.css` | none |

## Rules

1. No file under `products/<id>/` may redefine selectors owned by a locked
   component (e.g. `.navigation-header`, `.footer`, `.digital-stamp`,
   `.page-intro`, `.breadcrumb`, `.button`, `.card`…).
2. No raw color / spacing / font values in product CSS when a token exists.
3. No copy of a Foundation component's HTML/CSS/JS inside a product.
4. No hand-rolled markup for something a component owns: render the component
   template instead (`<details>` → `final/components/accordion-new/item.html` inside a
   `data-faq` wrapper + `sections/faq/faq.runtime.js`; `<table>` →
   `scripts/table_markup.render_table`). Before writing any interactive or
   structured markup, look it up in `docs/component-registry.md`.
5. A needed change to a locked element is a Foundation change: stop, report,
   and follow AGENTS.md §32 (Shared Component Safety).

Automated: `python3 scripts/check_locked_contract.py <product-id> --git`
(rules 1–4 plus unchanged shell files). Redefining a component **token** on the
product's own containers is allowed and is the right way to adapt a component
to a layout — e.g. `.product-collection { --card-width: 100%; }` instead of
`.product-collection .card { width: 100% }`.

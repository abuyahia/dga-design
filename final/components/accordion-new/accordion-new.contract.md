> تحديث الدفعة 3.1: [العقد التنفيذي المشترك](../../../docs/core-qualification.md) يحدد السلوك الحالي ويعلو على أوصاف الحالات التاريخية أدناه.

# Accordion — Component Contract

```
contract_version: 1.0.0
component_id:     accordion-new
status:           stable
category:         disclosure
last_reviewed:    2026-06-12
```

---

## Component Type

Primitive

---

## Dependencies

None.

---

## 1. Purpose

An Accordion item reveals or conceals a block of content when its header is activated. It uses progressive disclosure to reduce cognitive load and page length.

Use an accordion when users need selective access to content sections and can orient themselves from the title alone. Do NOT use when all content should be visible by default or when the hidden content is critical to task completion.

---

## 2. Anatomy

```
.accordion                         ← root div, owns border-top divider
├── .accordion__trigger            ← <button>, toggle control
│   ├── .accordion__title          ← heading text (flex: 1)
│   └── .accordion__icon           ← chevron SVG, aria-hidden, rotates on expand
└── .accordion__panel              ← collapsible region (hidden when collapsed)
    └── .accordion__body           ← content slot
```

---

## 3. HTML Contract

### Default — collapsed (Trailing icon, Medium, Flush=False)

```html
<div class="accordion accordion--md">
  <button
    class="accordion__trigger"
    type="button"
    id="accordion-trigger-1"
    aria-expanded="false"
    aria-controls="accordion-panel-1"
  >
    <span class="accordion__title">Accordion Title</span>
    <svg class="accordion__icon" aria-hidden="true" data-icon="arrow-down-01" data-icon-type="stroke-rounded" viewBox="0 0 16 16" fill="none"><path d="M4.40248 5.70352C4.48374 5.81111 4.72634 6.13227 4.87083 6.31741C5.16021 6.68822 5.55561 7.18094 5.98215 7.67221C6.41085 8.16595 6.86119 8.64681 7.26126 9.00031C7.46187 9.17756 7.63809 9.31225 7.78351 9.39992C7.92028 9.48237 8.00107 9.49951 8.00107 9.49951C8.00107 9.49951 8.07949 9.48236 8.21625 9.39992C8.36167 9.31225 8.53789 9.17757 8.7385 9.00031C9.13858 8.64682 9.58892 8.16595 10.0176 7.6722C10.4441 7.18093 10.8396 6.6882 11.1289 6.31739C11.2734 6.13224 11.5157 5.81154 11.5969 5.70395C11.7607 5.4816 12.074 5.43365 12.2964 5.5974C12.5187 5.76116 12.5662 6.07415 12.4025 6.2965L12.4013 6.29806C12.3162 6.41077 12.0648 6.74363 11.9173 6.93261C11.6214 7.3118 11.2144 7.81907 10.7727 8.32781C10.3332 8.83406 9.84938 9.35319 9.40064 9.74969C9.17684 9.94744 8.94998 10.1253 8.73253 10.2563C8.52882 10.3791 8.27089 10.5 7.99988 10.5C7.72887 10.5 7.47095 10.3791 7.26723 10.2563C7.04979 10.1252 6.82293 9.94744 6.59913 9.74969C6.15038 9.35319 5.6666 8.83406 5.22705 8.32782C4.78535 7.81909 4.3784 7.31182 4.08248 6.93264C3.93494 6.74359 3.68363 6.41086 3.5986 6.29828L3.59752 6.29686C3.43376 6.07451 3.48103 5.76119 3.70337 5.59743C3.92571 5.43368 4.23872 5.48119 4.40248 5.70352Z" fill="currentColor"/></svg>
  </button>
  <div
    class="accordion__panel"
    id="accordion-panel-1"
    role="region"
    aria-labelledby="accordion-trigger-1"
  >
    <div class="accordion__body">
      Content text goes here.
    </div>
  </div>
</div>
```

### Expanded state

Set `aria-expanded="true"` on the trigger — the panel becomes visible via CSS.

```html
<button
  class="accordion__trigger"
  type="button"
  id="accordion-trigger-1"
  aria-expanded="true"
  aria-controls="accordion-panel-1"
>
  ...
</button>
```

### Disabled state

```html
<button class="accordion__trigger" type="button" disabled aria-expanded="false">
  <span class="accordion__title">Disabled Accordion</span>
  <svg class="accordion__icon" aria-hidden="true" ...></svg>
</button>
```

---

## 4. Modifier Classes

| Class | Effect |
|---|---|
| `.accordion--sm` | Small size — 8px padding-block on header |
| `.accordion--md` | Medium size — 12px padding-block on header |
| (none) | Large size — 16px padding-block on header (default) |
| `.accordion--icon-leading` | Icon placed at inline-start of header; content panel indented on inline-start |
| `.accordion--flush` | Zero horizontal padding on header; interaction background and focus ring bleed to fill parent container |

Modifiers can be combined:

```html
<div class="accordion accordion--sm accordion--flush accordion--icon-leading">
```

---

## 5. States

| State | Trigger | Notes |
|---|---|---|
| Default | (base) | No background |
| Hovered | `:hover` on trigger | Background overlay via `::before` |
| Pressed | `:active` on trigger | Darker background overlay via `::before` |
| Focused | `:focus-visible` on trigger | 2px inset outline; Flush uses bleed `::after` |
| Disabled | `[disabled]` on trigger | Muted title and content color; no bg states; cursor: not-allowed. Do not add `data-enhancement-disabled` to a permanently disabled item: it marks the temporary state before JavaScript runs, and its content stays readable. |

---

## 6. Expanded / Collapsed

Expansion is controlled by `aria-expanded` on the trigger button.

- `aria-expanded="false"` → panel hidden
- `aria-expanded="true"` → panel visible

The icon rotates 180° via CSS transform when `aria-expanded="true"`.

JavaScript responsibility: toggle `aria-expanded` value on click. No class toggling required.

---

## 7. Icon

The icon slot uses a single down-chevron SVG. CSS rotates it 180° when expanded.

- Always set `aria-hidden="true"` on the icon — it is purely decorative.
- Do not add alt text or title to the icon SVG.
- The icon follows `currentColor` for stroke/fill — it inherits the trigger's text color.

---

## 8. Flush Variant

The flush variant removes horizontal padding from the header, aligning the title to the container edge. The interaction background (hover/pressed) and focus ring extend beyond the header bounds to fill the parent container width.

**Requirement:** The parent container must have `overflow: clip` (or `overflow: hidden`) to prevent the bleed overlay from extending outside the desired boundary.

```html
<div style="overflow: clip; padding-inline: 16px;">
  <div class="accordion accordion--flush">
    ...
  </div>
</div>
```

---

## 9. RTL Support

No RTL modifier class required. Set `dir="rtl"` on an ancestor element. All padding, margin, and position values use CSS logical properties (`padding-inline-start`, `padding-inline-end`, `inset-inline-start`, etc.) which automatically mirror in RTL.

---

## 10. Accessibility Contract

| Requirement | Implementation |
|---|---|
| Trigger is a native button | `<button type="button">` |
| Expanded state communicated | `aria-expanded="true/false"` on button |
| Panel linked to trigger | `aria-controls` on button, matching `id` on panel |
| Panel labels itself | `role="region"` + `aria-labelledby` pointing to trigger `id` |
| Icon is decorative | `aria-hidden="true"` on SVG |
| Keyboard activation | Native button handles Enter and Space |
| Focus indicator | `:focus-visible` with 2px solid outline (inset) |
| Disabled communicates state | `disabled` attribute (native semantics) |

---

## 11. Token Dependency

All tokens below are pending addition to `token.css`. Component uses global token fallbacks in the interim.

```
--accordion-border-color
--accordion-title-color
--accordion-title-color-disabled
--accordion-content-color-disabled
--accordion-content-color
--accordion-bg-hovered
--accordion-bg-pressed
--accordion-focus-ring-color
--accordion-focus-ring-width
--accordion-title-font-family
--accordion-title-font-size
--accordion-title-font-weight
--accordion-title-line-height
--accordion-content-font-size
--accordion-content-font-weight
--accordion-content-line-height
--accordion-lg-padding-block
--accordion-md-padding-block
--accordion-sm-padding-block
--accordion-padding-inline
--accordion-content-padding-top
--accordion-content-padding-bottom
--accordion-content-icon-indent
--accordion-content-icon-indent-flush
--accordion-gap
--accordion-content-gap
--accordion-icon-size
--accordion-transition-duration
--accordion-transition-easing
```

---

## 12. Do / Do Not

| Do | Do Not |
|---|---|
| Use `<button>` for the trigger | Use `<div>` or `<a>` as the trigger |
| Set `aria-expanded` on the button | Set `aria-expanded` on the panel |
| Rotate the icon with CSS | Swap DOM icon elements on expand/collapse |
| Use `[disabled]` attribute | Use only `aria-disabled` for functional disable |
| Wrap flush accordion in an `overflow: clip` container | Use flush without a containing boundary |
| Put accordion items in a list wrapper (accordion-list) | Use isolated accordions without a group wrapper |

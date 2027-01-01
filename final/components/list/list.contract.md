# List Component Contract

**Component**: `list`
**Version**: 1.0.0
**Status**: pending_audit

---

## Overview

The List component renders ordered, unordered, or icon-annotated lists. It supports two nesting levels (Level One and Level Two) and three visual styles (Primary, Neutral, On-Color). Fully bilingual: LTR and RTL via the `dir` attribute.

The component consists of two reusable parts:
- **List** — the container (`<ol>` or `<ul>`)
- **List item** — the atomic row (`<li>`)

---

## HTML Structure

**Markers are CSS-generated. There is no marker element in the HTML.**

Ordered and unordered list markers (numbers, letters, dash, bullet) are produced by CSS counters and `::before` pseudo-elements. The `<li>` contains only the text content.

### Ordered list (LTR and RTL)

```html
<!-- LTR: CSS ::before generates "1-", "a-", etc. on the left -->
<ol class="list list--ordered list--primary" role="list">
  <li class="list__item list__item--level-one">
    <span class="list__text">Item text</span>
  </li>
  <li class="list__item list__item--level-two">
    <span class="list__text">Sub-item text</span>
  </li>
</ol>

<!-- RTL: same DOM. CSS ::before generates "1-", "أ-" etc. on the right.
     dir="rtl" on this element or any ancestor activates RTL markers. -->
<ol class="list list--ordered list--primary" role="list" dir="rtl">
  <li class="list__item list__item--level-one">
    <span class="list__text">عنصر قائمة</span>
  </li>
  <li class="list__item list__item--level-two">
    <span class="list__text">عنصر قائمة</span>
  </li>
</ol>
```

### Unordered list (LTR and RTL)

```html
<!-- LTR: CSS ::before generates "-" (level one) and "•" (level two) -->
<ul class="list list--unordered list--neutral" role="list">
  <li class="list__item list__item--level-one">
    <span class="list__text">Item text</span>
  </li>
  <li class="list__item list__item--level-two">
    <span class="list__text">Nested item text</span>
  </li>
</ul>

<!-- RTL: same DOM. CSS ::before generates the same characters on the right. -->
<ul class="list list--unordered list--neutral" role="list" dir="rtl">
  <li class="list__item list__item--level-one">
    <span class="list__text">عنصر قائمة</span>
  </li>
  <li class="list__item list__item--level-two">
    <span class="list__text">عنصر قائمة</span>
  </li>
</ul>
```

### With Icon list

```html
<!-- LTR and RTL: same DOM order [.list__icon][.list__text].
     The icon is on the left in LTR and on the right in RTL.
     No DOM change needed between LTR and RTL. -->
<ul class="list list--with-icon list--primary" role="list">
  <li class="list__item list__item--level-one">
    <span class="list__icon" aria-hidden="true">
      <svg width="16" height="16" aria-hidden="true" focusable="false" data-icon="checkmark-circle-02" data-icon-type="stroke-rounded" viewBox="0 0 16 16" fill="none"><path d="M11.0353 6.33784C11.2219 6.13429 11.2081 5.818 11.0045 5.63141C10.801 5.44481 10.4847 5.45856 10.2981 5.66212L6.9843 9.27717L5.6869 7.97976C5.49163 7.7845 5.17505 7.7845 4.97979 7.97976C4.78453 8.17502 4.78453 8.49161 4.97979 8.68687L6.64646 10.3535C6.74289 10.45 6.87453 10.5028 7.01087 10.4999C7.14722 10.4969 7.27643 10.4384 7.36859 10.3378L11.0353 6.33784Z" fill="currentColor"/><path d="M8.00001 15.1666C4.04197 15.1666 0.833344 11.958 0.833344 7.99998C0.833344 4.04194 4.04197 0.833313 8.00001 0.833313C11.9581 0.833313 15.1667 4.04194 15.1667 7.99998C15.1667 11.958 11.9581 15.1666 8.00001 15.1666ZM1.83334 7.99998C1.83334 11.4057 4.59425 14.1666 8.00001 14.1666C11.4058 14.1666 14.1667 11.4057 14.1667 7.99998C14.1667 4.59422 11.4058 1.83331 8.00001 1.83331C4.59425 1.83331 1.83334 4.59422 1.83334 7.99998Z" fill-rule="evenodd" clip-rule="evenodd" fill="currentColor"/></svg>
    </span>
    <span class="list__text">Item text</span>
  </li>
  <li class="list__item list__item--level-two">
    <span class="list__icon" aria-hidden="true">
      <svg width="16" height="16" aria-hidden="true" focusable="false" data-icon="checkmark-circle-02" data-icon-type="stroke-rounded" viewBox="0 0 16 16" fill="none"><path d="M11.0353 6.33784C11.2219 6.13429 11.2081 5.818 11.0045 5.63141C10.801 5.44481 10.4847 5.45856 10.2981 5.66212L6.9843 9.27717L5.6869 7.97976C5.49163 7.7845 5.17505 7.7845 4.97979 7.97976C4.78453 8.17502 4.78453 8.49161 4.97979 8.68687L6.64646 10.3535C6.74289 10.45 6.87453 10.5028 7.01087 10.4999C7.14722 10.4969 7.27643 10.4384 7.36859 10.3378L11.0353 6.33784Z" fill="currentColor"/><path d="M8.00001 15.1666C4.04197 15.1666 0.833344 11.958 0.833344 7.99998C0.833344 4.04194 4.04197 0.833313 8.00001 0.833313C11.9581 0.833313 15.1667 4.04194 15.1667 7.99998C15.1667 11.958 11.9581 15.1666 8.00001 15.1666ZM1.83334 7.99998C1.83334 11.4057 4.59425 14.1666 8.00001 14.1666C11.4058 14.1666 14.1667 11.4057 14.1667 7.99998C14.1667 4.59422 11.4058 1.83331 8.00001 1.83331C4.59425 1.83331 1.83334 4.59422 1.83334 7.99998Z" fill-rule="evenodd" clip-rule="evenodd" fill="currentColor"/></svg>
    </span>
    <span class="list__text">Nested item text</span>
  </li>
</ul>
```

---

## CSS Modifiers

### Container modifiers (applied to `<ol>` or `<ul>`)

| Modifier           | Effect                                    |
|--------------------|-------------------------------------------|
| `.list--ordered`   | Ordered list (pair with `<ol>`)           |
| `.list--unordered` | Unordered list (pair with `<ul>`)         |
| `.list--with-icon` | Icon-annotated list (pair with `<ul>`)    |
| `.list--primary`   | Brand green text (`--list-text-primary`)  |
| `.list--neutral`   | Default dark text (`--list-text-neutral`) |
| `.list--on-color`  | White text (`--list-text-oncolor`)        |

### Item modifiers (applied to `<li>`)

| Modifier                    | Effect                                             |
|-----------------------------|----------------------------------------------------|
| `.list__item--level-one`    | No indent (default)                                |
| `.list__item--level-two`    | 24px inline-start indent (`--list-item-indent`)    |

---

## Anatomy

| Element             | Tag    | Class              | Notes                                              |
|---------------------|--------|--------------------|----------------------------------------------------|
| List container      | ol/ul  | `.list`            | `role="list"` required                             |
| List item row       | li     | `.list__item`      | —                                                  |
| Marker (ordered)    | —      | `::before` | CSS-generated. No HTML element. |
| Marker (unordered)  | —      | `::before` | CSS-generated. No HTML element. |
| Icon wrapper        | span   | `.list__icon`      | With Icon type only. `aria-hidden="true"` required |
| Item text           | span   | `.list__text`      | —                                                  |

---

## Tokens

All `--list-*` tokens are proposed and must be added to `token.css`.

| Token                        | Proposed value                           |
|------------------------------|------------------------------------------|
| `--list-text-primary`        | `var(--Text-text-primary)`               |
| `--list-text-neutral`        | `var(--Text-text-default)`               |
| `--list-text-oncolor`        | `var(--Text-text-oncolor-primary)`       |
| `--list-item-gap`            | `var(--Global-spacing-md)` = 8px         |
| `--list-item-indent`         | `var(--Global-spacing-3xl)` = 24px       |
| `--list-item-font-family`    | `var(--Font-Family-font-family-text)`    |
| `--list-item-font-size`      | `var(--Size-Text-typo-size-text-md)`     |
| `--list-item-line-height`    | `var(--Line-Height-Text-line-heights-text-md)` |
| `--list-item-icon-size`      | `16px`                                   |
| `--list-item-font-weight`    | `400`                                    |

---

## Accessibility Requirements

| Requirement                            | Implementation                                                    |
|----------------------------------------|-------------------------------------------------------------------|
| List role preserved with Safari        | `role="list"` on container                                        |
| Icon accessible label suppressed       | `aria-hidden="true"` on `.list__icon`                             |
| Accessible text always present         | `.list__text` provides readable label for every item              |
| No interactive focus behavior          | List items are non-interactive; no `tabindex` or role needed      |
| Bidirectional text                     | `dir="rtl"` on container or parent `<html>` for RTL layouts       |

---

## States

None. This component has no interactive states.

---

## RTL Behavior

### Ordered and Unordered markers

`::before` is the first flex item, and the row follows the text direction: the marker is on the **LEFT** in LTR and on the **RIGHT** in RTL, as in Figma. No RTL position rule exists; do not add `::after` markers.

Only the Level Two ordered counter changes in RTL, to Arabic letters. `dir="rtl"` works on the `.list` itself or on any ancestor.

### With Icon position

DOM order is always `[.list__icon][.list__text]`. The row follows the text direction, so the icon is on the left in LTR and on the right in RTL. No DOM change and no `order` rule.

### Level Two indent

`padding-inline-start` is a CSS logical property: resolves to `padding-left` in LTR and `padding-right` in RTL automatically.

| Element              | LTR                            | RTL                            |
|----------------------|--------------------------------|--------------------------------|
| Ordered marker       | `::before` → LEFT              | `::before` → RIGHT             |
| Unordered marker     | `::before` → LEFT              | `::before` → RIGHT             |
| With Icon position   | `[icon][text]` → natural       | `[icon][text]` → icon RIGHT    |
| Level Two indent     | `padding-left: 24px`           | `padding-right: 24px`          |

---

## Marker Reference

| Type      | Level | LTR (::before)        | RTL (::before)          |
|-----------|----|----------------------|------------------------|
| Ordered   | One   | `counter() + "-"`  = `1-` | same content; the dash falls between digit and text |
| Ordered   | Two   | `lower-alpha + "-"` = `a-` | `arabic-alpha + "-"` = `أ-` |
| Unordered | One   | `"-"`               | `"-"`                  |
| Unordered | Two   | `"•"`               | `"•"`                  |
| With Icon | —     | — (icon via HTML)   | — (icon via HTML) |

---

## On-Color Usage

The `--on-color` style variant renders white text. The consuming layout **must** provide a dark or brand-color background. This component does not define its own background.

```html
<section style="background: var(--sa-600);">
  <ul class="list list--unordered list--on-color" role="list">
    ...
  </ul>
</section>
```

---

## Do Not

- Do not apply `.list--on-color` on a white or light background — text will be invisible.
- Do not omit `role="list"` when using `list-style: none` — VoiceOver/Safari will lose list semantics.
- Do not omit `aria-hidden="true"` on `.list__icon` — the SVG will create redundant AT output.
- Do not nest a `.list` inside another `.list` without using the Level Two modifier on items — indent will be missing.

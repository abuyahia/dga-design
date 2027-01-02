> تحديث الدفعة 3.1: [العقد التنفيذي المشترك](../../../docs/core-qualification.md) يحدد السلوك الحالي ويعلو على أوصاف الحالات التاريخية أدناه.

# Text Input — Component Contract

```
contract_version: 1.0.0
component_id:     text-input
status:           stable
category:         form
last_reviewed:    2026-06-06
```

---

## 1. Purpose

Text Input captures a single line of freeform text from the user. It is used inside forms and composes with the label component, input-affix (prefix/suffix icons), and a form-field error message at the assembly layer.

It is NOT for:
- Multi-line text → use Textarea
- Selecting from options → use Select or Combobox
- Number entry with increment/decrement controls → use Number Input

---

## 2. When to Use / When NOT to Use

| Situation | Use Text Input? |
|---|---|
| Short freeform text (name, email, search) | Yes |
| Multi-line content | No — use Textarea |
| Selecting from a fixed list | No — use Select |
| Structured format (date, phone) | Yes — set `type` appropriately |
| With prefix icon or affix label | Yes — compose with input-affix |
| Display-only value | Prefer read-only text input or plain text |

---

## 3. Anatomy

```
.text-input                     ← root wrapper (flex-column, label-gap)
  .text-input__label            ← <label> element (text-sm, label color)
  .text-input__field            ← border box (relative, overflow:hidden)
    .text-input__field::after   ← focus/pressed underline accent (2px, absolute bottom)
    .text-input__inner          ← inner padding container (inline padding + flex)
      .text-input__input        ← native <input> element
      .text-input__icon [optional] ← decorative input icon
  .text-input__helper [optional] ← helper text or error message (icon + text, 14px)
```

**Slot rules:**

| Slot | Required | Notes |
|---|---|---|
| `.text-input__label` | Required | Must be a `<label>` with `for` matching input `id` |
| `.text-input__field` | Required | Do not remove — hosts underline, border, and state styling |
| `.text-input__inner` | Required | Do not remove — provides padding |
| `.text-input__input` | Required | Must be a native `<input>` element |
| `.text-input__icon` | Optional | Decorative SVG inside `.text-input__inner`; use `aria-hidden="true"` |
| `.text-input__helper` | Optional | `<p>` after the field with an `id`; the input names it in `aria-describedby`. Starts with `.text-input__helper-icon` (`help-circle`, 16px, `aria-hidden="true"`). Red with `.text-input--error` |

Use `.text-input--label-semibold` on the root when a semibold field label is
required. Required markers reuse `.label__required` from the Label component;
do not introduce consumer-specific marker classes. The marker comes before the
text, as in the Label component. In a disabled field it is gray.

---

## 4. HTML Contract

### Standard text input (large, default)
```html
<div class="text-input">
  <label class="text-input__label" for="field-id">Label</label>
  <div class="text-input__field">
    <div class="text-input__inner">
      <input
        class="text-input__input"
        type="text"
        id="field-id"
        name="field-name"
        placeholder="Placeholder text"
      />
    </div>
  </div>
</div>
```

### Medium size
```html
<div class="text-input text-input--md">
  ...
</div>
```

### Required field
```html
<div class="text-input">
  <label class="text-input__label" for="field-id">
    <span class="label__required" aria-hidden="true">*</span> Label
  </label>
  <div class="text-input__field">
    <div class="text-input__inner">
      <input class="text-input__input" type="text" id="field-id"
        placeholder="Placeholder text" required aria-required="true" />
    </div>
  </div>
</div>
```

### Helper text
```html
<div class="text-input">
  <label class="text-input__label" for="field-id">Label</label>
  <div class="text-input__field">
    <div class="text-input__inner">
      <input class="text-input__input" type="text" id="field-id"
        placeholder="Placeholder text" aria-describedby="field-help" />
    </div>
  </div>
  <p class="text-input__helper" id="field-help"><svg class="text-input__helper-icon" aria-hidden="true">…</svg>Helper text</p>
</div>
```
Add `.text-input--error` and `aria-invalid="true"`, and the same line is the error message, as in Figma.

### Error state
```html
<!-- Message outside the component: consumer provides the element and aria-describedby linkage -->
<div class="text-input text-input--error">
  <label class="text-input__label" for="field-id">Label</label>
  <div class="text-input__field">
    <div class="text-input__inner">
      <input class="text-input__input" type="text" id="field-id"
        aria-describedby="field-error" aria-invalid="true"
        placeholder="Placeholder text" />
    </div>
  </div>
</div>
<span id="field-error" role="alert">Error message text</span>
```

### Disabled
```html
<div class="text-input text-input--disabled">
  <label class="text-input__label" for="field-id">Label</label>
  <div class="text-input__field">
    <div class="text-input__inner">
      <input class="text-input__input" type="text" id="field-id"
        placeholder="Placeholder text" disabled />
    </div>
  </div>
</div>
```

> **Note:** `disabled` on the `<input>` provides native AT support. The `.text-input--disabled` class is for CSS styling only. Do not add `aria-disabled` to the input — use the native attribute.

### Read-only
```html
<div class="text-input text-input--readonly">
  <label class="text-input__label" for="field-id">Label</label>
  <div class="text-input__field">
    <div class="text-input__inner">
      <input class="text-input__input" type="text" id="field-id"
        value="Display value" readonly />
    </div>
  </div>
</div>
```

### Filled Darker style
```html
<div class="text-input text-input--filled-darker">
  ...
</div>
```

### Filled Lighter style
```html
<div class="text-input text-input--filled-lighter">
  ...
</div>
```

### RTL
```html
<!-- Apply dir="rtl" to .text-input, its parent, or <html> -->
<div class="text-input" dir="rtl">
  <label class="text-input__label" for="field-id">التسمية</label>
  <div class="text-input__field">
    <div class="text-input__inner">
      <input class="text-input__input" type="text" id="field-id"
        placeholder="نص توضيحي" />
    </div>
  </div>
</div>
```

---

## 5. Modifier Classes

| Class | Description |
|---|---|
| `.text-input--md` | Medium size (32px height, 14px font) |
| `.text-input--error` | Error state (error border in default, hover and focus; error underline on focus and press) |
| `.text-input--disabled` | Disabled state (muted border, muted text, no interactions) |
| `.text-input--readonly` | Read-only state (neutral border, no underline; keyboard focus shows the 2px ring) |
| `.text-input--filled-darker` | Filled darker background style (no default border) |
| `.text-input--filled-lighter` | Filled lighter background style (no default border) |

**Modifier combinations:**

| Combination | Valid? | Notes |
|---|---|---|
| `--md` + `--error` | Yes | Medium size with error |
| `--error` + `--disabled` | Yes | Disabled takes visual priority — error border suppressed |
| `--error` + `--readonly` | Yes | Read-only border takes priority, as in Figma. Keep `aria-invalid` and the visible error message |
| `--filled-darker` + `--error` | Yes | Error border overrides transparent border |
| `--disabled` + `--readonly` | Not recommended | Use one or the other |

---

## 6. States

| State | CSS trigger | Description |
|---|---|---|
| Default | base | Resting state |
| Hovered | `:hover` on `.text-input__field` | Default style: border darkens. Filled styles: default gray border appears |
| Focused | `:focus-within` on `.text-input__field` | Default gray border + 2px underline + shadow. Filled darker turns white |
| Pressed | `:active` on `.text-input__field` | Darker background + light gray border + centred underline, 35% of the width |
| Disabled | `.text-input--disabled` | Light gray border, no fill in any style, no interactions |
| Read-only | `.text-input--readonly` | Light gray border, no fill in any style. No hover, press, underline or shadow; the keyboard outline stays |

---

## 7. Accessibility

### Required attributes

| Context | Required attribute |
|---|---|
| Always | `id` on input, `for` on label — must match |
| Required field | `required` + `aria-required="true"` on input |
| Error state | `aria-invalid="true"` + `aria-describedby="[error-id]"` on input |
| Read-only | `readonly` on input (native AT announcement) |
| Disabled | `disabled` on input (native AT announcement) |
| RTL | `dir="rtl"` on `.text-input` or ancestor |

### Error message responsibility
The component provides the visual error state (`.text-input--error`) and the line for the message (`.text-input__helper`). The text of the message, its `id` and the check itself belong to the form.

### Focus indicator
The focus underline (2px, `#0D121C` on white) provides a WCAG 2.4.11 compliant focus indicator (~21:1 contrast). Do not suppress the `::after` indicator. The field shows no outer ring, as in Figma; only a read-only field shows the shared 2px ring, because it has no underline.

### Placeholder contrast
`--text-input-text-placeholder` (#6C737F) on `#FFF` = ~4.8:1. Passes WCAG 1.4.3 for normal-size text.

---

## 8. `type` Attribute

Set `type` based on the data being collected:

| Data type | Recommended `type` |
|---|---|
| Free text | `text` (default) |
| Email address | `email` |
| Phone number | `tel` |
| Search query | `search` |
| URL | `url` |
| Password | `password` |
| Number | `number` |

---

## 9. `autocomplete` Attribute

Set `autocomplete` per the field's purpose. Examples:
- `autocomplete="name"` — full name
- `autocomplete="email"` — email address
- `autocomplete="off"` — disable (only for truly unique values)

---

## 10. Assembly Context

```
text-input
  ↓ composes with input-affix (prefix / suffix icons / text)
  ↓ composes with form-field (label + input + hint + error message)
  ↓ composes with form (multiple form-fields + submit button)
```

The only message inside `.text-input` is `.text-input__helper`. Messages that cover several fields belong to the form.

---

## 11. Token Dependencies

All `--text-input-*` tokens must be defined in `token.css`. See `analysis.md` Missing Tokens section for the full list. Until added to `token.css`, fallback values in `text-input.css` are active.

---

## 12. AI Generation Rules

```
AI rule: text-input root element is always <div class="text-input">.
AI rule: label is always <label class="text-input__label" for="...">. Never <span> or <p>.
AI rule: input is always <input class="text-input__input"> inside .text-input__inner inside .text-input__field.
AI rule: error state uses .text-input--error on root + aria-invalid="true" + aria-describedby on input.
AI rule: disabled uses .text-input--disabled on root + disabled attribute on input.
AI rule: read-only uses .text-input--readonly on root + readonly attribute on input.
AI rule: RTL uses dir="rtl" on root or ancestor. text-input.css already swaps the inner padding (16px at the right, 8px at the left, as in Figma); do not override it.
AI rule: Do not add inline styles to any .text-input* element.
AI rule: To change the border colour, set border-color on .text-input__field. Do not set its border width; ::before draws the border.
AI rule: The .text-input__field::after underline must not be removed or overridden to display:none.
```

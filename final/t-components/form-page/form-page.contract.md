# Form — Template Contract

```
contract_version: 1.0.0
template_id: form-page
status: approved 2027-01-02
source: Figma, Form Template (see reference.json)
```

## Purpose

A literal conversion of the official Form template to HTML, built on the components of
`final/components` and `final/s-components`. The page is one step of a form: the fields,
and beside them the list of steps. The sample shows Text Input in all its states. Names,
logos and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/form.html`, `pages/form-en.html` | The page in Arabic and English |
| `form-page.css` | Layout of the template only (`form-page-` classes). Every control keeps its component class |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts |
| `reference.json` | The four Figma frames: desktop and mobile in each language |

The pages are generated: edit `scripts/build_form_page.py`, then run it. Its `field()`
writes one field, and `progress()` writes the steps.

## How to use it on a platform

1. **Set `method="post"` and the address of your service in the `<form>`.** The sample uses `get` and returns to the same page, so that it works without a server. `get` writes what the user entered in the address of the page.
2. Replace the sample rows with your fields. `.form-page-row` holds one or two fields: side by side from 768px, one below the other on phones. Any field of the library can stand in it (Select, Textarea, Date Picker and others); load its CSS.
3. Each step is a page of its own. Write the state of each step (`is-complete`, `is-current` with `aria-current="step"`), and the same step in the Radial Stepper: `--radial-stepper-value`, `--radial-stepper-total` and the texts.
4. Put the address of the previous step in the link "رجوع" / "Back". Keep what the user entered on the server.
5. On the last step write "إرسال" / "Submit" in the main button, and leave out `.radial-stepper__next`.

## Errors

The server checks the data and returns the page with the field in this state:

```html
<div class="text-input text-input--label-semibold text-input--error">
  <label class="text-input__label" for="email"><span class="label__required" aria-hidden="true">*</span> البريد الإلكتروني</label>
  <div class="text-input__field"><div class="text-input__inner">
    <input class="text-input__input" type="email" id="email" name="email" autocomplete="email" required aria-required="true" aria-invalid="true" aria-describedby="email-help">
  </div></div>
  <p class="text-input__helper" id="email-help"><svg class="text-input__helper-icon" aria-hidden="true">…</svg>اكتب البريد بالصيغة name@example.com</p>
</div>
```

- Say what is wrong and how to correct it. The red colour alone is not enough.
- Move the focus to the first field with an error when the page opens.
- Before sending, the browser itself stops at the first empty required field and names it. Its message is in the language of the browser.

## Accessibility

- Each field has its `<label>`. The helper text, the prefix and the suffix are connected to the field with `aria-describedby`.
- The star is hidden from screen readers; `required` tells them the same.
- The form is named by the title of the page, and the list of steps is a named `nav`.
- The list and the Radial Stepper never show together: the hidden one is not read.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Breadcrumb | "رابط" / "Link" twice | The home page, then the title of the page |
| Steps on phones | Step 1 of 4, "اسم الخطوة التالية" | The step of the desktop frame, 2 of 3, with the name of the real next step: it is the same page |
| Previous step on phones | The guide (slide 8) asks to remind the user of it; the frame has none | Not shown, as in the frame. Radial Stepper has `.radial-stepper__previous` for it |
| Line after the current step | Green in Arabic, gray in English | Gray in both: the step is not finished |
| Name of the current step | Regular in Arabic, medium in English | Medium in both |
| Box of the steps on desktop | 386px high | 384px, the height of its content |
| English note of the required fields | "*Required information" | A space after the star, as in Arabic |
| Suffix on the Arabic phone frame | Bold | Regular, as in the other frames |
| Footer on phones | No legal links; two links repeated in Arabic; a short line under one title; the English entity name passes the margin | The shared footer, as listed in `about-entity.contract.md` |
| Between 430px and 1440px | No frames | The phone layout below 768px, the desktop layout from there. Below 1024px the box of the steps has less padding |

The Digital Stamp number is a sample. Replace it before use.

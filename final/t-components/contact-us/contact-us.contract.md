# Contact Us — Template Contract

```
contract_version: 1.0.0
template_id: contact-us
status: approved 2027-01-02
source: Figma, Contact Us Template (see reference.json)
```

## Purpose

A literal conversion of the official Contact Us template to HTML, built on the components
of `final/components` and `final/s-components`. The page holds a contact form, and beside it
a card with the contact channels, the social accounts and the emergency numbers. Names,
logos and texts are the samples of the Figma file.

## Files

| File | Role |
|---|---|
| `pages/contact-us.html`, `pages/contact-us-en.html` | The page in Arabic and English |
| `contact-us.css` | Layout of the template only (`contact-us-` classes). Every control keeps its component class |
| `contact-us.js` | Checks the attached file: format, size, and that it is not empty |
| `../_shared/` | Page frame of all templates: `template.css`, header and footer icons, classic scripts, and `copy.js` for the copy buttons |
| `reference.json` | The four Figma frames: desktop and mobile in each language |

The pages are generated: edit `scripts/build_contact_us.py`, then run it. The fields come from
`scripts/template_fields.py`, and the copy button from `copy_button()` of `scripts/template_frame.py`.

## How to use it on a platform

1. **Set `method="post"`, `enctype="multipart/form-data"` and the address of your service in the `<form>`.** The sample uses `get` and returns to the same page, so that it works without a server. `get` writes what the user entered in the address of the page, and does not send the file.
2. Replace the sample texts: the description under the title, and the button "طلب تصريح" / "Request permit". For a contact page "إرسال" / "Send" says more.
3. Write your own categories in the `<select>`. "استفسارات" and "شكاوى" are samples of ours; Figma shows the closed list only. Keep the first option as it is: it is the gray placeholder, and has no value.
4. Write the country codes that you accept. The sample holds the codes of the Gulf states. The first one is chosen.
5. Replace the phone number, the SMS number, the email, the fax and the place, in the text, in the `href` and in `data-copy`. Link the place to its map. The links of the sample go to `#main`.
6. **Check the emergency numbers before you publish.** The block is optional (Figma guide, slide 4): without it, delete the `<hr class="divider">` and the last `.contact-us-group`.
7. The limits of the file stand on `.file-upload`: `data-max-bytes`, and `accept` on the input. Write the same limits in the helper text. **The server must check the file again.**

## Errors

Before sending, the browser itself stops at the first empty required field, or at an email without
"@". Its message is in the language of the browser. A wrong file shows its message in the file row,
and stops the form. The server checks everything again, and returns the page with the field in this state:

```html
<div class="text-input text-input--label-semibold text-input--filled-darker text-input--error">
  <label class="text-input__label" for="email"><span class="label__required" aria-hidden="true">*</span> البريد الإلكتروني</label>
  <div class="text-input__field"><div class="text-input__inner">
    <input class="text-input__input" type="email" id="email" name="email" autocomplete="email" required aria-required="true" aria-invalid="true" aria-describedby="email-help">
  </div></div>
  <p class="text-input__helper" id="email-help"><svg class="text-input__helper-icon" aria-hidden="true">…</svg>اكتب البريد بالصيغة name@example.com</p>
</div>
```

- In the category and the message, write the text in the `.form-field-error` that is already there, and remove its `hidden`. Add `text-input--error` to the field and `aria-invalid="true"` to the control.
- Move the focus to the first field with an error when the page opens.
- After sending, tell the result with Notification Toast or Inline Alert (Figma guide, slide 6).

## Copy buttons

Each button copies the value before it. A tick replaces the icon for two seconds, and a screen
reader hears "تم النسخ" / "Copied". The buttons are hidden until `copy.js` runs. The values are
links: a phone number opens the call, an email opens the mail program. The fax is plain text,
because a browser cannot send one.

## Accessibility

- Each field has its `<label>`. The country code has a name of its own, "رمز الدولة" / "Country code".
- The star is hidden from screen readers; `required` tells them the same.
- The browser can fill the name, the email and the phone by itself (`autocomplete`).
- Numbers, the email and the phone field keep their left-to-right direction in Arabic.
- The form is named by the title of the page, and the card by its first title.
- The name of each copy button holds the value: "نسخ رقم الجوال: 9200343222".
- The message about the file is read when it appears, and is connected to the browse button.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Breadcrumb | "رابط" / "Link" twice | The home page, then the title of the page |
| Emergency numbers | Civil defence 988, police 999, ambulance 999 | 998, 999 and 997: the real numbers in Saudi Arabia |
| Arabic spelling | "الاسم الاول"، "الاسم الاخير"، "ادخل"، "البريد الالكتروني" | "الاسم الأول"، "الاسم الأخير"، "أدخل"، "البريد الإلكتروني" |
| English button | "Request premit" | "Request permit" |
| English email field | "Type your first name" | "Type your email" |
| Arabic phone frame | The phone before the email, and the helper text of the file in English | The order and the Arabic text of the desktop frame |
| End of the pale band behind the title | 22 or 23px under the text on desktop, 17 or 11px on phones | 23px on desktop, 16px on phones |
| Open list, chosen file, error, copied | Not drawn in the frames | The states of Select, File Upload and Button in the library |
| Footer on phones | No legal links; two links repeated in Arabic; a short line under one title; the English entity name passes the margin | The shared footer, as listed in `about-entity.contract.md` |
| Between 430px and 1440px | No frames | One column of fields below 768px, two from there. Below 1024px the card stands under the form |

The Digital Stamp number is a sample. Replace it before use.

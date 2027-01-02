# Feedback Section — Template Contract

```
contract_version: 1.0.0
template_id: feedback-section
status: approved 2027-01-02
source: Figma, Feedback Section Template (see reference.json)
```

## Purpose

A literal conversion of the official Feedback Section template to HTML. The template is the end of a
content page: the last-modified line, and under it the question "هل كانت هذه الصفحة مفيدة؟" /
"Was this page useful?". The answer opens a short form, and sending it shows a confirmation.

The section is the existing Page Feedback component, used as it is. The page around it is the sample
of the Figma file: the Contact Us page, shortened. For a contact page, use the Contact Us template.

## Files

| File | Role |
|---|---|
| `pages/feedback-section.html` | The question, as the visitor first sees it. The buttons, the form and the confirmation work here |
| `pages/feedback-section-yes.html`, `-no.html`, `-submitted.html` | The other three states, already open. Each page has an English copy with `-en` |
| `feedback-section.css` | The sample page only: short footer, title without breadcrumb, four fields on phones. The section needs nothing from it |
| `assets/dga-registered.png` | Registration badge of the sample footer, from the Figma file |
| `reference.json` | The four page frames and the sixteen section frames |

The pages are generated: edit `scripts/build_feedback_section.py`, then run it.

## How to use it on a platform

1. Copy `<div class="feedback-section" id="feedback">` between `</main>` and the footer of your page. In the English page the last-modified line has `t-updated--end`: it stands at the end edge there, and at the reading start in Arabic.
2. Load these files: `token.css`, `styles/base/global.css`, `styles/base/accessibility.css`, `assets/fonts/fonts.css`, the CSS of Button, Link, Radio, Text Input, Textarea and Checkbox (`checkbox-2.css`), `styles/composites/feedback.css`, `page-feedback.css`, `../_shared/template.css`, and the script `styles/composites/feedback.js`.
3. Write the name of the page in `data-feedback-id`, so that the server knows which page the answer is about.
4. Write your own percentage and count in both `.feedback-statistics`, or delete both. The numbers of the sample are not real.
5. Connect the section to your server, as below.

Show the section on pages that hold content (Figma guide, slide 1), not on a home page or a list of links.

## Connecting the section

Until it is connected, the section is a local preview: a line in the form says that nothing is sent, and
the confirmation says the same. Figma does not have this line. It disappears with the connection, and
the form is then as tall as in Figma. Load this after `feedback.js`:

```js
PlatformFeedback.setSubmitHandler(document.querySelector('.page-feedback'), async answer => {
  const response = await fetch('/api/feedback', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(answer),
  });
  return response.ok;
});
```

The answer holds `kind`, `subject` (the page), `useful` (true or false), `reasons` (positions in the list,
from 0), `gender` and `comment`. Return `true` only when the server has saved it. Anything else shows an
error message, and keeps what the visitor wrote. **The server must check the answer again.**

## Changing the questions

The reasons are for guidance, and each platform can change them (Figma guide, slide 1). Each reason is a
`<label class="feedback-reason" data-reason-group="yes">`, or `no`: change its text, or add and remove labels.
Keep the values of a group counting from 0. From Python, pass
`labels={'yes': (…), 'no': (…)}` to `render_feedback()`.

At least one reason is required. The gender and the comment are optional.

## Accessibility

- The section is a region named by its question. The reasons and the gender are groups with their own names.
- Opening the form moves the focus to the first reason. "إغلاق" / "Close" and the Escape key return it to the button.
- After sending, the focus moves to the confirmation, and a screen reader reads it.
- The change between the states takes 300ms, and stops with `prefers-reduced-motion`.
- Without JavaScript the two buttons are hidden, and a line explains why.

## Where the code differs from Figma

| Point | Figma | Here |
|---|---|---|
| Spelling | "انا"، "content is not accurate" | "أنا"، "Content is not accurate" |
| Comment box | A gray scroll bar drawn inside it | The scroll bar of the browser, when the text is long |
| English form on phones | 935px | 936px, from the title that wraps to two lines |
| Between 362px and 1440px | No frames of the section | The phone layout below 768px |
| Sample page: content | Arabic social icons of 24px; white comment box; spelling slips; emergency numbers 988 and 999 | The Contact Us template as approved. The Arabic page is therefore 8px taller |
| Sample page: pale band behind the title | Starts 40px under the header on desktop, and ends at another place in each frame | The band of the Contact Us template |
| Sample page: Arabic phone frame | The phone before the email | The order of the desktop frame |
| Sample page: footer on phones | No legal links; "تواصل معنا" above the social links; the English entity name passes the margin | The shared footer, as listed in `about-entity.contract.md` |

The frames have no Digital Stamp, no second header and no links in the footer, so the sample has none.
**Keep the ones of your own page:** the template replaces nothing outside the section.

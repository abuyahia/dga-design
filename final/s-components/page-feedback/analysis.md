# Component Analysis

- **Component name:** Page Feedback
- **Source:** Figma file `Service Page Template`, library sets `Feedback - Desktop` (1440px) and `Feedback - Mobile` (362px)

## States

| State | Desktop AR / EN | Height | Mobile AR / EN | Height AR / EN |
|---|---|---|---|---|
| Default | `714:5290` / `714:5289` | 88px | `722:4930` / `722:4926` | 156px / 156px |
| Opened-Yes | `714:5295` / `714:5291` | 440px | `722:4931` / `722:4927` | 916px / 935px |
| Opened-No | `714:5296` / `714:5292` | 440px | `722:4932` / `722:4928` | 916px / 935px |
| Submitted | `714:5294` / `714:5293` | 72px | `722:4933` / `722:4929` | 108px / 108px |

All 16 states are in the showcase and were measured against these frames.

## Values

- Section: white, 2px `#1b8354` top border inside the 24px padding, 80px side padding at 1440px, 16px on mobile.
- Question 16/24 Regular, 24px, then the answers: Large with a 16px gap on desktop, Medium on mobile with 8px (default) or 16px (open).
- Statistics 14/20 `#161616`. They hide while the form is open.
- Form rows: 32px apart. Reasons and comment are 640px each. Option rows are 24px high with a 16px gap; labels are 16/24 Medium `#1f2a37`.
- Gender: 32px rows, 24px circle, 12px to the label. No option is selected at first.
- State change: 300ms, ease-in.

## Intentional Deviations From Figma

- The gray scrollbar and resize corner in the textarea are not drawn. Textarea keeps the native ones.
- Spelling is corrected: «انا» to «أنا», "content is not accurate" to "Content is not accurate".
- Text widths differ by up to 2.3px, because Figma rounds each text box up to a full pixel.
- A leading space before some texts in Figma is not kept.
- The English mobile form is 1px taller, from the wrapped reasons title.
- In the English desktop frame the second link starts 5px further, from hand-typed spaces. Normal spacing is used.

## Built As Drawn

- The chosen answer keeps the default button colour. `aria-expanded` marks it for assistive technology; `aria-pressed` is not used because Button paints it as selected.
- «أفضّل ألا أقول» shows on mobile only.
- The Arabic mobile frame lists the gender options in the opposite order of the desktop and English frames. CSS `order` does this, so keyboard and screen reader order stays male, female, prefer not to say.
- On mobile the agreement sentence takes four lines, at the uneven positions of the frame.

## Not In Figma

Kept from the earlier component: sending, error messages, the local preview texts and widths between 362px and 1440px. At least one reason is required. The mobile layout starts below 768px.

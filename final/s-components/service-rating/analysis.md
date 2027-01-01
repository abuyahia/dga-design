# Component Analysis

- **Component name:** Service Rating
- **Source:** Figma file `Rating Section Template`, sets `1:7739` (desktop, 1440px) and `2:9154` (mobile, 362px)

## States

| State | Desktop AR / EN | Height | Mobile AR / EN | Height AR / EN |
|---|---|---|---|---|
| Default | `2:111` / `1:7740` | 88px | `2:9164` / `2:9155` | 176px / 176px |
| Open | `2:173` / `1:7758` | 336px | `2:9190` / `2:9173` | 652px / 680px |
| Submitted | `2:9134` / `1:7749` | 80px | `2:9215` / `2:9207` | 168px / 160px |

All 12 states are in the showcase and were measured against these frames.

## Values

- Section: white, 2px `#1b8354` top border inside the 24px padding, 80px side padding at 1440px, 16px on mobile.
- Default: text, 24px, stars (176×32, 4px gap), 8px, count 14/20 `#6c737f`; Large primary button.
- Open: 32px between rows. Rating column 382px, comment 600×124. The Arabic scale text is 16/24 `#161616`; the English one is 14/20 `#6c737f`.
- Submitted: check icon 24px, then 24px to the text on desktop and 8px on mobile. On mobile the stars are 24px below the Arabic text and 16px below the English one.
- Star hover: a 46px `#f3f4f6` circle behind a star that is not selected.
- State change: 300ms, ease-in.

## Intentional Deviations From Figma

- The gray scrollbar and resize corner in the textarea are not drawn. Textarea keeps the native ones.
- Spelling is corrected: «هده» to «هذه», «اغلاق» to «إغلاق», «اخبرنا» to «أخبرنا».
- Text widths differ by up to 2.3px, because Figma rounds each text box up to a full pixel.
- A leading space before some texts in Figma is not kept.
- The English mobile frame has its two links in the wrong order. They follow the sentence here, at the same positions.
- In the English desktop frame the second link starts 5px further, from hand-typed spaces. Normal spacing is used.
- No star is selected when the form opens. The frame shows one selected star as an example.

## Not In Figma

Kept from the earlier component: sending, error messages, the section without statistics, the local preview texts and widths between 362px and 1440px. The mobile layout starts below 768px.

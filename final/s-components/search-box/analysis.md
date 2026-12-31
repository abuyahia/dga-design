# Component Analysis

- **Manifest path:** `final/s-components/search-box/manifest.json`
- **Component name:** Search Box

## Source

Figma sets `Search Box` (144 variants, 72 of them RTL) and `Trailing Icon` (2 variants), read through the Figma API. The manifest holds the 72 LTR variants; in it `_` means "layer is present". RTL geometry was compared for Default, Pressed and Focused (Large, Filled) and is a mirror; the other RTL variants were checked on the picture of the set.

## Detected Anatomy

Label (Label component), field with search icon, text, clear icon, divider (Divider component) and voice icon, then helper text with a 16px icon. `Trailing Icon` with Open=True adds a tooltip with a 12×6 beak: the same values as the Tooltip component with a title only.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Style | Default, Filled darker, Filled lighter | `.search-box--filled-darker`, `.search-box--filled-lighter` |
| Size | Large 48px, Medium 40px | default, `.search-box--md` |
| State | Default, Hovered, Pressed, Focused, Read-only, Disabled | pseudo-classes and native attributes |
| Filled | False, True | `:placeholder-shown` |
| Open (Trailing Icon) | False, True | Tooltip component with `data-placement="bottom"` |
| RTL | False, True | Discarded: a mirror, handled by logical properties |

## State values

| State | Border | Background: default / darker / lighter | Text | Other |
|---|---|---|---|---|
| Default | `#9da4ae`; filled styles none | `#ffffff` / `#f3f4f6` / `#fcfcfd` | `#161616` | — |
| Hovered | `#384250`; filled styles `#9da4ae` | as default | `#161616` | — |
| Pressed | `#9da4ae` | `#f3f4f6` for all | `#384250` | underline 112×2 `#0d121c`, centred |
| Focused | `#9da4ae` | `#ffffff` / `#ffffff` / `#fcfcfd` | `#384250` | full underline `#000000`, shadow, clear button |
| Read-only | `#d2d6db` | none | `#161616` | — |
| Disabled | `#d2d6db` | none | `#9da4ae` | icon and helper text `#9da4ae` |

## Implementation Decisions

- Text Input is not used as a base. Heights, padding, text sizes and the pressed underline differ.
- The filled underline in Figma is 112px of 320px. It is built as 35% of the width.
- The clear button shows only while the field has focus and text, as in Figma.
- Figma draws a 28px frame around the voice icon. It is used as the pointer target of both buttons.
- The tooltip is the shared Tooltip component. Its two shadow layers are listed in the other order than in `Trailing Icon`; both have the same colour, so the result is the same.

## Intentional Deviations From Figma

- The focused field shows no ring, as in Figma. Only a read-only field shows the shared 2px ring, because it has no underline. Both buttons use the ring too; Figma has no focused icon button.
- The shadow is on the field. In Figma it is an effect of the whole component frame.
- The tooltip is centred under the voice icon, as in Figma. When that would leave the window, the Tooltip component moves it 8px inside the edge, or above the field when there is no room below.
- The voice button is disabled when the field is read-only or disabled. Its look does not change.
- Transitions are added; Figma has no motion data. They stop under `prefers-reduced-motion`.

## Known Issues In Figma

- Text size is 14/20 in Large and 16/24 in Medium, the reverse of the other form fields. Built as drawn.
- The voice icon and the label stay `#161616` when disabled. Built as drawn.
- Default, Filled=True, Medium, Filled darker is 48px high instead of 40px. Not followed.
- Default, Filled=True, Medium, Default uses `#384250` text; every other Default variant uses `#161616`. Not followed.
- The focused underline is an unbound `#000000`; the pressed one uses the variable `#0d121c`. Both kept.
- Focused, Filled=True, Large, Filled darker has the divider directly in the row instead of in a group. Same positions.

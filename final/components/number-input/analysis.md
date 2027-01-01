# Component Analysis

- **Manifest path:** `final/components/number-input/manifest.json`
- **Component name:** Number Input

## Source

Figma sets `Number Input` (288 variants, 144 of them RTL) and `Input Prefix-Suffix` (48 variants), read through the Figma API. The manifest holds the 144 LTR variants; in it `_` means "layer is present". RTL geometry was compared for Default, Pressed and Focused (Large, Filled) and is a mirror; the other RTL variants were checked on the picture of the set. The hidden helper text was read separately.

## Detected Anatomy

Label (Label component), field with a plus button, value and minus button, optional helper text. The helper text is hidden in every variant and has no icon.

## Detected Axes

| Axis | Values | CSS |
|---|---|---|
| Style | Default, Filled darker, Filled lighter | modifiers |
| Size | Large 40px, Medium 32px | default, `.number-input--md` |
| State | Default, Hovered, Pressed, Focused, Read-only, Disabled | pseudo-classes and native attributes |
| Error | False, True | `aria-invalid="true"` |
| Filled | False, True | value or placeholder |
| Type, State, Style of the buttons | Plus, Minus; Solid, Subtle | `data-number-step`; Subtle belongs to Filled lighter |
| RTL | False, True | Discarded: a mirror, handled by logical properties |

## State values

| State | Border | Error border | Background: default / darker / lighter | Text |
|---|---|---|---|---|
| Default | `#9da4ae`; filled styles none | `#b42318` | `#ffffff` / `#f3f4f6` / `#fcfcfd` | `#161616` |
| Hovered | `#384250`; filled styles `#9da4ae` | `#b42318` | as default | `#161616` |
| Pressed | `#9da4ae`; Filled lighter `#d2d6db` | same as without error | `#f3f4f6` for all | `#384250`, underline 25×2 centred |
| Focused | `#9da4ae` | `#b42318` | `#ffffff` / `#ffffff` / `#fcfcfd` | `#384250`, full underline, shadow |
| Read-only | `#d2d6db` | same | none | `#161616` |
| Disabled | `#d2d6db` | same | none | `#9da4ae`, label too |

| Button | Default | Hovered | Pressed | Focused | Disabled |
|---|---|---|---|---|---|
| Solid | `#f3f4f6` | `#f3f4f6` | `#e5e7eb` | 4px `#161616` inside | `#e5e7eb`, icon `#9da4ae` |
| Subtle | none | `#f3f4f6` | `#e5e7eb` | 4px `#161616` inside | none, icon `#9da4ae` |

## Implementation Decisions

- The border is a layer over the buttons, because Figma draws it on top of them.
- The pressed underline is 25px of 183px. It is built as 13.66% of the width.
- A button at a limit uses the Disabled look of `Input Prefix-Suffix`. In a read-only field the buttons are disabled but keep the normal look, as in Figma.
- The input itself is `direction: ltr`, only to keep the minus sign in front of the number in Arabic pages. Its alignment follows the page.

## Intentional Deviations From Figma

- The field grows when the value is longer than five digits. Figma has a fixed 183px width that would clip it.
- The focused field shows no ring, as in Figma. Only a read-only field shows the shared 2px ring, because it has no underline.
- The shadow is on the field. In Figma it is an effect of the whole component frame.
- The Selected state of `Input Prefix-Suffix` (`#384250` with a white icon) is not built: a step button is never selected.
- Transitions are added; Figma has no motion data. They stop under `prefers-reduced-motion`.

## Known Issues In Figma

- `Input Prefix-Suffix` Medium is 44px wide with a 20px icon, but every Medium Number Input uses 56px and 24px. The Number Input values are used.
- Disabled, Large, Filled darker keeps `#f3f4f6` buttons and a dark plus icon; the picture shows gray icons. Built like the other disabled variants: `#e5e7eb` and `#9da4ae`.
- Default, Filled=True, Large, Default uses `#384250` text; every other Default variant uses `#161616`. Not followed.
- Read-only, Filled=False, Error=True, Medium, Default uses `#384250` for the placeholder instead of `#6c737f`. Not followed.
- Some Pressed and Focused variants repeat the border on the buttons. The result looks the same.
- In the Pressed state the error border disappears and only the underline stays red. Built as drawn.

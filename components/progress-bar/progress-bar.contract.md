# Progress Bar — Contract

Shows how much of a process is done, as a bar or as a ring. If the amount is not known, use Loading. For the steps of a form or journey, use Progress Indicator (all steps) or Radial Stepper (a summary).

## HTML: linear

| Element | Role |
|---|---|
| `.progress-bar` | Column with label, bar and helper; carries `--progress-bar-value` (0 to 100) |
| `.label` / `.label.label--large` | Label component: medium for Small, large for Medium and Large |
| `.progress-bar__track` | `role="progressbar"` with `aria-valuemin`, `aria-valuemax`, `aria-valuenow` |
| `.progress-bar__fill` | The done part |
| `.progress-bar__value` | Percentage text, Large only |
| `.progress-bar__helper` | Icon and text, linked with `aria-describedby` |

## HTML: circular

| Element | Role |
|---|---|
| `.progress-circle` | Square with `role="progressbar"`, `aria-label` and `--progress-bar-value` |
| `.progress-circle__ring` | Decorative `svg` with two empty circles: `__track`, then `__arc` |
| `.progress-circle__value`, `__label` | Percentage and short text; 64 and 80 have no label text |
| `.progress-circle__icon--success`, `--error` | Replaces the percentage in that state |

## Modifiers

| Class | Use |
|---|---|
| `.progress-bar--sm`, (medium), `--lg` | Bar height 4, 8, 16px |
| `.progress-circle--xs`, `--sm`, (medium), `--lg`, `--xl` | 64, 80, 120, 160, 200px |
| `--neutral` | Dark colour instead of green |
| `--success`, `--error` | The whole bar or ring takes the state colour, whatever the value |

The bar fills its container. Figma draws it 320px wide.

## Accessibility

- `role="progressbar"` needs a name: `aria-labelledby` to the label, or `aria-label`.
- `aria-valuenow` and `--progress-bar-value` must say the same. The script keeps them equal.
- In success and error, add `aria-valuetext`, for example "0%, Error". Colour is not the only sign: the icon and the helper text change too.
- Give the helper `role="status"` when its text changes, so the result is announced. Do not write every percentage into it.
- The content of a `progressbar` is not read out, so repeat the label of a ring in `aria-label`.

## RTL

The bar grows from the reading start and follows `dir` on a parent. The ring grows from the right over the top in both directions, as its Figma layer does.

## JavaScript

Optional. Elements with `data-progress-bar` are mounted on load.

```js
const bar = PlatformProgressBar.mount(element);
bar.set({ value: 60, helper: '1 minute left' });
bar.set({ value: 100, state: 'success', helper: 'File uploaded' }); // 'error', or null for normal progress
```

`set` also takes `valueText` for `aria-valuetext`. It returns and dispatches `{ value, percent, state }` in the bubbling event `progress-bar:change`. For state changes, put all three helper icons in the markup; CSS shows the right one.

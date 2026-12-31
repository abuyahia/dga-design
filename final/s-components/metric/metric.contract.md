# Metric — Contract

Shows one key number, how much it changed, and optionally its trend. For several series, axes or exact values use Charts.

## HTML

| Element | Role |
|---|---|
| `.metric` | Card, usually an `article`; up to 360px wide |
| `.metric__header` | `.metric__icon` (decorative), `.metric__label` and a menu button |
| `.metric__label` | The name of the number. Use the heading level that fits the page |
| `.metric__body` | `.metric__content` and the chart |
| `.metric__value` | The number |
| `.metric__info` | `.metric__change` and `.metric__note` (what it is compared with) |
| `.metric__chart` | Inline SVG |
| `.metric__actions` | `hr.divider.metric__divider`, a settings button and one text button |

Every part except the label and the value can be left out. Buttons come from `final/components/button`, the line from `final/components/divider`.

## Modifiers

| Class | Use |
|---|---|
| `.metric--large` | Value and change on one row, wide chart below |
| `.metric__change--negative`, `.metric__chart--negative` | Red instead of green |
| `.metric__change--trade` | Second arrow style (Figma Type 02) |
| `.metric__change-icon--down` | Turns the plain arrow down |

## Trend

The colour is never the only sign. The arrow follows the real direction of the number, and an `sr-only` word before it says "Up" or "Down" in the page language. Red means bad, green means good: a number that rises but is bad news uses the up arrow with `--negative`.

## Chart from real data

The template paths are samples. Build your own from an array of values:

```text
W = 128 for the small chart, 328 for the large one; H = 64
x(i) = i / (count - 1) * W
y(v) = H - (v - min) / (max - min) * H      (all values equal: y = H / 2)
line = "M" x0 " " y0, then "L" x " " y for every next point
area = line + "V64H0Z"
```

Put `line` in `.metric__line` and `area` in `.metric__area`. Put the two marker circles at `x(i)`, `y(v)` of the point to stress, or leave them out. Give the `linearGradient` its own `id` on the page and use it in the `fill` of the area. With fewer than two values, leave the chart out.

Layers charts have an area with the gradient and a `.metric__layer` with a flat colour, and no line.

## Accessibility

- A chart with meaning: `role="img"` and an `aria-label` that says what it shows ("Views in the last 24 hours, rising from 10 to 50").
- A chart that only repeats the text: `aria-hidden="true"`.
- The labels of the icon buttons name the metric, because a page can hold many metrics.
- `sr-only` comes from `styles/base/accessibility.css`.

## RTL

Label, value and actions follow `dir`. The chart always runs from left to right and the arrow stays left of the number, as in Figma.

## JavaScript

None.

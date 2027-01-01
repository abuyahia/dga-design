# Radial Stepper — Contract

A small summary of a journey: a ring with "1 of 4", and beside it the current step, its description and the step before or after. It is for reading only.

| Use | Component |
|---|---|
| All steps, one by one | Progress Indicator (it shows its own ring summary on mobile) |
| Only the current step, in little space | Radial Stepper |
| A percentage of work done | Progress Bar |

## HTML

| Element | Role |
|---|---|
| `.radial-stepper` | `role="group"` with `aria-label`; carries `--radial-stepper-value` and `--radial-stepper-total` |
| `.radial-stepper__circle` | Box of the ring |
| `.radial-stepper__ring` | Decorative `svg` with two empty circles: `__track`, then `__arc` |
| `.radial-stepper__count` | Text in the ring, for example "1 of 4" |
| `.radial-stepper__text` | Optional. Any of `__previous`, `__name`, `__description`, `__next`, in this order |

Without `.radial-stepper__text` it is the Circular Stepper of Figma.

## Modifiers

| Class | Use |
|---|---|
| `.radial-stepper--xs`, `--sm`, (none), `--lg`, `--xl` | Ring of 40, 48, 64, 80, 120px |
| `.radial-stepper--neutral` | Dark arc instead of green |
| `.radial-stepper--on-color` | On a coloured surface |

## Changing the step

Set the new number in `--radial-stepper-value` and in the texts. There can be any number of steps; `--radial-stepper-total` is not limited to four.

## Accessibility

- The count and the texts are real text, so the arc is decorative.
- To hide the count, give its text `.sr-only` instead of removing it.
- After moving to a new step, move the focus to the heading of that step. The stepper does not announce changes itself.
- The count is 8.75px in `--xs` and 10.5px in `--sm`, as in Figma. Prefer 64px or more where there is room.

## RTL

The ring is mirrored: the arc starts at 12 o'clock and runs to the left in LTR and to the right in RTL, as in Figma. This follows `dir` on a parent.

## JavaScript

None.

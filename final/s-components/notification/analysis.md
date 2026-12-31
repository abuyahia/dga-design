# Component Analysis

- **Manifest path:** `final/s-components/notification/manifest.json`
- **Component name:** Notification

## Source

Figma set `Notification` (10 variants: 5 styles, LTR and RTL), read through the Figma API. The manifest holds the LTR variants; the RTL variants were read and compared.

## Detected Anatomy

Icon 24, lead text, message, actions (Link and Button, both hidden by default), close button (`Button-Close`, medium, 32px) and a 2px line at the bottom.

## Difference from the existing components

`notification-toast` is a floating white card with a shadow; `inline-alert` is a card with a start bar for one part of the page. This one is a full-width coloured strip in the page flow. The three share no structure, so it is a component of its own.

## Values

| Part | Value |
|---|---|
| Box | 1280×56, padding 8/24, radius 2, content clipped |
| Content | 40 high, a further 24 at both ends, gap 8, wraps with 8 between rows |
| Texts | 16/24, lead text Bold, message Regular |
| Close button | 12 from the top, 16 from the end |

| Style | Background | Text and icon | Bottom line |
|---|---|---|---|
| Critical | `#fef3f2` | `#b42318` | `#d92d20`, 70% |
| Warning | `#fffaeb` | `#b54708` | `#dc6803`, 60% |
| Success | `#ecfdf3` | `#067647` | `#079455`, 60% |
| Info | `#eff8ff` | `#175cd3` | `#1570ef`, 60% |
| Neutral | `#f9fafb` | `#384250` | `#161616`, 60% |

| Property | CSS |
|---|---|
| Lead Text, Icon, Dismissible, Link, Button | Leave the element out |
| RTL | Logical properties |

## Figma oddities and the rule chosen

- **Info in RTL** uses the "!" icon in a circle; Info in LTR uses "i". Built with "i" in both.
- **Bottom line** has 70% opacity in Critical and 60% in the others, in both directions. Kept as drawn.
- The empty actions frame keeps its width when link and button are hidden. In CSS the message takes that space.
- Title alignment is "start" in Critical and "centre" in the others. The result is the same, because the text fills the row.

## Implementation Decisions

- The strip fills its container; 1280 is the page width in Figma.
- Figma has no small-screen variant. The content row is set to wrap in Figma, and this is used: the message moves to its own line when less than 256px is left beside the lead text. The paddings do not change.
- The height is a minimum, so longer messages can take more lines.

## Intentional Deviations From Figma

- None in the drawn variants.

## Not defined in Figma

- The behaviour of the close button, the live region roles and the way the focus returns.

# Foundations — Reference Contract

```
contract_version: 1.0.0
reference_id: foundations
status: approved 2027-01-02
source: Figma, Foundations - Platforms Code (see reference.json)
```

## Purpose

Shows the design values of Platforms Code as this project holds them: colours, type, shadows,
blur, spacing, widths, radius and grids. It is a reference for the people who build pages, not a
page template: nothing here goes into a site.

`token.css` stays the only source of the values. The pages read it, and every sample is painted
with the token it names.

## Pages

Each page is there in Arabic and in English (`-en`).

| Page | Shows |
|---|---|
| `pages/colors.html` | The eight palettes, gradients, text colours with their contrast, transparent white |
| `pages/typography.html` | The typeface, its weights, and the display and text sizes |
| `pages/effects.html` | The seven shadows with their layers, and the four background blurs |
| `pages/spacing.html` | Spacing, widths, containers, radius and the grids of the three devices |

The paragraphs are the official ones of design.dga.gov.sa (`texts.json`), with small spelling
slips corrected.

## Files

| File | Role |
|---|---|
| `official-values.json` | A copy of the variables and styles of the Figma file, with every mode. Not edited by hand |
| `accepted-differences.json` | Where `token.css` differs from Figma, our value and the reason. `open` waits for a decision, `kept` is decided |
| `foundations.css` | Layout of these pages only. A site does not load it |
| `scripts/build_foundations.py` | Generates the pages from `token.css` and `texts.json` |
| `scripts/check_foundations.py` | Compares `token.css` with the official values |

## The check

```
python3 scripts/check_foundations.py
```

It fails when a token differs from Figma without a reason in `accepted-differences.json`, when an
accepted value changes, and when an accepted difference is no longer there. The unit tests run it too.

It does not compare the theme colours by role, the spacing of single components, or the tablet and
mobile values: `token.css` has no single token for them. The check prints how many there are.

## After a change

- **`token.css` changed:** run the builder, then the check.
- **The Figma file changed:** export its variables and styles again to `official-values.json` in the
  same shape, set `source.exported`, then run the check. It lists what moved.

## Open points

| Point | Today |
|---|---|
| `--spacing-sm` to `--spacing-11xl` | One step larger than the same names in Figma. Use the numbered names (`--space-12`) |
| `--black` | `#000000`; the base black of Platforms Code is `#161616`, held by `--color-text-strong` |
| Transparent black, green and status colours | In Figma, not in `token.css`: no component needs them yet |
| Text 2xs (10px) | In Figma, without a shared token here |
| Dark theme | In Figma and on design.dga.gov.sa, not in this project |
| Tablet and mobile values of type and spacing | In Figma, not in this project |

Decided: `--shadow-sm` follows the written table of the Figma file and the official site (6% and
10%), not the Figma style (5% and 5%). The tablet grid has 8 columns as the official site says; the
Figma drawing has 6.

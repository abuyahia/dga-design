# Carousel — Contract

Shows one slide at a time from a row of slides. For content that everyone must see, use a normal grid.

## HTML

| Element | Role |
|---|---|
| `section.carousel[data-carousel]` | Region with `aria-label` and `aria-roledescription` |
| `.carousel__stage` | Holds the row and the arrows |
| `.carousel__track` | The scrolling row: `role="group"`, `aria-label`, `tabindex="0"` |
| `.carousel__slide` | `role="group"`, `aria-roledescription`, `aria-label="1 of 4"`; any content |
| `.carousel__arrow--previous`, `--next` | Buttons with `aria-label`, `hidden` in the markup, before and after the row |
| `.carousel__controls` | Empty `role="group"` with `aria-label`; `carousel.js` fills it with dots |

To show several cards at once, put them together in one slide.

## Modifiers

| Class | Use |
|---|---|
| none | Slides with dots |
| `.carousel--arrows` | Arrows beside the slides |
| `.carousel--dots-only` | Only dots, for a row that stands elsewhere: `data-track` is the id of that row |
| `.carousel--peek` | Fixed 320px cards (`--carousel-peek-width`) in a full-width row: one in the middle, the others cut at both edges. Use more cards than fit in the row, so both edges stay filled |
| `.carousel__controls--lg`, `--sm` | 16 or 8px dots; default 12px |
| `.carousel__arrow--subtle` | Arrow without a fill |
| `.carousel__arrow--md`, `--sm` | 40 or 32px arrow; default 48px |

| Attribute | Use |
|---|---|
| `data-dot-label` | Name of a dot, such as `Go to slide {n}` |
| `data-stops` | With `--peek`: number of dots, spread over the row. Default: one per slide |
| `data-status-label` | Announcement after a change, such as `Slide {n} of {total}` |

Write both in the language of the page.

## Accessibility

- Dots and arrows are buttons. The current dot has `aria-current="true"`, and the new position is announced.
- With focus on the row or on a dot, the arrow keys, Home and End change the slide.
- At the first and last slide the arrow without a target is `aria-disabled`.
- There is no autoplay, and with reduced motion the row jumps instead of gliding.
- Prefer `.carousel__controls--lg` when dots are the only control: it reaches the 24px target size.

## RTL

The first slide stands at the reading start, the arrow icons are mirrored and the arrow keys follow the reading direction. This needs only `dir="rtl"` on a parent.

## JavaScript

`carousel.js` starts on every `[data-carousel]`. `PlatformCarousel.mount(element)` starts one that is added later and returns `{go(index), index}`. The event `carousel:change` bubbles from the root with `{index, slide}`. With one slide the controls stay hidden. Without JavaScript the row is swiped or scrolled.

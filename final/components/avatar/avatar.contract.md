# Avatar Contract

## Component Type

Primitive

---

## Dependencies

None.

---

## Anatomy

```
.avatar                     — Root container (surface + shape + size)
  ├── .avatar__icon         — Icon slot (icon type only)
  │     └── <svg data-icon="user" data-icon-type="stroke-rounded" viewBox="0 0 24 24" fill="none"><path d="M11.9998 1.25C9.10026 1.25 6.74976 3.6005 6.74976 6.5C6.74976 9.39949 9.10026 11.75 11.9998 11.75C14.8993 11.75 17.2498 9.39949 17.2498 6.5C17.2498 3.6005 14.8993 1.25 11.9998 1.25ZM8.24976 6.5C8.24976 4.42893 9.92869 2.75 11.9998 2.75C14.0708 2.75 15.7498 4.42893 15.7498 6.5C15.7498 8.57107 14.0708 10.25 11.9998 10.25C9.92869 10.25 8.24976 8.57107 8.24976 6.5Z" fill-rule="evenodd" clip-rule="evenodd" fill="currentColor"/><path d="M18.2286 15.0792C18.066 14.9874 17.9224 14.9064 17.8061 14.8372C14.252 12.7209 9.74785 12.7209 6.1938 14.8372C6.07748 14.9064 5.93381 14.9875 5.77114 15.0793C5.05833 15.4814 3.98082 16.0893 3.24265 16.8118C2.78098 17.2637 2.34233 17.8592 2.26258 18.5888C2.17778 19.3646 2.51624 20.0927 3.19526 20.7396C4.36671 21.8556 5.77249 22.75 7.5908 22.75H16.4091C18.2274 22.75 19.6332 21.8556 20.8046 20.7396C21.4836 20.0927 21.8221 19.3646 21.7373 18.5888C21.6575 17.8592 21.2189 17.2637 20.7572 16.8118C20.019 16.0893 18.9414 15.4813 18.2286 15.0792ZM6.96122 16.126C10.0424 14.2913 13.9575 14.2913 17.0386 16.126C17.2065 16.226 17.3905 16.3303 17.5832 16.4397C18.2958 16.8439 19.1279 17.316 19.708 17.8838C20.0681 18.2363 20.2216 18.5271 20.2462 18.7517C20.2657 18.9301 20.2206 19.2242 19.7699 19.6535C18.7341 20.6404 17.6815 21.25 16.4091 21.25H7.5908C6.31835 21.25 5.26578 20.6404 4.22993 19.6535C3.7793 19.2242 3.7342 18.9301 3.7537 18.7517C3.77826 18.5271 3.93177 18.2363 4.2919 17.8838C4.87199 17.316 5.70401 16.844 6.41662 16.4397C6.60928 16.3304 6.79335 16.226 6.96122 16.126Z" fill-rule="evenodd" clip-rule="evenodd" fill="currentColor"/></svg>
  </span>
</div>
```

### Initials type

```html
<div class="avatar avatar--40" role="img" aria-label="Sara Mohammed">
  <span class="avatar__initials" aria-hidden="true">SM</span>
</div>
```

### Image type

```html
<div class="avatar avatar--48 avatar--image">
  <img class="avatar__image" src="/path/to/photo.jpg" alt="Nasser Al-Otaibi" />
</div>
```

### Square shape

```html
<div class="avatar avatar--40 avatar--square" role="img" aria-label="Khalid Ibrahim">
  <span class="avatar__initials" aria-hidden="true">KI</span>
</div>
```

### Avatar Group — Stacked

```html
<div class="avatar-group avatar-group--stacked" role="group" aria-label="5 team members and 99 more">
  <div class="avatar avatar--32 avatar--image">
    <img class="avatar__image" src="/users/1.jpg" alt="User 1" />
  </div>
  <div class="avatar avatar--32 avatar--image">
    <img class="avatar__image" src="/users/2.jpg" alt="User 2" />
  </div>
  <div class="avatar avatar--32 avatar--overflow" aria-hidden="true">
    <span class="avatar__initials">+99</span>
  </div>
</div>
```

### Avatar Group — Flat

```html
<div class="avatar-group avatar-group--flat" role="group" aria-label="3 team members">
  <div class="avatar avatar--32 avatar--image">
    <img class="avatar__image" src="/users/1.jpg" alt="User 1" />
  </div>
  <div class="avatar avatar--32 avatar--image">
    <img class="avatar__image" src="/users/2.jpg" alt="User 2" />
  </div>
  <div class="avatar avatar--32 avatar--image">
    <img class="avatar__image" src="/users/3.jpg" alt="User 3" />
  </div>
</div>
```

---

## Accessibility Contract

| Requirement | Rule |
|---|---|
| Root `role="img"` | Required on Icon and Initials types when conveying identity |
| `aria-label` on root | Required — must contain the person's name |
| `aria-hidden` on `.avatar__icon` | Required — icon is decorative |
| `aria-hidden` on `.avatar__initials` | Required — label is on root |
| `alt` on `<img>` | Required — must be person's name (replaces `role`/`aria-label` on root) |
| `.avatar--overflow` | Must be `aria-hidden="true"` |
| `.avatar-group` | Must have `role="group"` and descriptive `aria-label` |

---

## Token Contract

The component currently uses Figma-exported token names as fallback references. Component-level tokens are pending definition.

### Pending tokens (to be added to token.css)

| Token | Proposed value |
|---|---|
| `--avatar-bg-default` | `var(--Button-button-background-neutral-default, #F3F4F6)` |
| `--avatar-border-color` | `var(--Border-border-white, #FFF)` |
| `--avatar-text-color` | `var(--Text-text-default, #161616)` |
| `--avatar-bg-image` | `var(--Background-background-white, #FFF)` |
| `--avatar-radius-circle` | `var(--radius-round, 9999px)` |
| `--avatar-radius-square-sm` | `var(--radius-4, 4px)` |
| `--avatar-radius-square-lg` | `var(--radius-8, 8px)` |
| `--avatar-group-gap` | `var(--Global-spacing-xs, 4px)` |

---

## Size Contract

| Size | Dimensions | Border | Icon slot | Font scale             | Font weight |
|------|-----------|--------|-----------|------------------------|-------------|
| 24px | 24×24     | 2px    | 16×16     | text-2xs (10px)        | 700         |
| 32px | 32×32     | 2px    | 24×24     | text-xs (12px)         | 600         |
| 40px | 40×40     | 2px    | 32×32     | text-sm (14px)         | 600         |
| 48px | 48×48     | 2px    | 32×32     | text-md (16px)         | 500         |
| 64px | 64×64     | 2px    | 40×40     | text-xl (20px)         | 500         |
| 80px | 80×80     | 2px    | 56×56     | display-sm (30px)      | 500         |
| 120px | 120×120  | 4px    | 80×80     | display-md (36px)      | 500         |

> Square shape at 120px uses `border-radius: 8px`. All other square sizes use `border-radius: 4px`.

---

## Constraints

- Initials should be 1–2 characters maximum.
- Overflow counter text should follow "+N" pattern (e.g. "+5", "+99").
- Do not apply `.avatar--image` without a valid `<img>` inside.
- Avatar does not define its own focus ring — focus belongs to the interactive wrapper if avatar is used inside a link or button.
- Do not nest `.avatar-group` inside another `.avatar-group`.

---

## Assembly Notes

Avatar is a leaf primitive and participates in:

- `avatar-group` — layout grouping of multiple avatars
- `card` — profile cards, content cards (future)
- `comment` — author attribution (future)
- `list-item` — user lists (future)

Avatar boundaries must remain independent. Parent assemblies must not override `.avatar` internal styles.

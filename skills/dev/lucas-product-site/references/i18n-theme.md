# Internationalization and theme

## Language

- Chinese is the default at `/`, English at `/en/`; both languages share the same page structure and read fields from the same `product.json`.
- `src/i18n/ui.ts` holds interface strings only (navigation, buttons, headings); product facts live in the data files.
- Maintain the `{ zh, en }` fields in the data as pairs; when a translation is missing, show a fallback and record it in `docs/data-sources.md` — never treat an unconfirmed translation as official fact.
- Format dates and numbers per language: Chinese follows the year-month-day order with a CJK unit character after each part, English uses `MMM D, YYYY`; never let the two languages share a single format.
- Emit hreflang and x-default in the head of every page.

## Theme

- Colors, fonts, spacing, radius, and shadows live together in `src/styles/tokens.css`.
- `:root` is light and `:root[data-theme='dark']` overrides for dark; the system preference applies only while the user has not chosen manually.
- Store the user's choice in `localStorage` and set `data-theme` at the same time; a manual choice outranks the system.
- Inline a small script inside `<head>` that sets `data-theme` first, to avoid the light-then-dark FOUC.
- For screenshots, `?theme=light|dark` overrides local storage so captures are reproducible.

## Accessibility

- The theme button states the current state and the state it switches to, not just an icon.
- The language switch keeps the current page path, swapping `/` and `/en/`, so users are not dropped back to the homepage.
- Check theme contrast for body text and muted text; dark mode is not a simple color inversion.
- Respect `prefers-reduced-motion`; reduce animation rather than relying entirely on motion to convey information.

## Common pitfalls

- Hard-coding colors inside components, which breaks theme switching.
- Switching the theme only on `body` while head meta/OG tags fall out of sync.
- English pages keeping Chinese punctuation and date formats.
- Wrapping the whole page in client-side rendering, so crawlers get no above-the-fold text.

# UI component research

Goal: choose components that fit the product's data, are reliably maintained, and drop into dark/light themes and Chinese/English — not to pile on a trendy library.

## Known official guidance (since 2025)

- Astro has deprecated the `@astrojs/tailwind` integration and recommends Tailwind v4 + the `@tailwindcss/vite` plugin (sources: docs.astro.build/en/guides/integrations-guide/tailwind, github.com/withastro/astro CHANGELOG 6.0.0). When generating a project, use the v4 path and do not introduce the deprecated integration.

## Research steps

1. Start from the data shapes: what do metric cards, tables, filters, charts, galleries, FAQ, and code previews each need?
2. Search 3-5 candidates, preferring official docs, GitHub README/CHANGELOG, and accessibility notes; technical blogs are supplementary only.
3. Check recent commits/releases, issue responsiveness, version stability, license, SSR/static-output compatibility, and keyboard and screen-reader support.
4. Measure bundle impact: can it be imported on demand, can it be server-rendered, does it force whole-site hydration?
5. Write conclusions into `docs/ui-decisions.md` with source links and access dates.

## Decision matrix

| Dimension | Questions to ask |
|-----------|------------------|
| Maintenance | How long since the last release? Are issues answered? Is the version stable? |
| Accessibility | Are keyboard, focus, ARIA, and screen reader documented or tested? |
| Bundle size | Is it tree-shakeable? Does it force whole-site React hydration? |
| Theme | Does it support CSS variables or attribute selectors for dark/light switching? |
| i18n | Can strings be overridden? Are date and number formats localizable? |
| License | Does the license permit the project's use? Is attribution required? |
| Integration | Does it conflict with Astro static output or the Tailwind tokens? |

## Default strategy

- Structurally simple Hero, cards, tables, FAQ: native Astro + Tailwind, avoiding a runtime.
- Charts / complex tables / carousels: prefer a lightweight component that can SSR or load only in the viewport; when introducing a React island, use `client:visible` or `client:idle`.
- Do not bring in a site-wide component library just to "look modern"; unify styles through tokens and unify components through a small set of reusable Astro components.

## Record template

See `assets/ui-decision-template.md`. The conclusion must include "why we chose it" and "what it costs" — research that lists only benefits is usually not trustworthy.

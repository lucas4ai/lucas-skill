# Documentation and screenshots

## Documentation rules

- For templates that ship frontmatter, keep the frontmatter first and then add fields for the product's information.
- Write paragraphs and list items on one source line; do not hard-wrap to display width.
- No disclaimer tails at the end of documents; state the factual boundaries in the body or in the about page's disclaimer.
- Every "example" field must be recognizable as an example at a glance, and the README lists every item that needs replacing.

## Required files

- `README.md`: positioning, quick start, directory layout, pages, data flow, design/theme/i18n, SEO/GEO, performance and caching, deployment.
- `docs/product-overview.md`: positioning, audience, data sources, deployment platform, unconfirmed items.
- `docs/data-sources.md`: original sources, field mapping, update time, missing fields, failure fallback.
- `docs/ui-decisions.md`: component candidates, source links, decision matrix, final choice and its cost.
- `docs/seo-geo.md`: index files, structured data, GEO practices, measured results.
- `docs/screenshots.md`: index of real screenshots.

## Screenshot plan

Capture at least three: the Chinese light-theme landing page, data page, and about page. Recommended additions are the same three in dark theme plus the English landing page; each image maps to a stable URL and a pinned theme parameter.

Naming: `landing-zh-light.png`, `data-zh-light.png`, `about-zh-light.png`, `landing-zh-dark.png`, and so on. Put images in `docs/images/`; never reference a temp directory or a local absolute path.

`docs/screenshots.md` index format:

```markdown
# Page previews

## Landing page (Chinese / light)

![Landing page](./images/landing-zh-light.png)

Highlights: one-sentence claim, product preview, core metrics, and latest updates.

## Data page (Chinese / light)

![Data page](./images/data-zh-light.png)

Highlights: full metrics, sources, methodology, and filtering.
```

Screenshots must come from a really running page; when the site cannot be started, write the plan only and do not pass placeholder images off as previews.

# Delivery acceptance checklist

Work through it in order; write failed items into the delivery notes instead of silently skipping them.

## Brand and data

- [ ] The product name is confirmed by the user, short, and explainable; basic name-collision checks are recorded.
- [ ] `docs/brand.md` explains the name's meaning, the candidates, and the logo rationale.
- [ ] `public/logo.svg`, `public/logo.png`, and `public/favicon.svg` exist.
- [ ] `src/data/product.json` passes validation and `src/data/highlights.json` is derived from it.
- [ ] Example data is clearly labeled and the README lists the replacement points.

## Pages and experience

- [ ] `/`, `/data/`, `/about/`, `/en/`, `/en/data/`, `/en/about/` are reachable.
- [ ] The about page covers the product, the author/team, and the disclaimer.
- [ ] Landing-page latest blocks come from `highlights.latest`; metrics come from `highlights.metrics`.
- [ ] Data entries carry unit, period, and source; tables are readable on mobile.
- [ ] The theme supports system/light/dark with no flash on switch; zh and en pages link to each other.

## SEO / GEO / performance

- [ ] canonical, hreflang, OG, sitemap, robots, JSON-LD, and `llms.txt` exist and agree with each other.
- [ ] Above-the-fold body text is crawlable in the static HTML.
- [ ] Images have dimensions and alt text; below-the-fold resources are lazy-loaded.
- [ ] Cache files match the deployment platform; the build succeeds.
- [ ] Measured performance numbers are recorded in the docs, and unmet targets are stated honestly.

## Docs and screenshots

- [ ] README, `docs/product-overview.md`, `docs/data-sources.md`, `docs/ui-decisions.md`, `docs/seo-geo.md`, and `docs/screenshots.md` are all present.
- [ ] At least three real screenshots live in `docs/images/` and are indexed.
- [ ] No disclaimer tails, no hard line wrapping, no placeholder images posing as real screenshots.

## Verification commands

```bash
python <skill>/scripts/normalize_data.py <target>/src/data/product.json --output <target>/src/data/highlights.json
python <skill>/scripts/validate_site.py <target> --strict
npm --prefix <target> run build
```

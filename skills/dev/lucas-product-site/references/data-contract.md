# Product data contract

The data page is the only source of truth. The landing page reads derived output only; any "latest updates" or "core metrics" is generated from `product.json`, never hand-written a second time.

## Normalization flow

1. Identify the source: local JSON/MDX/CSV, a remote API, a web table, or text the user pasted.
2. Map it onto `assets/product.schema.json`: product, author, metrics, updates, features, gallery, FAQ, disclaimer.
3. Localizable fields use `{ zh, en }`; when a translation is missing, keep an empty string and flag it as pending in the README — never treat an unconfirmed translation as fact.
4. Run `scripts/normalize_data.py` to validate, sort, and generate `src/data/highlights.json`.
5. The data page reads the full `product.json`; the landing page reads `highlights.json`.

## Derivation rules

- `latest`: sort by `updates.date` descending and take the top 3; each needs a date, title, summary, and source URL.
- `metrics`: prefer `highlight: true`, then sort by `period` descending, taking 3-6; each must carry a unit and a period.
- `features`: prefer `highlight: true`; the rest stay on the data page.
- `gallery`: reference only local `public/images/` files or trusted external links; every image has a localized alt.
- `faq`: comes from the data — never invent questions for SEO; answers must be grounded in something findable on the data page.

## Display rules per item

A metric card is organized as "label → value + unit → change → period → source". Show a change value only when the data has `delta`; otherwise leave it blank rather than writing unfounded phrasing such as "continuous growth". Table columns follow the reader's decision order; default columns: metric, value, period, source, last updated.

## Missing and abnormal data

- Missing field: keep the key with an empty string value and record the reason in `docs/data-sources.md`.
- Invalid or future dates: validation fails and the user must confirm; never silently rewrite them to today.
- Remote data source failure: keep the last successful snapshot, mark `sourceFetchedAt`, and never leave the page blank.
- Example data: every example string must carry an explicit example marker — the word "Example", or its localized equivalent in Chinese copy — and the README lists the replacement points.

## Minimal readable sample

See `assets/product.example.json`. It is a structural reference, not real product data; a generated project must replace it or label it clearly as an example.

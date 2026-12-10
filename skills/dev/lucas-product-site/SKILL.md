---
name: lucas-product-site
description: >-
  Builds a static product site for a product, tool, or project: landing page + data page + about page,
  the data page acting as the single source of truth and the landing page's latest blocks derived from
  the same product data; default stack Astro + TypeScript + Tailwind, **no template cloning — the AI
  builds differentiated code from architecture principles**; covers dark/light/system themes, Chinese
  and English, SEO/GEO, component research, performance and caching, brand naming and SVG/PNG logo,
  docs and page screenshots. Also audits an existing site: health-checks a live project against
  this skill's acceptance criteria and hands missing items to the user for confirmation. Use when the
  user mentions product site, landing page, data page, about page, project homepage, site redesign,
  build a site for my product, site health check, audit my site, review my website, site audit,
  SEO/GEO, multilingual site, dark/light theme site, or product logo and screenshots — even if they
  only say "make my project a website".
metadata:
  version: "0.2.1"
  author: lucas
  user-invocable: true
allowed-tools: Read Write Edit Bash Glob Grep WebSearch WebFetch
---

# lucas-product-site — building a static product site

Input: product material/data + constraints → output: a static product site that runs, deploys, and indexes out of the box — landing page, data page, about page, plus brand assets, documentation, screenshots, and verification results. The default stack is **Astro + TypeScript + Tailwind CSS**; dynamic interaction loads on demand as islands, keeping static-first delivery.

## Inputs and outputs

- **Inputs**: a one-sentence product positioning, target audience, product data (JSON/MDX/CSV/API link/pasted text table all work), optional reference sites, an existing logo, deployment platform, language and brand preferences. In **audit mode** the input is an existing project directory (see "Operating modes" for how new-build vs. audit is decided).
- **Outputs**: a differentiated static site (an Astro project the AI builds from zero on architecture principles), a unified design token set, three pages of content, Chinese/English and theme switching, SEO/GEO files, a component research record, logo SVG/PNG, README/docs, page screenshots, and a verification report.
- **Data boundary**: the data page is the single source of truth. The landing page's "latest updates", "core metrics", and "featured capabilities" must be derived from that same product data — never a second hand-written copy that can drift out of sync.

## Red lines

- **Never invent facts**: metrics, customers, awards, dates, links, and quotes must come from user-provided data or a verifiable source. When data is missing, use structured placeholders explicitly labeled as examples and list the replacement points in the README.
- **Verify components**: before choosing, check official docs/GitHub for maintenance status, version, license, accessibility, and theme/i18n support; record the evidence in `docs/ui-decisions.md` — never name a component from memory.
- **Confirm the name**: diverge first, then converge; prefer short names (a single word, or a mythological / Eastern or Western cultural image) and run basic GitHub/npm/domain availability checks. Trademark and actual availability are flagged for the user's manual verification — never claim clearance.
- **Reference sites lend structure only**: extract information hierarchy and layout from a reference site; never copy its code, copy, images, or brand assets.
- **Anti-template**: acceptance criteria are uniform, implementation must be differentiated — no fixed templates, no one-look-fits-all sites. Layout, visuals, naming, and motion all start from the product's own traits; structural completeness is guaranteed by the acceptance checklist and `validate_site.py`, not by a code template.
- **Scripts are tools, not generators**: this skill's scripts only handle data validation/derivation (`normalize_data.py`), acceptance (`validate_site.py`), and screenshots (`capture_screenshots.py`). Site code is written from zero by the AI on theory; no code templates are provided or maintained.
- **Deliver documentation to professional standard**: preserve existing frontmatter; one paragraph per source line with no hard wrapping; no disclaimer tails such as "AI-generated / for reference only / corrections welcome". The "disclaimer" on the about page is product content — state the concrete boundaries factually.

## Operating modes

- **New-build mode (default)**: build from zero through steps 1-9 of the main workflow below.
- **Audit mode**: the user already has a site and wants it checked/health-checked/accepted ("does this site of mine pass?", "pre-redesign health check", "audit it against your standard"). Follow the "Auditing an existing project" flow: produce an audit report and let the user confirm missing items before deciding whether to repair them.

Decision rule: the input points at a **non-existent directory or an explicit request to build** → new-build mode; it points at an **existing project** with the intent of checking/pre-redesign assessment → audit mode; if unsure, ask one question.

### Auditing an existing project

1. **Locate the project**: confirm the project root (package.json + astro.config and similar markers). A structure that does not match the Astro skeleton at all can still be audited — missing files are themselves part of the audit findings; do not require the user to refactor into the skeleton first.
2. **Mechanical audit**: run `python scripts/validate_site.py <project>` (without `--strict` first, for the full picture) and walk this skill's acceptance criteria item by item; record the evidence for every FAIL.
3. **Human audit** (what the script cannot check): whether the single-source-of-truth claim actually holds (can landing-page metrics be traced back to the data page?), whether sources are verifiable, whether reference pages look plagiarized, whether copy meets professional editorial standards, and brand consistency.
4. **Produce the audit report**: ✅ compliant / ❌ missing / ⚠️ at risk, each item with evidence (file and location); write it to `docs/site-audit.md` (if the project is writable).
5. **Hand missing items to the user**: ask item by item "fix / skip / revisit later". **Must fix** are the red-line items (invented data, missing sources, AI disclaimer tails); recommended are SEO/GEO, i18n, performance, screenshots, and the component research record. Record the user's skip decisions in the report and do not push again.
6. **Repair after confirmation**: run the approved items through the corresponding steps of the main workflow; when done, re-run `validate_site.py --strict` and give a before/after comparison in the report.

## Main workflow

### 1. Confirm constraints

Ask and record in `docs/product-overview.md`: what the product is, who it is for, where the data comes from, the default language (zh/en), the deployment platform, whether real screenshots are needed, and whether a brand name and logo already exist. When the user has not specified, offer 2-4 options instead of deciding for them.

Rule for "latest content" data: regardless of whether the raw source is a local file, an API, or a table, normalize it into `src/data/product.json` first, then derive the landing-page summaries from `updates`, `metrics`, and `features`; the landing page never maintains a second "latest news" copy.

### 2. Naming and brand

Follow `references/naming-brand.md`: diverge into 5-10 short names → shortlist 2-3 → basic name-collision checks → user confirmation. Prefer a single word that is easy to read and carries an image (mythology, astronomy, artifacts, Eastern imagery); avoid hyphen-glued multi-word English names. The logo's graphic semantics must be explainable from the name's meaning; produce `public/logo.svg` and `public/logo.png` (at least 512×512) and derive favicon/OG images.

### 3. Normalize product data

Follow `references/data-contract.md` to map the source data onto the unified schema; run `scripts/normalize_data.py` to validate and generate `src/data/highlights.json`. Every metric keeps `label/value/unit/period/source`, every update keeps `date/title/summary/source`, and every item stays traceable. When a field is missing, leave it empty or mark it as an example — never fabricate.

### 4. Build the skeleton (theory-guided, anti-template)

Using the three-page information architecture, responsibility boundaries, and motion principles in `references/architecture-pages.md`, **build the project from zero** around the product's own traits: structural completeness comes from the architecture theory and the acceptance checklist, while layout, visuals, copy, and component naming all start from product differentiation — no template site that looks like every other one. The token system (a single token file) and the data contract (`src/data/product.json` as the single source) do not change. **Land the skeleton before research**: the skeleton and three pages are the deliverable floor; component research conclusions can go into `docs/ui-decisions.md` afterwards, so research never blocks skeleton delivery.

### 5. Research UI components

Follow `references/ui-research.md` to look up official component library docs and technical blogs, with at least 3 core sources; compare on six axes — maintainability / accessibility / bundle size / theme and i18n / license / Astro integration. Record conclusions in `docs/ui-decisions.md`. Default to a Tailwind styling layer plus native Astro components; introduce React islands or lightweight components only for charts, tables, carousels, and other cases with a real payoff. Keep search within a handful of calls — enough to support the decision.

### 6. Pages and visuals

- **Landing page**: one claim per screen, ordered Hero → product render/UI preview → core metrics (3-6 at most, by importance) → latest updates (from `highlights.json`) → capabilities/use cases → evidence/FAQ → CTA. Motion serves comprehension only: entrance fades, subtle metric animation, preview switching; avoid auto-rotating carousels that interrupt reading.
- **Data page**: full entries, filter/sort, last-updated time, source links, and methodology notes. Tables turn into cards on mobile; key columns are pinned or shown first; empty, loading, and error states all need an explanation.
- **About page**: why the product exists, author/team, verifiable links, contact, and disclaimer; the disclaimer states concrete boundaries — data freshness, not-advice notice, trademark attribution — without template phrasing.
- **Visuals**: a single token file controls color/type/spacing/radius/shadow; the primary color derives from the brand color, semantic colors follow the theme; heading hierarchy and whitespace convey professional authority instead of a dense card wall. Data entries first answer "what is this, why does it matter, when is the data from, where does it come from".

### 7. SEO / GEO / i18n / theme

Follow `references/seo-geo.md` to set canonical, hreflang, OG/Twitter, sitemap, robots, JSON-LD, and `llms.txt`; GEO means generative-engine visibility, earned through clear entity definitions, stable fact sentences, crawlable text, FAQ, and source links — not keyword stuffing. Follow `references/i18n-theme.md` to implement zh as default, English under `/en/`, a theme that follows the system and can be toggled manually, and no FOUC; the screenshot script pins the theme via `?theme=light|dark`.

### 8. Performance and caching

Follow `references/performance-cache.md` to keep static output, hydrate on demand, serve WebP/AVIF images at explicit dimensions, subset fonts, inline critical CSS, and lazy-load below-the-fold resources. Generate an immutable cache policy for static assets (write `_headers` / `vercel.json` / `netlify.toml` for the deployment platform) and use short caching or revalidation for HTML. Targets: LCP ≤ 2.5s, CLS ≤ 0.1, INP ≤ 200ms, above-the-fold JS preferably < 150KB; when a target is missed, report the measured value and the tradeoff — never claim a pass you did not measure.

### 9. Verification, screenshots, and delivery

Run `scripts/validate_site.py <target> --strict` first. Screenshots are optional and follow "detect → ask → skip"; **never block delivery on a missing Playwright environment**:

1. **Detect**: `python scripts/capture_screenshots.py <target> --check` (exit 0 = available / 3 = not installed, with install hints)
2. **Available** → ask the user whether to generate screenshots; if yes, start `npm run dev` and run `capture_screenshots.py` (at minimum the Chinese light-theme landing, data, and about pages; dark theme and English recommended)
3. **Not installed** → give the user the install command (`npm i -D playwright && npx playwright install chromium` inside the project) and ask whether to install; if installed, proceed as above
4. **Not installing / not capturing** → skip screenshots: switch validate to `--strict --skip-screenshots` (screenshot items are recorded as SKIP, not failures) and state "screenshots: user chose to skip + reason" explicitly in the delivery notes

Note: `--skip-screenshots` only exempts screenshot items; the component research placeholder (`docs/ui-decisions.md` still carrying the unfilled marker that `validate_site.py` greps for — its sentinel is the Chinese string for "to be filled in" — or citing fewer than 3 sources) **must FAIL** under `--strict` — that is a red line, so go back to step 5 and complete the research instead of bypassing it. At delivery, provide the project path, key files, verification results (including SKIP items and reasons), unconfirmed items, and 1-3 follow-up suggestions.

## Script usage (tools only, no code generation)

Run from the repository root and replace `<skill>` with `skills/dev/lucas-product-site`:

```bash
python <skill>/scripts/normalize_data.py <target>/src/data/product.json --output <target>/src/data/highlights.json
python <skill>/scripts/validate_site.py <target> --strict            # + --skip-screenshots to skip screenshot items
python <skill>/scripts/capture_screenshots.py <target> --check       # detect Playwright (exit 0 = available / 3 = not installed)
python <skill>/scripts/capture_screenshots.py <target> --url http://localhost:4321
```

`capture_screenshots.py` depends on a local Playwright; when the user chooses not to install it, skip with `validate_site.py --skip-screenshots` (see step 9).

## Reference file index

| File | When to Read |
|------|--------------|
| `references/naming-brand.md` | Step 2: naming, collision checks, deciding the logo concept |
| `references/data-contract.md` | Step 3: mapping any source onto product data, deriving landing-page latest content |
| `references/ui-research.md` | Step 5: online component research, writing `docs/ui-decisions.md` |
| `references/architecture-pages.md` | Step 4: building the skeleton; step 6: designing the three pages' hierarchy, responsibility boundaries, and interaction motion |
| `references/seo-geo.md` | Step 7: configuring SEO/GEO, structured data, and index files |
| `references/i18n-theme.md` | Step 7: Chinese/English and dark/light themes, avoiding FOUC |
| `references/performance-cache.md` | Step 8: performance budgets, images and fonts, deployment caching |
| `references/docs-screenshots.md` | Step 9: writing README/docs, generating the screenshot index |
| `references/delivery-checklist.md` | Before delivery: item-by-item acceptance |
| `assets/product.example.json` | When you need data samples or field explanations |
| `assets/product.schema.json` | Validating data fields, mapping an external data source |
| `assets/README-template.md` | Writing the project README |
| `assets/logo-brief-template.md` | Writing the logo design brief and prompts |
| `assets/ui-decision-template.md` | Writing component research conclusions |
| `assets/screenshot-plan.md` | Planning the screenshot list and preview docs |
| `assets/tokens.css` | Creating or checking design tokens |

## Pre-delivery checklist

- [ ] The product name is short and confirmed by the user; `public/logo.svg` and `public/logo.png` exist and share the same semantics
- [ ] All three pages exist: landing, data, about; the about page covers author/product/disclaimer
- [ ] The data page is the single source; landing-page latest blocks come from `highlights.json` with no hand-written conflicting data
- [ ] `docs/ui-decisions.md` cites at least 3 verifiable sources and states both the rationale and the cost
- [ ] zh/en copy and hreflang are complete; the theme supports system/light/dark with no flash
- [ ] canonical, sitemap, robots, OG, JSON-LD, and `llms.txt` all exist
- [ ] Above-the-fold JS, image dimensions, lazy loading, and cache headers have been checked; the build passes
- [ ] README, `docs/screenshots.md`, and at least 3 real screenshots exist
- [ ] `validate_site.py --strict` passes (screenshot items the user explicitly skipped are SKIP and noted in the delivery notes); unresolved items are listed explicitly
- [ ] **Audit mode**: the audit report has compliant/missing/at-risk sections with evidence; every missing item was confirmed by the user (fix/skip/revisit later), and the post-repair re-check gives a before/after comparison

## Follow-up handoffs

- Once the site is up and you need the first round of feature intros or tutorials, use `/lucas-tech-writing` to produce finished copy and fill it into the data page.
- If the user supplied a reference site whose voice should be matched, first distill the style DNA with `/lucas-style-distill`, then come back to this skill to write the page copy.
- After delivery, for an index and AI-visibility review, use `/ai-seo` to keep optimizing against the live results.

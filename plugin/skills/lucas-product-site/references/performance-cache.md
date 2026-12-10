# Performance and caching

The goal is "static first, interact on demand, explicit caching". Performance numbers must come from a real build or real measurement; when a target is missed, report the gap instead of claiming a pass.

## Build and loading

- Astro `output: 'static'`, no site-wide hydration by default; interactive components use `client:visible` or `client:idle`.
- Above-the-fold CSS first, non-critical styles and scripts deferred; avoid render-blocking third-party scripts.
- Put preview images and screenshots in `public/images/` and generate WebP/AVIF versions; give `<img>` explicit width/height plus `loading` and `decoding`.
- Self-host and subset fonts, preload the key weights; system fonts can serve as the no-network fallback.
- Load client scripts for data-page filtering only when needed; the full table must stay readable without JS.
- Animate with transform/opacity to avoid layout thrash; reserve space for images and cards to control CLS.

## Budget

| Metric | Target |
|--------|--------|
| LCP | ≤ 2.5s |
| CLS | ≤ 0.1 |
| INP | ≤ 200ms |
| Above-the-fold JS | preferably < 150KB |
| A single preview image | preferably < 200KB (adjust to the clarity actually needed) |

These are engineering targets, not promises; measure with Lighthouse, WebPageTest, or browser panels and record the results.

## Caching strategy

- HTML: short cache or `no-cache` + revalidation, so content updates land promptly.
- Hashed JS/CSS/images: `public, max-age=31536000, immutable`.
- `sitemap.xml`, `robots.txt`, `llms.txt`: short cache, so updates get picked up quickly.
- Keep the file matching the deployment platform: Netlify/Cloudflare `_headers`, Vercel `vercel.json`; GitHub Pages relies on CDN defaults, so document that limitation.
- Rebuild the site after the data source changes; never promise real-time freshness from a static page.

## Verification checklist

- `npm run build` succeeds.
- Check the build output for oversized uncompressed images or an accidental site-wide bundle.
- Check that above-the-fold body text is crawlable in the HTML source.
- Check CLS, image loading, and theme switching in desktop and mobile viewports.
- Record measured numbers and any remaining unoptimized items in `docs/seo-geo.md`.

# SEO and GEO

SEO covers being understood by traditional search engines; GEO means generative-engine visibility — letting AI answers cite this site's facts accurately. Both rest on the same foundation: crawlable, verifiable static HTML with clearly defined entities.

## Required configuration

- `canonical`: each language page points to its own absolute URL.
- `hreflang`: zh and en point to each other, with `x-default`.
- `title` / `description`: unique per page; natural in Chinese, and not a stiff literal translation in English.
- Open Graph / Twitter Card: `og:title`, `og:description`, `og:image`, its dimensions, and `twitter:card`.
- `sitemap.xml`: covers the three pages in both languages, using the real `site` domain.
- `robots.txt`: allows crawling and points at the sitemap.
- JSON-LD: the product/software entity + Organization + FAQPage (only when the FAQ has real content).
- `llms.txt`: gives the product name, a one-sentence definition, key facts, page links, and source notes.

## JSON-LD principles

Structured data states only information that genuinely exists on the page; generate `name`, `description`, `url`, `applicationCategory`, `author`, and `dateModified` from `product.json`. Do not stuff ratings, prices, or reviews the user never provided into structured data.

## llms.txt structure

```markdown
# Product Name

> One-sentence definition, which must match the landing page's first screen.

- Audience: ...
- Core capabilities: ...
- Data last updated: ...
- Source notes: ...

## Pages
- [Landing](https://example.com/)
- [Data](https://example.com/data/)
- [About](https://example.com/about/)
- [English](https://example.com/en/)
```

## GEO practices

- Define the product in sentences with explicit subject, verb, and object; avoid empty adjectives.
- Keep the period, unit, and source link near every key fact.
- Write FAQ questions users would actually ask, with answers grounded in the data page.
- Keep heading hierarchy and body text crawlable; never put core information only inside images.
- When facts change, update `dateModified`, the sitemap, and `llms.txt` together.

## Verification

After the build, check that the body text and metadata appear in the page source, sitemap URLs resolve, JSON-LD parses, hreflang pairs match, and external links are healthy. Live index status is an external factor — never promise rankings.

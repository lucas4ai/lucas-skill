---
product: "{{PRODUCT_NAME}}"
meaning: "{{NAME_MEANING}}"
tone: "{{BRAND_TONE}}"
---

# Logo design brief

## Name and semantics

{{PRODUCT_NAME}} means {{NAME_MEANING}}. The logo expresses that meaning through {{LOGO_CONCEPT}} and avoids decoration unrelated to the name.

## Graphics

- Primary symbol: {{PRIMARY_SYMBOL}} (must carry the name's meaning; not a single geometric shape)
- Supporting elements: {{SUPPORTING_ELEMENTS}} (such as orbits, nodes, light spots, strokes, inner glow — at least 2 layers)
- Wordmark: {{WORDMARK_TREATMENT}}
- Brand color: {{BRAND_COLOR}}; neutrals come from the design tokens; restrained gradients are allowed, complex textures are not.
- Scaling: the primary symbol stays recognizable at 32px.
- Themes: the symbol stays identifiable on both backgrounds; adjust opacity rather than changing the shape when needed.

## Deliverable files

- `public/logo.svg`: the editable master file.
- `public/logo.png`: 512×512, rendered from the SVG.
- `public/favicon.svg`: a simplified monochrome version.
- `public/og-image.png`: 1200×630, used for share cards.

## Prompt template

```text
Minimal vector logo for {{PRODUCT_NAME}}, concept: {{LOGO_CONCEPT}}, flat geometric mark, no gradients, no mockup, no text other than the product wordmark, works in light and dark themes, SVG-friendly.
```

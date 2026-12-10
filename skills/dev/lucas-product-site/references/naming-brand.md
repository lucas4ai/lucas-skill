# Naming and brand

Goal: arrive at a short, tellable product name that explains the logo and is explained by it. A good name lowers the cost of explanation and keeps the domain, page titles, and the entity in structured data stable.

## Workflow

1. Extract the essence: state in one sentence what the product does, who it is for, and its temperament (reliable / sharp / gentle / exploratory / orderly).
2. Diverge into 5-10 candidates: prefer a single word and avoid hyphen-glued multi-word English names. When a name is too long or too generic, switch to a mythological, astronomical, artifact, geographic, or Eastern cultural image with the same trait.
3. Shortlist 2-3: score them on pronunciation, spelling, memorability, semantic fit, and readability in both Chinese and English.
4. Run basic availability checks: GitHub repository name, npm package name, the primary domain, and `site:` search ambiguity. Results are clues only; flag trademark and legal availability for the user's manual verification.
5. Have the user confirm the final name; before that, call it a "candidate name" and never announce it as final.
6. Write `docs/brand.md`: the name, its meaning, temperament, why the rejected candidates lost, basic check results, and the logo rationale.

## Naming inspiration

- Reliable / infrastructure: Aegis, Atlas, Vault, Keystone, Panshi ("bedrock"), Xuangui ("dark jade tablet").
- Speed / insight: Aether, Lumen, Pulse, Comet, Liuying ("firefly"), Qingluan ("blue luan", a mythic bird).
- Craft / creation: Hephaestus, Forge, Loom, Anvil, Jiangxing ("artisan star"), Lu Ban (patron of craftsmen).
- Data / order: Canvas, Prism, Index, Ledger, Hengjing ("balance mirror"), Xingcha ("star raft").

These are starting images only and say nothing about availability; before adopting one, judge it against the product's semantics and the check results.

## Logo consistency

- Structural layering: a primary symbol (graphic metaphor) + supporting elements (orbits/nodes/light spots/strokes, etc.) + an optional wordmark; a single geometric shape or plain text does not qualify as a logo.
- The primary symbol must be explainable from the name's meaning — for example Aether uses an orbit plus star flare (ethereal medium / starlight), Atlas a load-bearing structure, Qingluan ("blue luan", a mythic bird) an abstracted bird wing.
- Design vocabulary library (pick 2-4 that match the product's temperament and combine them; do not pile on all of them):
  - **Graduated ring**: a dial-style dashed scale ring for a precision-instrument feel;
  - **Guilloche texture**: low-opacity concentric fine rings as background texture (security-print feel);
  - **Dual orbit**: a solid orbit crossing a dashed satellite orbit, with nodes of different sizes;
  - **Star-map connections**: dashed lines from small star flares to the primary symbol, telling a "constellation/navigation" story;
  - **Halo and highlight**: a large low-opacity duplicate of the primary symbol beneath it, plus an offset highlight point on the core node;
  - **Multi-layer strokes**: a double hairline inner frame inside the badge, thick outside and thin inside.
- Restraint principle: the primary symbol stays recognizable at 32px, supporting elements may disappear but must not turn into dirty specks; at most two gradient stops of the brand color; it must hold in both light and dark themes.
- Use the brand and neutral colors from the design tokens.
- Deliver `public/logo.svg`, `public/logo.png` (at least 512×512), and `public/favicon.svg` together, and generate an OG share image (1200×630, badge + content silhouette).
- The SVG must be simple, editable, and free of external fonts; the PNG is rendered from the SVG rather than hand-drawn as a second visual — when rendering is unavailable, draw the raster version with a script using the same geometry (approximate the scale ring with angular ring gating and the dashed orbits with parameterized angle gating).

## Delivery format

```markdown
## Candidate names
- Aether: light, ethereal medium — fits "make data transparently visible"; basic GitHub/npm check results: ...
- Qingluan ("blue luan", a mythic bird): an Eastern image conveying fast transmission of information; basic check results: ...

## Recommendation
Name: ...
Reason: ...
Needs user confirmation: domain, trademark, conflicts with an existing brand.
```

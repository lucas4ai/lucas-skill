# Page architecture and motion

Division of labor across the three pages: the landing page carries understanding and conversion, the data page carries facts and verification, the about page introduces the entity and states the boundaries. Each piece of information is expanded in exactly one place; cross-page jumps use links, and no paragraph of copy is duplicated.

## Landing page

Recommended order:

1. Hero: one claim + one explanation + one clear CTA + an information badge drawn from the data (metric count, last update, verifiable claim); a restrained gradient and grid texture may sit in the background without competing with the body text.
2. Product preview: wrap the `gallery` renders/real screenshots in a browser-window frame (red/yellow/green dots + address bar) so even placeholder illustrations read as a product UI; 2-4 switchable views, no autoplay by default.
3. Core metrics: take 3-6 from `highlights.metrics`, ordered by importance; each card shows its source and period.
4. Latest updates: take the top 3 from `highlights.latest`, showing date, title, summary, and link.
5. Capabilities/use cases: take 3-6 from `highlights.features`, ordered along the user's decision path.
6. FAQ: only questions and answers that exist in the data.
7. CTA: back to the data page or a contact entry point.

Motion: entrance fades, subtle number animation, preview switching, and theme-transition easing are enough; respect `prefers-reduced-motion`. Animation must never be required to understand the content.

## Data page

- The top states the data update time / statistical scope / source notes clearly.
- The metrics table supports sorting, search, and tag filtering; the full table must remain readable with JS disabled.
- On mobile, wide tables become cards, prioritizing metric name, value, and period.
- Empty states say "why it is empty" and "how to recover"; error states give a contact entry point or a source link.
- Data sources and methodology link to the original source — never cite this site as its own source.

## About page

- Product: why it exists, what problem it solves, who it suits, who it does not suit.
- Author/team: real name, role, bio, verifiable links.
- Disclaimer: data freshness, not-advice notice, trademark/copyright attribution, liability boundary for third-party links; write it concretely, without template phrasing.
- No "AI-generated / for reference only / corrections welcome" tail at the end.

## Responsibility boundaries (theory, not implementation constraints)

The following responsibility split is theoretical guidance; actual file names and component decomposition are decided by the AI per product differentiation. Acceptance only checks whether the responsibilities are complete and whether data flows in one direction:

- **Layout layer**: head metadata, structured data, theme initialization, header and footer, language switch — one instance site-wide, no business logic mixed in
- **Derivation layer**: the landing page's latest blocks read derived data (`highlights.json`) only, and never hand-write a second copy of the facts
- **Data presentation layer**: full data display plus filter/sort, kept separate from the derived summary
- **Theme layer**: theme state and switching stand alone and handle no business data

Single responsibility means swapping a component library later does not drag the data logic along.

## Differentiation requirements (anti-template)

- **Uniform acceptance criteria, a thousand different implementations**: this page gives information architecture and responsibility theory, not a layout template — two sites for the same product category should not look alike; the layout skeleton, visual language, component decomposition, and naming all start from the product's traits
- **First answer "what is this product's user decision path", then fix the page structure**: tool products emphasize preview and capability, data products emphasize metrics and provenance, service products emphasize trust and contact — the recommended order may be rearranged along the decision path, but the principles of expanding information in one place and linking across pages do not change
- **The visual language serves the product's temperament**: data-heavy products stay restrained and cool, creative ones may be bold; motion, whitespace, and color intensity all derive from positioning rather than copying "how we did it last time"

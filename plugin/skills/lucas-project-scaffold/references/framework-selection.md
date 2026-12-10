# Technology selection reference

How to use it: first clarify the constraints (the team's familiar stack, ecosystem needs, deployment target, performance requirements), then filter the tables down to 2-3 suitable options and **present them to the user as choices**, each with a one-line reason and a one-line cost. Never decide for them.

Version baseline (put into the README prerequisites and the agent file): Node 20 LTS+, Python 3.11+, pnpm 9+ (if used).

## Default recommendations by typical scenario (match the scenario first, then personalize)

| Scenario | First choice | Alternative | One-line rationale |
|---------|--------------|-------------|--------------------|
| Personal blog / portfolio / docs site | Astro | Vanilla + Vite | Content-first, zero JS by default, Pages supports it perfectly |
| Admin/back-office system | Vue 3 + Vite + Element Plus | React + Vite + Ant Design | Form- and table-heavy; the component library covers 90% of needs |
| Consumer-facing interactive app / H5 | Vue 3 + Vite or React + Vite | — | Interaction-heavy; needs componentization and state management |
| Marketing site (SEO-critical) | Astro / Next.js static export | Hugo | SEO is a hard requirement; an SPA is the wrong tool |
| Small full-stack app (1-2 people) | Next.js full-stack or Vue + FastAPI | — | One language / one repository; smallest maintenance surface |
| High-concurrency API / gateway | Gin (Go) | FastAPI | Single-binary deployment; a simple, reliable concurrency model |
| AI application backend / rapid prototype | FastAPI (Python) | Express | Ecosystem sits close to AI libraries; pydantic validation saves grief |
| Simple tool page / landing page | Vanilla + Vite | — | No framework overhead, smallest output |

## Frontend

| Option | Fits | Scaffold command | Cost / caveats |
|--------|------|-------------------|----------------|
| Vue 3 + Vite | Admin UIs, interaction-heavy apps, CN-ecosystem friendly | `npm create vite@latest <name> -- --template vue-ts` | Must follow the tokens unification convention; keep styles from scattering |
| React + Vite | Largest component ecosystem; team already knows React | `npm create vite@latest <name> -- --template react-ts` | JSX mental overhead; free dependency choice demands discipline |
| Next.js | Sites that need SSR / SEO | `npx create-next-app@latest <name> --ts --app` | On GitHub Pages only static export works (`output: 'export'`); dynamic capabilities are limited |
| Astro | Content sites, blogs, docs sites | `npm create astro@latest <name> -- --template minimal` | Interactive components load on demand via islands |
| Svelte / SvelteKit | Small bundle, terse syntax | `npx sv create <name>` | Relatively small ecosystem and hiring pool |
| Vanilla + Vite (no framework) | Simple showcase pages, performance-sensitive small tools | `npm create vite@latest <name> -- --template vanilla-ts` | State and routing are handwritten; gets hard to maintain as complexity grows |

Companion recommendations: routing with Vue Router / React Router; state with Pinia (Vue) / Zustand (React) — for simple projects prefer component-local state over early-adopting a global store; CSS with "tokens.css + component-scoped/module styles", not Tailwind by default (fine when the team knows Tailwind or needs to ship UI fast, but tokens must remain the single source of color values — see the mapping scheme in design-tokens.md).

## Backend

| Option | Fits | Minimal start | Caveats |
|--------|------|---------------|---------|
| FastAPI (Python) | API services, AI apps, fast iteration | `pip install fastapi "uvicorn[standard]" pydantic-settings` | Async and DI have a learning curve; pair with pydantic-settings for config |
| Express / Fastify (Node) | Lightweight APIs, same language as the frontend | `npm i express` / `npm i fastify` | Architecture conventions rely on team discipline; layer it (api/services) |
| NestJS (Node) | Large Node services needing strong structure | `npx @nestjs/cli new <name>` | Modules/decorators are heavyweight; overkill for small projects |
| Spring Boot (Java) | Enterprise-grade, complex domain models | generate at start.spring.io | Slow startup, heavy memory footprint; not worth it for small projects |
| Gin (Go) | High concurrency, simple single-binary deployment | `go get github.com/gin-gonic/gin` | You assemble the ecosystem libraries yourself |
| Django (Python) | Full-featured, ships admin and ORM | `django-admin startproject <name>` | Monolithic by default; heavy customization needs experience |

Companion recommendations: validation with pydantic (built into FastAPI) / zod (Node); for the ORM layer on small projects go straight to SQLAlchemy 2.0 / Prisma / GORM; for auth start from mature libraries (fastapi-users, Passport.js) — never hand-roll password hashing and sessions.

## Decision reminders (for proactive feedback)

- One showcase page only → no frontend framework needed; Vanilla + Vite is enough.
- SEO is a hard requirement (marketing site / docs) → static generation first; an SPA is the wrong tool.
- The team knows exactly one language → pick that language's mainstream option; do not chase novelty.
- User login / database / scheduled jobs needed → there must be a backend; GitHub Pages can only host the static frontend.
- Full stack needed but the team is small → prefer a same-language stack (Next.js full-stack or Vue + Express) to shrink the maintenance surface.
- The user gave an explicit preference → respect it; flag risks only, do not force a different recommendation.

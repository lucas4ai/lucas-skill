---
name: lucas-project-scaffold
description: >-
  Scaffolds a new project from scratch: picks a fitting project name, designs the directory
  structure, writes the README, configures agent files (CLAUDE.md / AGENTS.md), and draws a project
  logo; projects deployable on github.io get GitHub Pages CI/CD wired up directly; frontend projects
  get a suitable framework plus a unified design spec (style changes need holistic assessment);
  backend projects get a framework pick, environment parameters exposed during development
  documented in a dedicated file and kept current, with design flaws proactively flagged; an
  optional About page supports user-provided reference pages, style-adapted, or skipped. Key
  decisions are offered as user choices and problems found mid-execution are raised immediately.
  Use when the user mentions new project, scaffold, project starter, init project, bootstrap a
  project, CI/CD, or github pages deployment — prefer over-triggering to missing.
metadata:
  version: "0.3.1"
  author: lucas
  user-invocable: true
  command_hint: "[optional: project idea / requirements / already-chosen project name]"
allowed-tools: Read Write Edit Bash Glob Grep WebSearch WebFetch
---

# lucas-project-scaffold — project scaffolding

Take one project idea or requirement set and build a directly developable skeleton in seven steps: naming, directory layout, docs and agent files, logo, CI/CD, frontend and backend selection landed in code, and an optional About page. Every step writes files; every key fork is offered as a choice.

## Core principles

- **Turn decisions into options**: project name, project shape, frontend/backend framework, deployment route, whether to build an About page — always offer 2-4 options with a reason and a cost each, and let the user choose. Never decide for them.
- **Raise issues proactively**: contradictions in the requirements, framework traps, deployment limits, missed environment parameters, unsound design — say it on the spot, not at the end.
- **Never invent requirements**: when information is thin (audience, shape, backend needed or not, where it deploys), ask first, then act.
- **Every step produces something**: each step ends with files on disk or explicit items for the user to confirm; no purely verbal planning.
- **Unified design**: frontend design tokens live in a single file and components reference tokens instead of hardcoding values; any style change gets a global impact assessment.

## Workflow (seven steps)

### Step 1: requirement clarification and project naming

**Clarification checklist** (for items the user leaves unstated, assume a default, proceed, and state the assumption in the plan):

1. Project shape: static showcase site / documentation site / frontend SPA / full-stack web app / API only / CLI or library?
2. Who the users are, and on which devices they mostly work (mobile / desktop)?
3. Any backend capabilities needed — login, database, file upload, payments, email?
4. Where does it deploy: GitHub Pages / Vercel / Netlify / own server / undecided?
5. Existing tech stack preferences or team constraints?
6. Is the project name settled? Should I propose names?

Name the project with the process and criteria in `references/naming-guide.md`: diverge to 5-10 candidates → shortlist to 2-3 → run name-collision checks (GitHub / package registries / search engines), then present the results as a checklist for the user to confirm.

**Output**: project name + one-line positioning + shape conclusion.

### Step 2: directory structure

Pick the template matching the project shape from `references/dir-structures.md` and trim it. Show the directory tree with a responsibility note per directory; document first, then create (directories plus placeholder files).

**Output**: directory plan + empty skeleton on disk.

### Step 3: README + agent file + logo

- `README.md`: use `assets/README-template.md`; cover positioning, features, quick start, directory notes, deployment.
- Agent file: use `assets/agent-file-template.md` to generate `CLAUDE.md` (or `AGENTS.md`); spell out stack conventions, directory rules, where environment parameters live, where the design spec starts, and the change checklist.
- Logo: follow `assets/logo-guide.md` to produce a simple SVG (2-3 directions for the user to choose from), save it as `assets/logo.svg`, and reference it at the top of the README.

**Output**: README.md, CLAUDE.md (or AGENTS.md), logo.svg.

### Step 4: CI/CD (github.io / GitHub Pages)

Static sites, documentation sites, and backend-free SPAs (static export included) get the GitHub Pages workflow directly: copy `assets/deploy-workflow.yml` to `.github/workflows/deploy.yml` and adjust the build command and output directory for the project. For troubleshooting, subpath base, and SPA 404 traps, see `references/cicd-github-pages.md`. **Walk through `references/deploy-params.md` item by item with the user to settle deployment parameters (domain, platform credentials, DNS records, and so on) and how to obtain them.** Projects that need a server runtime **do not get Pages forced on them**: offer alternatives (Vercel / Netlify / self-hosting) with their costs, and consult deploy-params for that parameter list too.

**Output**: .github/workflows/deploy.yml + deployment section in the README.

### Step 5: frontend selection and design unification

Read the frontend comparison table in `references/framework-selection.md` and confirm the choice with the user's preferences as options. Build the unified design per `references/design-tokens.md`: colors (a two-tier scheme of base palette plus semantic colors), type, spacing, radii, and shadows all concentrated in a single tokens file (e.g. `src/styles/tokens.css`), with components referencing only semantic tokens. Write "editing a token applies globally; editing a component means checking its reference surface first" into the agent file.

**Output**: framework landed (scaffold command / package.json), tokens file, design conventions written into the agent file.

### Step 6: backend selection and environment parameter management

Read the backend comparison table in `references/framework-selection.md` and confirm the choice as options. Manage environment parameters per `references/env-management.md`: `.env.example` (full parameter set + comments + example values, no real secrets) plus `docs/environment.md` (parameter / purpose / default / example / sensitivity table). **Any environment parameter newly exposed in code must be synced into both places in the same change** — put that rule in the agent file checklist. For where to obtain parameters for third-party services (database, object storage, email, OAuth, payments, AI APIs), see section 5 of `references/deploy-params.md` and give the user per-item acquisition guidance. Offer design opinions on the API surface, data model, authentication, and deployment topology; proactively flag plaintext secrets, hardcoded parameters, missing health checks, and single points of dependency.

**Output**: backend skeleton, .env.example, docs/environment.md, design memo.

### Step 7: About page (optional)

Ask the user: skip it / a short self-description / customize from a reference page (offer the options). When the user supplies a reference page (link or screenshot), distill its layout skeleton and information hierarchy per `references/about-page.md` and **map them onto this project's tokens and component style**. Never copy its style code or assets; when fit is in doubt, confirm first.

**Output**: the About page, or an explicit record that it is skipped.

## How to interact with the user

- Every key fork becomes options: name / shape / framework / deployment / About page. Format each option as **name + one line on why it fits + one line on cost or caveat + whether it is recommended**, e.g.:
  > Which frontend framework?
  > 1. **Vue 3 + Vite + Element Plus** (recommended) — form- and table-heavy admin UI, and the component library covers a lot; the cost is that future hiring skews toward Vue.
  > 2. **React + Vite + Ant Design** — the widest ecosystem and hiring pool; JSX plus free dependency choice means you need stronger conventions.
  > 3. **Vanilla + Vite** — zero framework overhead and the smallest output; page interactions get hard to maintain once they grow.
- Close each step with a short brief: what was done + what comes next.
- Raise problems immediately (requirement contradictions, selection risks, deployment limits, missed parameters, design flaws) together with corrective options.

## Reference file index

| File | When to Read |
|------|--------------|
| `references/naming-guide.md` | Step 1, naming: criteria, process, collision checklist |
| `references/dir-structures.md` | Step 2, designing the directory structure: pick the template by project shape |
| `references/framework-selection.md` | Steps 5 and 6, frontend/backend selection: comparison tables and decision reminders |
| `references/design-tokens.md` | Step 5, building the tokens file and setting the design spec |
| `references/cicd-github-pages.md` | Step 4, configuring the GitHub Pages workflow and debugging deployments |
| `references/deploy-params.md` | Steps 4 and 6, once the deployment target is settled: parameter lists, where to obtain them, where to put them |
| `references/env-management.md` | Step 6, building environment parameter files and setting the management rules |
| `references/about-page.md` | Step 7, building the About page and handling reference-page adaptation |
| `assets/README-template.md` | Step 3, writing the README: skeleton to start from |
| `assets/agent-file-template.md` | Step 3, writing CLAUDE.md / AGENTS.md: skeleton to start from |
| `assets/logo-guide.md` | Step 3, drawing the project logo |
| `assets/tokens-starter.css` | Step 5, copy and adapt when creating the tokens file |
| `assets/deploy-workflow.yml` | Step 4, GitHub Actions template to copy and adapt |

## Pre-completion check (run after all steps)

- [ ] The README quick-start commands **actually run** (dependencies and script names match package.json / pyproject)
- [ ] The agent file exists and covers: common commands, environment parameter red lines, the design spec, the change checklist
- [ ] CI/CD: the workflow file sits under `.github/workflows/`, and build command / output directory / trigger branch match the project; SPAs handle the 404 fallback and subpath base
- [ ] `.env.example` and `docs/environment.md` are in sync and free of real secrets; `.gitignore` covers `.env`
- [ ] Every parameter needed for deployment is checked: each one has a line in `.env.example`, a value in secrets/`.env`, and an entry in `docs/environment.md`
- [ ] All colors / fonts / spacing come from the tokens file; no component hardcodes style values
- [ ] logo.svg and the favicon are on disk and the README reference paths are correct
- [ ] Every directory has a clear responsibility stated in the README; unused directories have been trimmed

## Follow-up handoffs

- If the requirements are still vague when the user arrives, run `/lucas-command-query` first for competitive and feasibility research, then come back and scaffold.
- Once a documentation site or technical blog project is scaffolded, use `/lucas-tech-writing` to produce the first batch of content.

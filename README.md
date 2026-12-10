# lucas-skill — Multi-Skill Workspace for Claude Code & Pi

<div align="center">
  <img src="assets/logo.svg" width="120" alt="lucas-skill logo: solid center block is the single skills/ source, four links connect hollow blocks for the symlink discovery layer" />
  <p><a href="https://lucas4ai.github.io/lucas-skill/">Live site</a> · <a href="https://github.com/lucas4ai/lucas-skill">GitHub</a></p>
</div>

This repository maintains multiple Claude Code (cc) / pi skills with a **single source + symlink discovery layer**: edit once, every consumer stays current. Skill sources live only in `skills/<category>/<name>/`; discovery layers (`.claude/skills/`, `~/.claude/skills/`) are always symlinks.

All skills follow the [Agent Skills](https://agentskills.io) open standard (the format Claude Code, Claude.ai, Codex-style agents, and pi all consume): each skill is a directory whose `SKILL.md` carries a YAML frontmatter with `name` + `description` (plus optional `license`, `compatibility`, `metadata`, `allowed-tools`), followed by Markdown instructions. All skill content is written in English for cross-agent compatibility; skill deliverables stay language-agnostic (they write in whatever language the task calls for).

```
lucas-skill/
├── skills/            # The ONLY writable source (category subdirectories)
│   ├── paper/         # Paper & research line
│   ├── writing/       # Writing & publishing line
│   ├── research/      # Research line
│   ├── dev/           # Engineering & scaffolding line
│   ├── patent/        # Patent & IP line
│   └── meta/          # Meta skills
├── .claude/skills/    # Project-level discovery layer (symlinks only)
├── scripts/
│   ├── link-project.sh     # Rebuild project-level links (recursive scan of skills/)
│   ├── link-global.sh      # Rebuild global ~/.claude/skills links
│   ├── link-pi.sh          # Register into pi (recursive auto-discovery)
│   ├── install.sh          # One-line install from GitHub (real copies into ~/.claude/skills)
│   ├── check-skill.py      # Validate every SKILL.md against the Agent Skills spec
│   └── build-site-data.py  # Generate site/data/skills.json + sync logo + plugin/ copy
├── plugin/           # Claude Code plugin marketplace distribution (generated from skills/)
├── site/              # Live site (pure static, GitHub Pages auto-deploy)
├── assets/            # Brand: logo.svg / logo-*.png
├── docs/superpowers/specs/ # Workspace design specs
└── outputs/           # Skill outputs (gitignored: lucas reflex / search reports)
```

### Skill directory layout

Every skill follows the [Agent Skills](https://agentskills.io) convention:

```
skills/<category>/<skill-name>/
├── SKILL.md          # Required: YAML frontmatter + Markdown instructions
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation loaded on demand
├── assets/           # Optional: templates, images, data files
├── prompts/          # Optional: reusable prompt fragments
└── CHANGELOG.md      # Optional: version history
```

`name` in the frontmatter always equals the directory name.

## Install & use

Pick one per scenario (details on the [live site](https://lucas4ai.github.io/lucas-skill/)):

```bash
# 1. Recommended one-liner (cc, real copy; rerun to update)
curl -fsSL https://raw.githubusercontent.com/lucas4ai/lucas-skill/main/scripts/install.sh | bash
```

```text
# 2. Plugin marketplace (cc official channel; commands carry the /lucas-skills: prefix)
/plugin marketplace add lucas4ai/lucas-skill
/plugin install lucas-skills@lucas-skill
```

```bash
# 3. pi (one command; auto-tracks remote main, updates silently)
pi install git:github.com/lucas4ai/lucas-skill
#   Local dev tryout: pi -e /path/to/lucas-skill
#   Machines already registered via link-pi.sh should NOT install again — same-name skills would double-load
```

```bash
# 4. Maintainer: clone + symlink (single-source development; Windows needs Developer Mode or WSL)
git clone https://github.com/lucas4ai/lucas-skill && cd lucas-skill
./scripts/link-project.sh   # or link-global.sh for machine-wide availability
```

After editing a skill, sync the distribution artifacts: `python scripts/build-site-data.py` (refreshes site data + the `plugin/` copy) and `python scripts/build-well-known.py` (refreshes the discovery index). CI fails deployment if either artifact is stale.

Validate every skill against the Agent Skills spec:

```bash
python scripts/check-skill.py                # all skills
python scripts/check-skill.py skills/paper/lucas-paper-search   # one skill
```

## Discovery & distribution

The repo exposes the same 19 skills through four channels, all reading from the
single `skills/` source:

| Channel | How | Notes |
|---------|-----|-------|
| **skills.sh / `npx skills`** | `npx skills add lucas4ai/lucas-skill` | The CLI scans `skills/` up to three levels deep, so `skills/<category>/<name>/SKILL.md` is discovered directly. `skills.sh.json` groups the repo page by category. A GitHub Action re-runs this registration on every push to `main`. |
| **Well-known discovery** | `https://lucas4ai.github.io/lucas-skill/.well-known/agent-skills/index.json` | The [Agent Skills discovery spec](https://github.com/cloudflare/agent-skills-discovery-rfc) v0.2.0: one `index.json` plus a `.tar.gz` per skill with a SHA-256 digest. `npx skills add https://lucas4ai.github.io/lucas-skill` discovers them this way. |
| **Claude Code plugin** | `/plugin marketplace add lucas4ai/lucas-skill` then `/plugin install lucas-skills@lucas-skill` | Commands carry the `/lucas-skills:` prefix; description-based auto-triggering is unaffected. |
| **Direct install** | `curl -fsSL https://raw.githubusercontent.com/lucas4ai/lucas-skill/main/scripts/install.sh \| bash` | Copies skills into `~/.claude/skills/` (no symlinks, so no Developer Mode needed). |

## License

Each skill declares its own license in its `SKILL.md` frontmatter. Skills without a
`license:` field, plus the repository-level content (README, scripts, site source),
are covered by the repository [LICENSE](LICENSE) (MIT). See that file for the
per-skill table.

## Site (GitHub Pages)

- **URL**: <https://lucas4ai.github.io/lucas-skill/> — three fixed tabs: landing / Skills / about (hash routing, no 404 on refresh)
- **Form**: pure static, build-free (vanilla HTML/CSS/JS + design tokens, no node dependency); CI reruns `scripts/build-site-data.py` before deploy so site data always matches the single `skills/` source
- **Local preview**: `python scripts/build-site-data.py && python -m http.server -d site 8080` → open `http://localhost:8080`
- **Deploy**: push to `main` triggers `.github/workflows/deploy.yml`; first setup requires Settings → Pages → Source = GitHub Actions

## Skill catalog

### 📄 paper — Paper & research line

Main dependency chain: **`lucas-paper-search` (search) → `lucas-pdf-parse` (parse) → `lucas-paper-read` (deep read)**

| Skill | Purpose |
|-------|---------|
| `lucas-paper-search` | Parallel multi-source literature search (arXiv / DBLP / OpenAlex / OpenReview / Semantic Scholar / Crossref / DeepXiv / Sciverse + model knowledge) |
| `lucas-pdf-parse` | PDF / image / DOCX layout restoration into structured Markdown (MinerU API, images auto-extracted, local files & URLs) |
| `lucas-paper-read` | Deep reading & critical assessment (six-dimension framework + five critical perspectives, structured reading notes) |
| `lucas-paper-polish` | Polish academic drafts: grammar & fluency, claim calibration, de-AI-tone, CN→EN rewriting |
| `lucas-paper-latex` | Polished manuscript → compilable LaTeX (translate + typeset; protects formulas/citations/macros) |
| `lucas-paper-poster` | Reading note → conference-size editable poster (60×36in, pptx export) |

### ✍️ writing — Writing & publishing line

| Skill | Purpose |
|-------|---------|
| `lucas-paper-blog` | Paper → lay developer-oriented explainer blog |
| `lucas-report-blog` | Report (event/survey/industry analysis) → readable blog post |
| `lucas-tech-writing` | Technical topic → beginner-friendly, complete tech blog with images & code |
| `lucas-style-distill` | Extract writing-style DNA (six-dimension style profile, reusable by agents) |
| `lucas-kunpeng-publish` | Kunpeng community submission compliance audit & improvement (realization, not disguise) |

### 🔍 research — Research line

| Skill | Purpose |
|-------|---------|
| `lucas-news-report` | News/hot-event multi-platform deep research, timeline + full report |
| `lucas-command-query` | Pre-project requirement research: competitors, open source, papers + feasibility plan |
| `lucas-prior-art` | Research-before-build: prior-art / ecosystem / competitor survey with an explicit reuse decision |

### 🛠️ dev — Engineering & scaffolding line

| Skill | Purpose |
|-------|---------|
| `lucas-project-scaffold` | New project scaffolding: naming, structure, README/agent files/logo, GitHub Pages CI/CD, stack picks, env-param management, optional About page |
| `lucas-domain` | Domain availability check & purchase advice (RDAP + DNS double verification, TLD fallback, ICP-filing guidance) |
| `lucas-product-site` | Static product site: landing + data + about pages, data page as single source of truth |

### 🧾 patent — Patent & IP line

| Skill | Purpose |
|-------|---------|
| `lucas-patent` | Chinese invention patent full workflow: patentability screening, paper→patent, disclosure drafting & iteration, CNIPA novelty search, A4 DOCX, full application (review / convert / search / standards / draft / iterate / export / upgrade modes) |

### 🧠 meta — Meta skills

| Skill | Purpose |
|-------|---------|
| `lucas` | Reflex meta skill: multi-dimensional analysis of session skill problems, archived per session to `./outputs/lucas/` |

## Quick start

```bash
# 1. Link into this project (.claude/skills/)
./scripts/link-project.sh

# 2. (Optional) Link globally so cc works from any directory
./scripts/link-global.sh

# 3. (Optional) Register into pi (new skills auto-discovered afterwards)
./scripts/link-pi.sh

# 4. Preview what would happen without executing
./scripts/link-project.sh --dry-run
```

Then start `cc` at the repository root and verify with the trigger phrasing in each skill's description.

## Daily workflow

```
Edit skills/<category>/<name>/SKILL.md
        │
Added / renamed / removed a directory? ──yes──→ ./scripts/link-project.sh (then ./scripts/link-global.sh if global)
        │ no
        ↓
Start a fresh cc session (mandatory when a description changed)
        ↓
python scripts/check-skill.py <skill-dir>   # keep frontmatter spec-clean
        ↓
Test one round with trigger phrasing → iterate based on behavior (back to top)
```

## Why a fresh cc session after edits

cc loads skill descriptions and routing at session start. Editing source files mid-session does not reload them; **after changing a description or adding/removing a skill, start a new cc session** for changes to take effect. Link scripts manage symlinks only — they never trigger reloads.

## Design basis

`docs/superpowers/specs/2026-07-14-lucas-skill-workspace-design.md` (Plan A)

> Legacy note: `patent-skills/`, `ResearchStudio/`, `paper_search/`, `lucas-skill/` etc. are historical directories pending consolidation under Plan A (some contain their own `.git`).

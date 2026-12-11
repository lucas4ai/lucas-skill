# Changelog

## [3.0.0] - 2026-12-10

### Changed
- Simplified from a nine-stage research orchestrator to a conversation-first quick scan: results are delivered in chat — short candidate list, one-line notes, a light adopt / extend / build suggestion, and 2–4 questions that help the user decide. No report file is written by default.
- `SKILL.md` rewritten in plain language (~70 lines); the heavy analysis machinery (quality-gate checklist, 14-rule rulebook with conflict precedence, theoretical foundations, nine-stage checklists, external-skill adapter specs, report spec) is gone — the user does the deep dive themselves when needed.

### Removed
- `references/` (8 files) and `assets/research-report.md`; `scripts/search_sources.py` is kept unchanged.

## [2.2.0] - 2026-12-09

### Added
- `references/operating-rules.md` — the full 14-rule set and rule-conflict precedence.
- `references/quality-gates.md` — the complete gate checklist and what to do when a gate fails.
- Explicit Routing table in `SKILL.md`: each situation maps to the smallest sufficient file set.

### Changed
- `SKILL.md` cut from 257 lines / 17.7KB to a lean router (five hard rules, nine-stage one-liner, routing table); the only mandatory read is now ~6.8KB instead of ~17.7KB.
- Bundled references are never auto-loaded; the model reads only the rows relevant to the current task. The workspace division-of-labor table moved to `references/skill-collaboration.md`.

## [2.1.0] - 2026-12-09

### Added
- `references/reuse-foundations.md`: the four theoretical pillars — Software Reuse (Krueger, 1992), Opportunistic Software Reuse (2020), Information Retrieval applied to reuse, Design Space Exploration — plus borrowed mechanisms and anti-patterns.

### Changed
- SKILL.md now opens with a short Foundations section and carries the gates into the core rules, nine-stage flow, and quality gates.
- Stage checklists: local reuse gate before external search; semantic concept decomposition with a PDF example; iterative retrieval loop (gap analysis → refined queries); platform capability and ecosystem-signal checks; design-space comparison before the reuse decision.
- Report spec and skeleton add local reuse gate, refinement rounds, design-space comparison table, and decision rationale sections.
- External skill registry gains the local reuse gate capability.

### Fixed
- Prior worked example no longer embeds concrete third-party findings as if verified; it now contrasts baseline-alone and provider-assisted runs with placeholders.

## [2.0.1] - 2026-12-09

### Changed
- Normalized frontmatter to the Agent Skills open standard (non-standard fields moved under `metadata`; `allowed-tools` now space-separated).
- Translated SKILL.md and bundled references to English.
- Description trimmed under the 1024-char spec limit; Chinese trigger keywords removed per the repo-wide pure-English policy; remaining bundled .md content translated.

## 2.0.0 — restructured as a self-sufficient research orchestrator

**Changed**
- Renamed `research-before-build` → `lucas-prior-art` to match workspace naming and state the
  subject (prior art), not just the timing (before build).
- Repositioned as a three-layer orchestrator: core self-capability (bundled registry script +
  host web tools) → optional external skill capacity → adapter/fusion layer. Self-sufficient
  by construction; external skills amplify segments and degrade gracefully when absent.
- `SKILL.md` slimmed to positioning, division of labor, core rules, nine-stage flow summary,
  borrowing rules, output/delivery, quality gates, handoff, reference index. Stage detail,
  source routing, safety, report editorial rules moved to `references/`.
- Frontmatter normalized to workspace convention: `version`, `author`, `user-invocable`,
  `argument-hint`, `allowed-tools`, English body with Chinese trigger phrases.
- `templates/` → `assets/` per workspace layout; report skeleton annotated with frontmatter
  fields and output path.
- Delivery and document standards aligned with workspace rules: outputs path, decision-first
  delivery message, no disclaimers, single-line paragraphs, quiet run.

**Added**
- `references/external-skills.md` — capability registry, discovery questions, provider adapter
  contract, candidate record schema, fusion/conflict handling, failure fallback ladder,
  sedimentation rules, worked example.
- `references/orchestration-stages.md` — full stage checklists (requirement brief, depth
  table, search plan, tracks A–H, ranking rubric, inspection checklists, coverage matrix,
  reuse strategies).
- `references/safety-and-licensing.md` — trust boundaries, execution limits, credential rules,
  per-layer license diligence, supply-chain risk, existing-project context.
- `references/report-spec.md` — ordering, section intent, fact/assessment/assumption labels,
  table-vs-prose rules, length by mode, style constraints.
- `references/skill-collaboration.md` retained and re-scoped to the upstream/downstream
  Research Brief contract.
- `CHANGELOG.md` and version-management section.

**Removed**
- Package `README.md` (standalone install instructions conflict with the single-source
  workspace; install path is owned by `scripts/link-*.sh`).
- Self-contained `metadata.author: OpenAI` / duplicate mission prose now covered by the
  structured layers.

**Kept**
- `scripts/search_sources.py` (stdlib-only registry search: GitHub, GitLab, HF models and
  datasets, arXiv, OpenAlex, Crossref, PyPI, npm), with a coverage note about what it cannot
  reach.

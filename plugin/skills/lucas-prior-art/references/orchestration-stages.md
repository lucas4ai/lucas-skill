# Orchestration Stages — Detailed Guidance

Full checklists for the nine stages summarized in `SKILL.md`. Use the section you are
executing; do not treat this file as a script to run end to end.

## Stage 1 — Requirement normalization

Internal requirement brief:

- **Goal** — what outcome does the user want?
- **Capabilities** — what must the system do?
- **Subproblems** — which independent technical problems are involved?
- **Inputs / outputs** — formats, interfaces, data, runtime behavior.
- **Constraints** — language, platform, budget, latency, accuracy, scale, offline use,
  privacy, deployment, license / commercial use.
- **Existing context** — current repository, stack, architecture, dependencies, prior
  decisions, user-supplied artifacts.
- **Success criteria** — how a candidate solution will be judged.

Tag every item `user_explicit`, `upstream_derived` or `agent_assumption`. Do not expand
scope because an adjacent technology looks interesting. If two requirements conflict,
surface the conflict instead of silently picking one.

**Local reuse gate (before any external search):** inspect the repository (modules, tests,
lockfiles, configs, prior results), the installed tools/skills catalog and any existing
approved implementation. If a local result already meets the requirement, reuse or repair
it and go to Stage 8 with a short note; if only a specific gap remains, do a targeted
lookup; open broader research only for a new dependency, new mechanism, uncertain external
fact or design decision. Then decompose the requirement into 3–10 searchable concepts
(see `reuse-foundations.md` §3).

## Stage 2 — Research depth

| Mode | Use when | Minimum work |
|---|---|---|
| Quick | Small feature, well-known problem | 1–2 high-yield source types; inspect 2–3 candidates |
| Standard | New module, integration, library choice | 3–5 relevant source types; inspect 3–7 candidates |
| Deep | New algorithm, research system, product | All relevant tracks; deep inspection of leaders; alternatives compared |
| Ecosystem | Landscape / competitor / prior-art study requested | Map categories, products, projects, papers, communities, gaps |

Select sources by problem shape, not by category checklist: model-centric work needs model
hubs and papers; SaaS discovery needs product directories and user communities; low-level
code reuse needs repository and code search.

## Stage 3 — Search plan

Decompose into 3–10 concepts. Per concept prepare exact phrases, canonical terminology,
synonyms and alternate spellings, likely library/package names or algorithm families,
input/output and implementation-specific terms, and negative terms to exclude noise.

Concept decomposition is semantic, not a copy of the user's sentence. Example: "extract
text, images, lines and tables from PDF with coordinates" becomes PDF content extraction,
PDF operator parsing, text bounding-box extraction, vector graphics extraction, table
structure recognition and PDF object geometry. Each concept can produce several queries;
term discovery in the first pass feeds the next one.

Query styles to mix:

- **Problem** — "how to solve X"
- **Capability** — "tool / library that does X"
- **Implementation** — "X implementation", "X source code", "X GitHub"
- **Architecture** — "X architecture", "X pipeline", "X design"
- **Evaluation** — "X benchmark", "X comparison", "X limitations"
- **Alternative** — "X alternative", "X replacement", "X lightweight"

Search in the terminology the relevant community uses — usually including English terms
for globally distributed projects — and search both exact phrases and broader concepts.
One broad natural-language query is not a search.

## Stage 4 — Discovery tracks

Route with `references/source-matrix.md`.

**A. Products and services** — commercial products, hosted APIs, platforms, SaaS;
directories, vendor docs, pricing, feature pages, changelogs. Determine whether a product
solves the whole problem or only a workflow segment.

**B. Open-source projects and repositories** — GitHub, GitLab, Codeberg, project sites.
Search names, descriptions, topics, READMEs, examples, releases, commits, contributors,
issues, PRs, discussions. Look for end-to-end systems and for reusable components.

**C. Source code and packages** — code search, package registries, SDKs, plugins, CLIs.
Search concrete functions, classes, operators, protocols, data structures, patterns.
Prefer maintained packages with tests, docs and a release history.

**D. Papers and technical research** — arXiv, OpenAlex, Semantic Scholar, Crossref, ACL
Anthology, proceedings, publisher pages, institutional repositories. Identify foundational
work, recent work, surveys, and papers with usable code. Verify title, authors, year,
venue, DOI/arXiv ID and code link on the primary source.

**E. Models and datasets** — Hugging Face Hub and domain registries. Inspect model and
dataset cards, weights, inference code, training code, benchmark conditions, languages /
modalities, licenses, hardware needs, limitations. A checkpoint is not a method and not an
application.

**F. Communities and practitioner knowledge** — Stack Overflow, Reddit, Hacker News,
GitHub Issues/Discussions, project forums, mailing lists, blogs. Use them for failure
modes, integration pain, workarounds, adoption experience, maintenance worries. Anecdotes
stay anecdotal; seek corroboration.

**G. Standards and official documentation** — specs, RFCs, standards bodies, vendor docs,
API references, compatibility matrices, security advisories, release notes. Preferred for
normative behavior.

**H. Benchmarks and evaluations** — official benchmarks, reproducible evaluations,
leaderboards, test suites, independent comparisons. Compare under equivalent dataset,
metric, hardware, version and settings; flag incomparable or self-reported numbers.

**Iterative retrieval loop** (skip in Quick mode): after the first pass, ask which
subproblems still have no credible candidate and which results are unreliable; generate
new queries from the terminology you just learned and target exactly those gaps; repeat
until the gaps are explained or the depth budget is reached. Log the concepts, queries and
refinement rounds in the report's research-scope section.

**Platform capability check** when a platform is involved: read its current changelog and
product catalogue instead of trusting training data; a feature that appears missing may
have shipped recently.

**Ecosystem signals** (community track): plugin directories, most-upvoted issues, reviews
and migration guides reveal unmet needs and integration pain more reliably than feature
lists; use them to identify gaps competitors left open.

Registry discovery can be batched:

```bash
python scripts/search_sources.py "pdf table extraction" --sources github,arxiv,pypi --limit 5
python scripts/search_sources.py "speech diarization" --sources all --json
```

The script covers public JSON/Atom endpoints only; products, general web, code snippets,
standards and communities still need host web search, fetch or browser tools.

## Stage 5 — Deduplicate and rank

Merge duplicate repositories, forks, renamed projects, mirrors, papers and products. Keep
the canonical upstream; note a fork only when it carries meaningful changes.

Qualitative rubric (never invent numeric precision):

- Functional fit — exact, partial, adjacent.
- Technical fit — language, framework, interfaces, data formats, runtime.
- Completeness — component, library, toolkit, reference implementation, end-to-end.
- Evidence — tests, examples, docs, benchmarks, real usage.
- Maintenance — recent meaningful activity, releases, issue response, compatibility.
- Extensibility — modularity, APIs, architecture, customization.
- Operational fit — performance, hardware, deployment, privacy, offline support.
- Legal fit — code license, model license, dataset terms, dependency licenses.
- Adoption signals — users, contributors, citations, community discussion.

Prefer strong functional fit with verifiable implementation over popularity.

## Stage 6 — Candidate inspection

**Repository** — README and site; directory structure and key source files; install and
minimal working example; tests, CI, examples, demos, benchmarks; latest meaningful
release/commit and compatibility; open and closed issues/PRs for known limitations;
license file and dependency licenses; security advisories and suspicious install/build
behavior.

**Product** — official feature docs and API; pricing and usage limits; data handling,
privacy, deployment, export, lock-in; integration path and maturity.

**Paper** — abstract, method, experiments, ablations, limitations; code/weights/dataset
availability; reproducibility; whether the task matches the user's setting.

**Model / dataset** — card, license, intended use, limitations; inference/training
examples, dependencies, hardware, language/domain coverage; benchmark provenance and
contamination concerns.

**Community** — repeated complaints and recurring workarounds; unanswered issues, breaking
changes, migration pain; evidence of real use rather than promotion.

Inspection depth labels: `metadata-only`, `README/docs`, `source-inspected`,
`locally-tested`. Never write `source-inspected` after reading only a README or a snippet.

## Stage 7 — Requirement coverage matrix

| Requirement / subproblem | Candidate asset | Coverage | Gap | Reuse action |
|---|---|---|---|---|
| Capability A | Project X | Full / partial / none | Gap description | Adopt / extend / combine / learn / build |
| Capability B | Library Y | Partial | Missing feature | Extend |
| Capability C | Paper Z | Conceptual | No implementation | Learn / implement |

Look for composition opportunities across product/framework orchestration, low-level
library, model inference, algorithmic paper, and community workaround. Before recommending
a composition, check interface compatibility, license compatibility, runtime constraints and
duplicated responsibilities.

## Stage 8 — Reuse decision

- **ADOPT** — use an existing product/library/project as-is.
- **CONFIGURE** — meet the requirement through configuration or supported extension.
- **EXTEND** — fork or build a focused extension around an existing project.
- **COMPOSE** — combine multiple compatible components.
- **PORT** — adapt an implementation to another language, framework or runtime.
- **LEARN** — borrow architecture, algorithm, data representation or lessons, no direct
  code reuse.
- **BUILD** — implement from scratch because no suitable asset exists or constraints make
  reuse unsuitable.

For each decision state: why this strategy fits; what is reused and what remains to build;
expected integration and maintenance cost; main technical/legal/security risks; what
evidence would change the decision.

**Design space exploration before the decision:** list the viable regions (hosted API,
library as-is, configure, extend/wrap, compose, port/learn, build) and compare the two or
three that could plausibly work on performance, complexity, development cost,
maintainability, applicability to the stated constraints, plus license/security risk.
Show why the winner fits **this** requirement. A single-option recommendation is a
defect except in Quick mode.

Phrase negative results precisely: "No suitable candidate was found in the sources and
queries searched" — not "nothing exists".

## Stage 9 — Report and hand off

Structure per `assets/research-report.md`, editorial rules per `references/report-spec.md`.
Always include requirement interpretation and assumptions, search scope and date, strongest
products/projects/assets, deep analysis of the leaders, the requirement coverage matrix, the
reuse decision with recommended architecture, gaps needing new implementation, license /
security / maintenance / compatibility risks, next steps and source links, plus a short
"what I would build" section.

Keep it decision-oriented: strongest recommendation first, not a long unranked list.

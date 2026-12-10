# Source Matrix — lucas-prior-art

Routing map, not a mandatory checklist. Search only the sources relevant to the task, and
verify important claims on primary sources. Rows marked _(script)_ can be batched with
`scripts/search_sources.py`; the rest need host web search, fetch or browser tools.

| Asset class | Discovery sources | What to inspect | Typical query patterns |
|---|---|---|---|
| Open-source repositories _(script: github, gitlab)_ | GitHub, GitLab, Codeberg, project sites | README, source tree, releases, commits, tests, issues, license | `"<concept>" github`, `"<concept>" implementation`, `"<feature>" repo` |
| Source code | GitHub code search, Sourcegraph, grep.app, repository-local search | Functions, classes, call sites, algorithms, tests | `"<API/class/function>"`, `"<algorithm>" implementation` |
| Packages / SDKs _(script: pypi, npm)_ | PyPI, npm, crates.io, Maven Central, NuGet, RubyGems, Go packages | Version, dependencies, downloads, changelog, API, license | `"<capability>" package`, `"<framework>" plugin` |
| Products / SaaS | Official product sites, Product Hunt, G2, Capterra, AlternativeTo | Features, API, pricing, export, privacy, deployment, lock-in | `"<workflow>" software`, `"<product category>" tool` |
| AI models _(script: hf-models)_ | Hugging Face Hub, ModelScope, provider model catalogs | Model card, weights, inference code, license, hardware, evals | `"<task>" model`, `"<domain>" pretrained model` |
| Datasets _(script: hf-datasets)_ | Hugging Face Datasets, academic repositories, Papers with Code links, Zenodo | Dataset card, schema, license, splits, provenance, benchmark protocol | `"<task>" dataset`, `"<domain>" benchmark dataset` |
| Papers _(script: arxiv, openalex, crossref)_ | arXiv, OpenAlex, Semantic Scholar, Crossref, ACL Anthology, IEEE/ACM/Springer proceedings | Method, experiments, ablations, limitations, code, DOI | `"<problem>" survey`, `"<method>" paper`, `"<task>" benchmark` |
| Community | Stack Overflow, Reddit, Hacker News, GitHub Issues/Discussions, forums | Repeated pain points, workarounds, adoption reports, unanswered bugs | `"<project>" issues`, `"<tool>" problems`, `"<workflow>" experience` |
| Standards / docs | RFC Editor, W3C, IETF, ISO/IEC pages, vendor docs, official manuals | Normative behavior, compatibility, supported APIs, security notes | `"<protocol>" specification`, `"<library>" official docs` |
| Benchmarks | Papers, official leaderboards, MLCommons, benchmark repos | Dataset/version, metrics, hardware, reproducibility, baselines | `"<task>" benchmark comparison`, `"<model>" evaluation` |

## Provider-specific cautions

- **GitHub/GitLab:** stars and forks are snapshots and can be gamed. Check recent
  releases, commits, tests, issue quality, and the actual implementation.
- **Sourcegraph/grep.app:** code search results may be snippets without project context.
  Open the repository and inspect surrounding code and license.
- **Hugging Face/ModelScope:** model availability does not imply permissive use.
  Check model, dataset, and code licenses separately.
- **arXiv:** a preprint is not necessarily peer reviewed. Check later conference/journal
  versions and corrections.
- **Papers with Code:** useful for discovery, but code links and benchmark pages can be
  stale. Verify the repository and paper directly.
- **Product directories:** listings and reviews may be sponsored, stale, or incomplete.
  Verify features and pricing on the vendor's official site.
- **Reddit/Hacker News/forums:** useful for real-world experience, not authoritative
  proof. Seek repeated reports and corroboration.
- **Package registries:** package existence does not establish security or suitability.
  Check maintainers, release history, dependency tree, advisories, and install scripts.

## Search expansion patterns

For each core concept, try combinations of:
1. Canonical term + `open source`.
2. Canonical term + `GitHub` / `GitLab`.
3. Canonical term + `library` / `SDK` / `API`.
4. Canonical term + `paper` / `survey` / `benchmark`.
5. Canonical term + `model` / `dataset` / `pretrained`.
6. Canonical term + `alternative` / `comparison` / `limitations`.
7. Canonical term + `issues` / `discussion` / `experience`.
8. Input/output format + implementation (e.g. `PDF operator parser coordinates`).
9. Known algorithm + implementation / reproduction / code.
10. Subproblem + framework/language (e.g. `table structure recognition PyTorch`).

## Evidence labels

- **Primary:** official repository, source code, official docs, paper, model/dataset card,
  standard, vendor feature/pricing page.
- **Secondary:** independent review, technical article, benchmark analysis.
- **Community:** issue, discussion, forum, Q&A, social thread.
- **Unverified:** search snippet, copied listing, inaccessible source.

Prefer primary evidence for factual claims. Use secondary/community sources to expose
trade-offs and real-world failure modes.

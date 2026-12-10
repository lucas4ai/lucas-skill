# Reuse Foundations — Why the Workflow Looks Like This

This file is the theoretical core of `lucas-prior-art`. It explains the four principles behind the nine-stage flow; `SKILL.md` carries the short version, and `orchestration-stages.md` carries the execution checklists. When a stage feels mechanical, come back here to recover its purpose.

## 1. Software Reuse (Krueger, 1992, ACM Computing Surveys)

Systems can be assembled from existing software assets instead of being written from zero. The reusable unit is not only code:

| Asset class | Concrete forms | Where it shows up in this workflow |
|---|---|---|
| Source code and snippets | functions, utilities, glue code, examples | code search, repository inspection |
| Components and third-party libraries | SDKs, packages, frameworks, plugins | registries, package ecosystems |
| Algorithms and models | implementations, checkpoints, inference code | papers, model hubs |
| Architectural designs | patterns, reference architectures, layouts | papers, docs, proven systems |
| Complete open-source projects | end-to-end systems with tests and releases | repository track, compose decisions |

Operational consequence: **search the asset class, not just the product name**. A system may be absent while its parser, model or architecture is exactly what the task needs. The coverage matrix must show which asset class covers which requirement, and "no product found" is never evidence that no reusable asset exists.

## 2. Opportunistic Software Reuse (2020)

Field studies of developers show that reuse is opportunistic: people discover assets that were **not designed for the current project**, evaluate them in context, and combine them. The observed loop is:

1. See what other developers are actually using for the problem (community track, real repos, issues, discussions).
2. Bring the findings back into the shared decision (the report and Research Brief are that artifact).
3. Decide against the actual constraints of this project, not against generic quality.
4. If an asset does not fit, extend it or build the missing part — reuse is a decision, not an installation.

Operational consequence: **an asset is a candidate until its fit is tested**. Track where an idea was picked up from (`upstream_derived`), test interface/license/runtime compatibility before composing, and never equate "widely used elsewhere" with "fits here". A partial match that can be wrapped is often worth more than an exact-looking match with incompatible terms.

## 3. Information Retrieval applied to software reuse

Matching a requirement to existing assets is a retrieval problem, not a string-search problem. A user statement such as "extract text, images, lines and tables from PDF with coordinates" must be decomposed into semantic concepts before searching:

- PDF content extraction
- PDF operator parsing
- Text bounding box extraction
- Vector graphics extraction
- Table structure recognition
- PDF object geometry

Each concept gets exact phrases, canonical terminology, synonyms, package/algorithm names and negative terms; retrieval combines keyword-style registry queries with semantic/web search. One natural-language query is not coverage.

Iterative retrieval loop (borrowed from iterative/deep search practice):

1. **Decompose** the requirement into concepts and subproblems.
2. **Initial retrieval** across the relevant tracks with several query styles.
3. **Gap analysis** — which subproblems have no credible candidate, which results are unreliable?
4. **Refined search** — new queries targeting exactly those gaps, using terminology learned from the first pass.
5. **Stop** when gaps are explained or depth budget is reached; record what remained unknown.

Operational consequence: search plans are written before searching, revised after the first pass, and the report records the concepts and queries actually used.

## 4. Design Space Exploration

For one requirement there is a spectrum of solutions, and the job is to compare it rather than pick the first hit:

| Region | Shape | Typical fit |
|---|---|---|
| Hosted API / product | call a service | speed, no infra; privacy, cost, lock-in |
| Library as-is | integrate one package | exact fit, permissive terms |
| Configure | supported options and extensions | requirement within product design |
| Extend / wrap | thin layer over a good foundation | partial fit, isolated gap |
| Compose | two or three compatible components | no single asset covers all subproblems |
| Port / learn | adapt architecture or algorithm | right idea, wrong language/runtime |
| Build | clean-room implementation | no suitable asset, or constraints forbid reuse |

Compare viable regions on performance, complexity, development cost, maintainability, applicability to the stated constraints, plus license/security risk. Show at least two real alternatives before recommending one, and justify why the chosen region wins for **this** requirement. A single-option recommendation is a report defect, except in Quick mode where the comparison may be one sentence.

## How the four principles map to the stages

| Principle | Stages it drives |
|---|---|
| Software Reuse | 1 (asset-class inventory), 4 (tracks), 7 (coverage matrix) |
| Opportunistic Reuse | 1 (local reuse gate), 5 (fit over popularity), 8 (extend vs build) |
| Information Retrieval | 1 (concept decomposition), 3 (query plan), 4 (iterative refinement) |
| Design Space Exploration | 8 (decision), 9 (alternatives and recommendation) |

## Borrowed mechanisms (not dependencies)

- **Local reuse gate** (search-first): before external research, inspect the local repository, installed tools/skills and prior results; if an approved local implementation already meets the need, reuse or repair it and skip broad search. This skill's Stage 1 and Stage 2 implement the gate.
- **Research gate** (search-first): broad external research is triggered by a new dependency, new mechanism, uncertain external fact or a design decision — not by every small fix. Small tasks get Quick mode, not a full report.
- **Ecosystem signals** (deep-research): plugin directories, most-upvoted issues, reviews and migration guides reveal unmet needs and integration pain more reliably than feature lists. They belong in the community track.
- **Platform capability check** (deep-research): when a platform is involved, read its current changelog and product catalogue instead of trusting training data; a feature that seems missing may have shipped recently.
- **Living brief** (deep-research): start the report early and update it as evidence arrives; it is the artifact handed to the next stage, not paperwork produced at the end.

## Anti-patterns

- Jumping to code without checking local implementations or registries.
- Treating one broad natural-language query as coverage.
- Reporting "nothing found" when a search channel was unavailable; say what was not searched.
- Blind installation: adopting a popular asset without checking fit, license or maintenance.
- Over-customizing a library until its benefits are lost; dependency bloat for one feature.
- First-result bias: recommending a single option without exploring the design space.
- Forced discovery: running full research for a routine fix already covered locally.
- Inventing citations, metrics or capabilities to make a weak candidate look strong.

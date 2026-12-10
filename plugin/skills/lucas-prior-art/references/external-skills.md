# External Skill Capability Registry & Adapter

This skill must stay complete and runnable on its own. Other installed skills are
**optional capability providers**: they deepen a segment of the research, they never gate
it.

## 1. Two-layer rule

- **Baseline (always):** bundled `scripts/search_sources.py`, host web search / fetch /
  browser, repository and local-file inspection, evidence normalization.
- **Amplifier (optional):** another skill that is clearly better at one segment.

A run is valid when every segment is covered by the baseline, even if no amplifier exists.
A run is invalid when it stalls waiting for an amplifier, or when it claims amplification
that never happened.

## 2. Capability registry

Keep this table current — it is the only place where external providers are described.
Rows are capabilities, not hard-coded steps; the "provider" column is a candidate, and a
missing provider never removes the capability.

| Capability | What it produces | Self baseline | Candidate providers (workspace) |
|---|---|---|---|
| Local reuse gate | existing implementations, prior results, installed tool/skill catalog | repo inspection + installed-skill catalog | repo-local agents, `find-skills` |
| Repository / package discovery | candidate list with metadata, license, activity | `scripts/search_sources.py` + web search | `lucas-command-query` (product-side survey) |
| Code-internals analysis | architecture, key modules, dependency and interface reality | clone/read files + repo inspection | host code-search / repo agent skills |
| Paper method analysis | method, experiments, limitations, reusable algorithm | arXiv / OpenAlex abstracts + full-text fetch | `lucas-paper-search`, `lucas-pdf-parse` → `lucas-paper-read` |
| Document parsing | layout-faithful Markdown, tables, figures, formulas | web fetch / provided text | `lucas-pdf-parse` |
| Product & market survey | commercial products, pricing, user complaints, positioning | web search + vendor sites + review sites | `lucas-command-query` |
| Dataset suitability | schema, license, splits, provenance, contamination | HF dataset API + dataset cards | domain dataset skills |
| Patent / novelty search | patent families, claims, novelty risks | web search on patent databases | `lucas-patent` (novelty search) |
| Alerting on evidence quality | second opinion on a reuse decision | own quality gates | review-style skills |

Entry format for adding a provider:

```
capability: <segment>
provider: <registered skill name or tool name>
strength: <what it does better than baseline>
contract: <input shape → output shape it accepts/returns>
fallback: <what to do when unavailable>
seen_working: <YYYY-MM-DD, one line of evidence>
```

Add a row only after it actually helped. Never invent a provider name.

## 3. Capability discovery before borrowing

Answer these five questions in order; stop at the first "no".

1. Does the task have a segment the baseline covers only shallowly?
2. Is there a registered provider whose strength matches that segment?
3. Is that provider actually callable in this host (installed, permitted, able to take the
   input)?
4. Would borrowing cost less than the baseline pass it replaces (call overhead, context,
   failure risk)?
5. Can its output be normalized into a candidate record without losing source and date?

Yes to all → borrow. Otherwise run the baseline and record the coverage limitation.

## 4. Adapter contract

**Input to a provider** — a compact brief, never the whole conversation:

```
segment: <one capability from the registry>
question: <the single thing to answer>
artifacts: <urls / local paths / ids already gathered>
constraints: <license, language, runtime limits that matter here>
output_wanted: <candidate records, or a judgment on named candidates>
```

**Output expected back** — normalize immediately into the shared record:

```yaml
- name: <asset name>
  type: repository | package | paper | model | dataset | product | standard
  url: <canonical link>
  provider: <skill/tool that produced it, or "self">
  summary: <what it does, one or two sentences>
  fit: exact | partial | adjacent
  inspection_depth: metadata-only | README/docs | source-inspected | locally-tested
  license: <spdx or terms> | unknown
  maintenance: <evidence + date> | unknown
  confidence: high | medium | low
  retrieved_at: <ISO date>
```

If the provider returns prose, extract these fields by reading it — do not copy the prose
into the report verbatim.

## 5. Fusion and conflict

- **Union, not replacement.** A provider augments the baseline candidate set; it does not
  delete baseline findings.
- **One asset, one row.** Merge duplicates across providers by canonical URL or name, keep
  the highest inspection depth and note who inspected what.
- **Conflicts stay visible.** Divergent stars, license, activity or capability claims →
  show both, prefer primary and most recent evidence, mark unresolved as `uncertain`.
- **Evidence level travels with the claim.** A provider's assertion is not primary evidence
  unless the provider cites or shows the primary source.
- **Attribute.** In the coverage section, list which segments used which provider.

## 6. Failure fallback ladder

1. Provider call fails or is unavailable → retry once with a narrower question.
2. Still failing → run the baseline for that segment (script + web + primary sources).
3. Baseline also limited → state the limitation in the coverage section and, if it changes
   the decision, in the decision's risk list.
4. Decision rests on the limited segment → mark confidence `low` and name the evidence that
   would settle it.

Never block the whole run on one segment, never silently downgrade without saying so, and
never fabricate the missing capability.

## 7. Sedimentation

When a provider repeatedly covers a segment well: add or update its registry row, note the
date and a one-line example, and mention it in the reference index only if it changed the
flow. Sedimentation is documentation, not a new hard dependency — the baseline column must
stay valid for a host where that provider does not exist.

## 8. Worked example

Goal: a PDF table-extraction service, with no external skills installed. The example
demonstrates the orchestration **shape** only — every cell is filled by that run's own
searches and inspection; nothing here is a research result to copy.

| Segment | Baseline (this run, alone) | Same run with providers available |
|---|---|---|
| Candidate projects | script + web search → repo and package candidates, all `metadata-only` | one more product-side pass borrowed from `lucas-command-query` |
| Paper method | arXiv / OpenAlex + full-text fetch → one method lead, `README/docs` depth | `lucas-pdf-parse` → `lucas-paper-read` lift it toward `source-inspected` |
| Code internals | read repo trees and inference code directly → partial picture | code-analysis provider deepens the key modules |
| Dataset | HF datasets → candidates, cards skimmed | dataset provider verifies provenance and splits |
| Decision | COMPOSE (detection model + rule-based library + own post-processing), confidence `medium`, inspection gaps named in coverage | same decision, higher inspection depth, confidence `high` |

Read the two columns as one finding: providers did not change the decision, they raised
inspection depth and confidence and shrank the named gaps — which is exactly what an
amplifier is for. Either column is a valid, complete run; the report's coverage section
states which column actually happened.

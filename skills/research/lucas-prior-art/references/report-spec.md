# Report Specification

Editorial rules for the deliverable. The skeleton lives in `assets/research-report.md`;
write the report in the user's language — these rules are language-neutral.

## Ordering: decision first

The reader should be able to stop after the first screen and still know what to do:

1. Recommended strategy and the best candidate(s), with the one-line reason.
2. What is reused, what is built, what it costs.
3. Then the evidence that supports it.

Never open with methodology, search-log detail, or an unranked candidate list. Methodology
belongs in the coverage section; the candidate list follows the recommendation.

## Section intent

| Section | What it must answer |
|---|---|
| Recommendation | What should we do, with what, and why |
| Requirement interpretation | What the user actually needs, including marked assumptions and decomposed concepts |
| Local reuse gate | What already existed locally (repo, tools, prior results) and whether external research was warranted |
| Research scope | What was searched, when, what was not available; concepts, queries and refinement rounds |
| Candidate shortlist | Which assets matter, at what inspection depth |
| Deep analysis | What the leaders really do, evidence inspected, reusable parts |
| Coverage matrix | Which requirement is covered by whom, and what is missing |
| Alternatives | What the rejected design-space regions (API / library / configure / extend / compose / port / build) would cost and risk |
| Decision rationale | Why the winner fits this requirement and its constraints, not just its popularity |
| Proposed architecture | Reused vs newly written components and their interfaces |
| Risks | License, security, maintenance, lock-in, performance, unknowns |
| Implementation plan | Ordered next actions that reduce uncertainty first |
| References | Canonical links with access dates and the claim each supports |
| Confidence and gaps | What is certain, inferred, unverified, and what would flip the call |

Drop a section only when it is genuinely empty for the chosen mode — a Quick note may
compress several into a paragraph, but it must still state the decision, the asset, the
gap and the risk.

## Fact, assessment, assumption

- **Fact** — inspected on a primary source; cite it.
- **Assessment** — your judgment from the evidence; phrase it as judgment ("reads as",
  "the issue history suggests").
- **Assumption** — a constraint you filled in; mark it and say what would confirm it.
- **Unknown** — write `unknown` or `uncertain`; never a plausible placeholder.

Popularity numbers, prices, benchmark results and maintenance claims always carry a date.

## Evidence integrity

- Label inspection depth per candidate (`metadata-only`, `README/docs`,
  `source-inspected`, `locally-tested`); never overstate it.
- Do not infer capabilities from a project name, a tagline or a search snippet.
- Do not conflate a paper's method, a model checkpoint, a dataset and a runnable project.
- Negative results are phrased as scope: "no suitable candidate was found in the sources
  and queries searched".
- When sources conflict, show both and say which one you trust and why.

## Tables vs prose

Tables are for comparable facts: the shortlist, the coverage matrix, the alternative
comparison, and the design-space comparison. Everything that requires a reason — why a
candidate wins, what the integration pain is, how two components interact — is prose. Do
not turn the report into a filled-in form with one sentence per cell.

## Length by mode

- **Quick** — a few paragraphs plus a short candidate list; the decision is the point. The
  local reuse gate and the design-space comparison may be one sentence each.
- **Standard** — shortlist table, three to five short candidate analyses, coverage matrix,
  decision, next steps.
- **Deep** — full report: deep analysis of each leader, alternatives, architecture, risk
  register.
- **Ecosystem** — add the landscape map: categories, players per category, crowding,
  obvious gaps; the decision may be "the gap is here, enter at this point".

Scale with the stakes, not with the number of search hits.

## Style

- Active, concrete, no filler: "Camelot handles lattice tables, breaks on scans" beats
  "Camelot provides a comprehensive solution for table extraction".
- No hype adjectives, no marketing tone, no hedging clutter — one hedge where the evidence
  is thin.
- Each paragraph and each list item on a single source line; no wrapping mid-sentence.
- Links inline or in the references section; never a bare "see above".
- No disclaimers or closing notes ("AI-generated", "for reference only", "feedback
  welcome"). Limits of the evidence stay in the sentence that makes the claim; sourcing is
  carried by the references section.

## Delivery message

Path + decision + strongest candidate + the single most important unknown + one handoff
line. Do not paste the report body, do not summarize every section, do not narrate how the
research was performed.

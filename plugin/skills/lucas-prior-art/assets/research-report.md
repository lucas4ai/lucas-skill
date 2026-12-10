# Technical Discovery Report

> Skeleton for `./outputs/lucas-prior-art/{slug}/{YYYYMMDDHHmmss}_{slug}.md`.
> Fill in the user's language; keep the ordering and drop nothing silently.
> Editorial rules: `references/report-spec.md`.

```yaml
---
title:
topic:
mode: quick | standard | deep | ecosystem
decision: ADOPT | CONFIGURE | EXTEND | COMPOSE | PORT | LEARN | BUILD
candidate_count:
generated_at:
generator: lucas-prior-art
uncertain_count:
---
```

# <Topic> — Prior-Art Research and Reuse Decision

## Recommendation

- **Strategy:** ADOPT / CONFIGURE / EXTEND / COMPOSE / PORT / LEARN / BUILD
- **Best candidate(s):**
- **Why this path:**
- **Reused vs newly built:**
- **Cost and main risk:**
- **Next action:**

## Requirement interpretation

- Goal:
- Required capabilities:
- Subproblems:
- Inputs / outputs:
- Constraints:
- Existing project context:
- Assumptions (`agent_assumption`):
- Search concepts decomposed from the requirement:
- Success criteria:

## Local reuse gate

- Repo / installed tools / prior results inspected:
- Decision: local reuse / targeted lookup / broader research (reason):

## Research scope

- Mode: Quick / Standard / Deep / Ecosystem
- Search date:
- Sources searched:
- Providers used / unavailable (`external-skills.md` segments):
- Not searched, and why:
- Search concepts and representative queries:
- Refinement rounds and what they targeted:

## Candidate shortlist

| Rank | Candidate | Type | Primary link | Fit | Inspection depth | License | Maintenance | Verdict |
|---:|---|---|---|---|---|---|---|---|
| 1 | | repository / package / paper / model / dataset / product / standard | | exact / partial / adjacent | metadata-only / docs / source-inspected / locally-tested | | | |

## Deep analysis

### <Candidate 1>

- What it does:
- Relevant capabilities:
- Architecture / implementation:
- Evidence inspected (links, date, depth):
- Strengths:
- Limitations:
- Maintenance / compatibility:
- License / usage terms:
- Integration effort:
- Risks:
- Reusable parts:

### <Candidate 2>

## Requirement coverage matrix

| Requirement | Candidate asset | Coverage | Remaining gap | Action |
|---|---|---|---|---|
| | | full / partial / none | | adopt / extend / compose / learn / build |

## Design space exploration

| Region | Plausible option(s) | Performance | Complexity / cost | Maintainability | Applicability / risk | Verdict |
|---|---|---|---|---|---|---|
| Hosted API | | | | | | |
| Library as-is / configure | | | | | | |
| Extend / compose | | | | | | |
| Port / learn / build | | | | | | |

Why the winning region fits **this** requirement:

## Alternatives and trade-offs

| Approach | Advantages | Disadvantages | Cost / risk | Fit |
|---|---|---|---|---|
| Existing product | | | | |
| Existing open-source project | | | | |
| Compose components | | | | |
| Custom implementation | | | | |

## Proposed architecture

Components, data flow, interfaces, and the boundary between reused and newly written code.
Diagram only when it carries information a paragraph cannot.

## Risks and due diligence

- Code license:
- Model license:
- Dataset / training-data terms:
- Dependency and supply chain:
- Privacy / data handling:
- Maintenance / bus factor:
- Performance / hardware:
- Vendor lock-in:
- Unknowns:

## What I would build

Short, concrete: the smallest architecture that uses the recommended assets, in build order.

## Implementation plan

1.
2.
3.

## References

| Source | Type | Accessed | Supports |
|---|---|---|---|
| | primary / secondary / community | YYYY-MM-DD | |

## Confidence and gaps

- High confidence:
- Inferences:
- Unverified / uncertain:
- Evidence that would change the decision:

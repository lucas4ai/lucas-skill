# Skill Collaboration Contract

lucas-prior-art remains one skill. This document defines optional upstream and downstream
handoffs with other skills or agents. It does not require those skills to exist, nor does
it create separate skills inside this package.

For capability-level borrowing (registry, adapter, fusion, fallback), see
`external-skills.md`. This file covers the structured context exchanged at the boundaries
of a research run.

## Position in a larger workflow

Recommended order:

1. Brainstorming / ideation (optional)
2. Requirement clarification / specification (optional)
3. Product discovery / user research (optional)
4. **lucas-prior-art**
5. Architecture design (optional)
6. Implementation planning (optional)
7. Coding / implementation (optional)
8. Testing / evaluation (optional)

The host orchestrator may skip stages that are unnecessary. If the user starts with a
clear implementation request and no upstream skill is available, this skill normalizes
the requirements itself and continues.

## Upstream input contract

Accept context from upstream skills as ordinary structured text or JSON. Suggested
shape:

```json
{
  "workflow_context": {
    "upstream_skills": ["brainstorming", "requirement-analysis"],
    "user_goal": "Build ...",
    "problem_statement": "...",
    "target_users": ["..."],
    "functional_requirements": ["..."],
    "nonfunctional_requirements": ["..."],
    "constraints": {
      "languages": ["Python"],
      "platforms": ["Linux"],
      "deployment": ["self-hosted"],
      "commercial_use": true,
      "privacy": "local data must not be uploaded"
    },
    "acceptance_criteria": ["..."],
    "existing_stack": ["..."],
    "open_questions": ["..."],
    "assumptions": ["..."]
  }
}
```

Do not require every field. Preserve the source of each requirement:
- `user_explicit`: directly stated by the user.
- `upstream_derived`: produced by an upstream skill.
- `agent_assumption`: inferred by this skill.

If key requirements conflict, surface the conflict rather than silently choosing one.
Do not redo brainstorming or requirement elicitation when upstream output is already
clear and sufficient. Validate it briefly, then research.

## Downstream output contract

Return a portable **Research Brief**. Suggested shape:

```json
{
  "research_brief": {
    "skill": "lucas-prior-art",
    "version": "2.0.1",
    "research_mode": "standard",
    "requirement_summary": "...",
    "search_coverage": {
      "searched": ["GitHub", "Hugging Face", "arXiv"],
      "not_searched": ["private package registries"],
      "limitations": ["GitHub code search unavailable without authentication"]
    },
    "candidates": [
      {
        "name": "...",
        "asset_type": "repository",
        "canonical_url": "https://...",
        "evidence_level": "source-inspected",
        "fit": "partial",
        "reusable_parts": ["..."],
        "gaps": ["..."],
        "license_status": "verified / unknown / concern",
        "maintenance_status": "evidence and date",
        "risks": ["..."]
      }
    ],
    "coverage_matrix": [],
    "reuse_decision": "COMPOSE",
    "decision_rationale": "...",
    "recommended_architecture": "...",
    "implementation_gaps": ["..."],
    "next_steps": ["..."],
    "citations": ["https://..."]
  }
}
```

JSON is a suggested interchange shape, not a mandatory output format. Markdown is
acceptable if the receiving skill cannot consume JSON.

## Handoff rules

- **To architecture design:** candidate components, interfaces, constraints, compatibility
  notes, recommended composition.
- **To implementation planning:** work packages, dependencies, unknowns, risks, sequencing.
- **To coding:** exact repositories/files/APIs to inspect, licenses, integration notes, and
  the boundary between reused and newly written code.
- **To testing:** upstream benchmarks, datasets, baseline implementations, metrics, known
  failure cases, reproducibility caveats.
- **Back to requirement analysis:** if discovery exposes a missing or contradictory
  requirement, return the smallest set of concrete questions or decisions.

## Orchestration policy

- The host agent controls invocation order; a skill cannot assume it may invoke another
  skill unless the host explicitly supports that mechanism.
- When another skill is available, refer to it by its exact registered name. Do not invent
  identifiers or pretend an invocation occurred.
- When no orchestration mechanism exists, produce the Research Brief and state which
  downstream action is ready.
- Never call a downstream coding skill before the reuse decision and key constraints are
  clear, unless the user explicitly asks to proceed in parallel.

## Division of labor in this workspace

| Scenario | Skill |
|---|---|
| "Is this idea worth doing, what do competitors do, is there a market?" | `lucas-command-query` |
| "Before I build this: what already exists, can I reuse it, what should I write myself?" | `lucas-prior-art` |
| Literature retrieval on a research topic / related work sweep | `lucas-paper-search` |
| Deep critical reading of one paper | `lucas-paper-read` |
| PDF / DOCX → structured Markdown | `lucas-pdf-parse` |
| Chinese patent novelty search and disclosure drafting | `lucas-patent` |
| Idea → running repository with CI, design spec, logo | `lucas-project-scaffold` |

`lucas-command-query` judges **whether to build** (demand, market, feasibility);
`lucas-prior-art` judges **how to build without reinventing** (assets, reuse, gap). When the
user needs both, the prior-art skill owns the asset/reuse half and may borrow the
product/market half instead of re-searching it.

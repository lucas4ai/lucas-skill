# Linkage Judgement: Problem ↔ Skill

lucas records only problems **strongly related to a skill**. This file gives the judgement method and positive/negative examples. It is lucas's **core guardrail** — it decides whether a problem qualifies for the reflex document.

## Three-step judgement

Ask these in order for every candidate problem; **failing any one step means the problem is dropped**:

### 1. Locatable

Can the problem be pinned to **one concrete skill**?

- ✅ You can name the skill (e.g. `lucas-paper-search`, `lucas-paper-polish`, `project-uav-skill`, `patent-skills`, `lucas` itself)
- ❌ The problem is "the model itself isn't capable enough", "the network was down", "I'm not familiar with this field", "Markdown renders out of alignment" → **drop** (no skill attribution)

### 2. In Scope

Does the problem fall inside that skill's **function / triggering / process / output / conventions**?

Anchor: read the skill's `SKILL.md` description and trigger conditions, and ask: **"Would fixing this skill solve or relieve this problem?"**

- ✅ Yes → pass
- ❌ No (the problem lies outside the skill's remit) → **drop**

**Key constraint**: the problem must be strongly related to that skill's own job.

> **Positive/negative examples for the search skill (`lucas-paper-search`)**:
> - ✅ Related: search was not triggered / trigger words too narrow; poorly constructed queries skew the results; wrong data-source selection (should have gone to arXiv but went to Wanfang); a `scripts/search_papers_by_*.py` has a problem with result parsing, deduplication, or pagination; skill content inside the search scope (e.g. references/programmatic_api.md) is wrong.
> - ❌ Unrelated: "write my weekly report after the search", "translate the search results into Japanese", "help me submit the search results for publication" — these are **downstream tasks outside search**, and fixing the search skill cannot solve them, so **drop**.

### 3. Attributable

Can the problem map to **one component** of the skill?

| Component | Typically corresponds to |
|-----------|--------------------------|
| `frontmatter` | name / description / trigger words / routing / allowed-tools |
| `prompts/` | instructions for a process step, their order, their absence |
| `references/` | a convention that is missing, wrong, or not actually followed |
| `scripts/` | script parameters, output format, data-source integration, degradation logic |
| Guardrails | boundaries, prohibitions, no-overreach rules |
| Collaboration | cross-skill division of labor, handoff points, output integration |

- ✅ You can point to a component → pass, continue to the six-dimension analysis
- ❌ You can only say vaguely "this skill isn't good to use" without pointing to a component → downgrade to an **observation item**, keep it out of the improvement suggestions (or narrow it to a component first, then record it)

## Handling dropped problems

Dropped problems are **not written** into the reflex document, but the user is told in the conversation:

> "The following problems are outside lucas's recording scope and were not archived: [problem] — reason: [failed step N: explanation]"

## Edge cases

| Case | Handling |
|------|----------|
| The problem spans multiple skills | Keep them all; in the Ownership dimension mark the owning skill plus the collaborating skill |
| The problem is user misuse rather than a skill defect | Label it "not a skill defect", record the symptom and a clarification suggestion, keep it out of the improvement suggestions |
| The evidence is thin (happened once, no reproduction) | It may be recorded, but mark Impact "to be confirmed" and the improvement suggestion "pending reproduction confirmation" |
| The user insists on recording a dropped problem | Record it in the reflex document's "observation items" section (not in the improvement suggestions), noting that it falls outside the normal judgement |

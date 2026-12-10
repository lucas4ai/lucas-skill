# Six-Dimension Analysis Framework

Every problem that passes the linkage judgement is broken down along six dimensions in order. The goal is to turn "this is wrong" into "which section of which file in which skill to change, how to change it, and how to verify it".

## Dimension quick reference

| Dimension | One line | Required output |
|-----------|----------|-----------------|
| Scenario | When it reproduces | Trigger conditions + frequency |
| Root Cause | Which layer it comes from | Layer classification |
| Impact | How severe the consequence is | Type + scope |
| Ownership | Whom to change | Skill + file + section |
| Fix | How to change it | Change + type (minimal) |
| Verify | How to verify it | Manual test / regression / added eval |

---

## 1. Scenario

- **Trigger conditions**: which user input, which file type, which mode reproduces it? Give the minimal reproducible case.
- **Frequency**: occasional / common / always; plus the basis (how many times it appeared in this session, whether it fires every time).
- Purpose: decide whether it is worth fixing first.

## 2. Root Cause

Assign it to **one layer** (pick the primary cause only):

| Layer | Typical symptom |
|-------|-----------------|
| Routing | Should have triggered but did not / triggered when it should not; trigger words missing or too broad |
| Process | A step skipped, out of order, or broken; prompt instructions unclear or conflicting |
| Reference | A convention missing, wrong, or not actually followed |
| Script | `scripts/` parameters / output / data sources / degradation logic are wrong |
| Guardrail | Overreach (changed something it should not have), failed to refuse, boundary undefined |
| Inter-skill | Division of labor with another skill unclear, handoff lost, output does not fit downstream |

## 3. Impact

- **Type** (pick the most severe one):
  - Blocking: the task cannot continue
  - Degraded: it completes but output quality drops
  - Misleading: it gives a wrong conclusion or direction
  - Experience: redundant follow-up questions, verbosity, inconsistency
- **Scope**: affects one user task / affects every invocation of the skill / affects downstream skills

## 4. Ownership

- **Owning skill** + **file** + **section**, precise enough to locate.
  - Example: `lucas-paper-polish` → `prompts/diagnose.md` → §experiments-section diagnosis
  - Example: `lucas-paper-search` → `scripts/search_papers_by_arxiv.py` → pagination parsing
- When the problem spans multiple skills, list the **collaborating skill** separately and mark the handoff point.

## 5. Fix

- **Change**: concrete down to "add a paragraph / change one sentence / add a reference / adjust a trigger word / fix a section of a script".
- **Type**: Add / Fix / Refactor / New (new file or mode).
- **Minimal-change principle**: prefer the smallest, reversible change; when the change is large, flag the risk in the suggestion.
- **Do not execute**: write the suggestion only, status "pending confirmation". The change lands in the `skills/<name>/` source and is synced through the link scripts.

## 6. Verify

- **Manual test**: the minimal reproduction case (input → expected output).
- **Regression**: trigger-word / routing regression (mandatory when the routing layer changed).
- **Added eval**: suggest new or adjusted eval cases (this workspace's eval framework is not built yet; register it as a follow-up suggestion).

---

## Quality gate

- All six dimensions are **mandatory**; vague dimensions (e.g. root cause = "bad design", fix = "optimize it") do not pass and must be rewritten.
- The Fix must be executable by the maintainer directly, with no further guessing.
- If a problem cannot fill all six dimensions, downgrade it to an "observation item" and keep it out of the improvement suggestion list.

---
name: lucas
description: >-
  Optional post-hoc reflex meta skill: after other tasks finish, it analyzes skill-related
  problems from this session across multiple dimensions, outputs a problem plus
  improvement-suggestion list, and archives one document per session to ./outputs/lucas/.
  It never occupies another skill's function and never intercepts task-type input; it records
  and suggests only, never auto-modifies any skill, and suggestions need user confirmation.
  Use when the user mentions reflect on this session, retrospective, record this session's
  skill problems, lucas, or reflex.
metadata:
  version: "1.4.3"
  author: lucas
  user-invocable: "true"
  command_hint: "[optional: session topic / skill names involved / brief problem description]"
allowed-tools: Read Write Edit Grep Glob Bash
---

# Lucas — Skill Reflex and Session Archiving

**Core idea: problems are the fuel of skill evolution, but only problems that are accurately attributed, recorded, and confirmed are worth anything.**

This skill is a **meta skill**: it produces no papers, patents, or code — it **reviews the skill-related problems of this session**, performs multi-dimensional attribution, and produces actionable improvement suggestions that it archives. **Read-only, suggestion-only, never modified on its own** — every change to a skill file must be confirmed by the user.

**Positioning principle**: lucas is an **optional** additional reflex layer — it triggers **after the fact** (it reflects only once other tasks have finished), **does not occupy** another skill's function, **does not take over** task-type input, and **does not interfere** with other skills' execution when used in the same session. When the incoming argument is task-type input for another skill (a search topic, text to polish, a paper to read), lucas does not take over that task; it briefly states its own scope and yields to the matching skill (positive and negative examples in `references/non-interference.md`). **Silent execution**: once triggered, it silently completes reading, judgement, analysis, and archiving without emitting intermediate steps into the conversation; it delivers exactly once at the end.

## Positioning and division of labor

| Scenario | Skill to use |
|----------|--------------|
| Literature search | `lucas-paper-search` |
| Deep read one paper / critical assessment | `lucas-paper-read` |
| UAV experiments and archiving | `project-uav-skill` |
| Paper polishing | `lucas-paper-polish` |
| Full patent workflow | `patent-skills` |
| **Review skill problems exposed in this session, record how to fix them** | **this skill (lucas)** |
| Actually change a skill's files | that skill's maintenance workflow (after lucas confirmation) |

lucas's output is an archive document under `./outputs/lucas/`; it **does not** touch any skill source under `skills/`. lucas is an **optional** additional layer: it neither replaces nor preempts any skill in the table above; it only runs one extra reflex pass at the user's request after all tasks are done, and it does not interfere with other skills' execution when used in the same session.

---

## Trigger conditions

lucas triggers only when the user **explicitly asks for a reflex**; a passing mention of a problem does not automatically interrupt the task:

- Slash command: `/lucas`, `/reflect`
- Explicit mention: reflect, retrospective, review this session, record the problem just now, lucas, reflex
- English: reflect on this session, post-mortem the skill issue, log the skill problem
- Implicit (only when the user **explicitly asks to record or capture**): e.g. "note this problem with the XX skill for me" — a mere complaint or mention of a problem without a request to record does **not** trigger

**Does not trigger / declines to record** (see §Skill-linkage guardrail):
- The problem has nothing to do with any skill (pure business problem, external tool failure, user operational mistake) → state that it is out of scope, do not archive
- The user is only complaining and gives no analysable lead → guide them to fill it in first, then decide whether to reflect
- What arrives is task-type input for another skill (a search topic, text to polish, a paper to read) rather than a reflex request → briefly state that lucas is a post-hoc reflex skill that does not take over tasks, and point to the matching skill; do not rewrite a plain mis-trigger into a reflex topic

---

## Main flow

```
intake → (skill-linkage judgement) → analyze → record → single delivery
```

**Silent execution**: Steps 1–5 complete silently — `Read` each prompt/reference in turn, then intake → linkage judgement → six-dimension analysis → write the archive. **Emit nothing separately in between** — no intake confirmation, no narration of the linkage judgement; the six-dimension analysis goes straight into the reflex document and is shown inline with the reflex (never as a standalone intermediate artifact). Do not preface with "now executing X" and do not restate what you are doing.

1. **`Read`** `prompts/intake.md` → delimit the **session scope** and **candidate problems**; identify the skills involved (internally, with no confirmation output)
2. **`Read`** `references/skill-linkage.md` → run **linkage judgement** on every candidate problem: drop the ones unrelated to any skill
3. **`Read`** `prompts/analyze.md` + `references/dimensions.md` → run the **six-dimension analysis** on the surviving problems
4. **`Read`** `prompts/record.md` + `references/template-guide.md` → fill in the template and write the archive
5. **`Read`** `assets/reflex-template.md` → copy it as this session's reflex document
6. **Single delivery**: write the reflex to `./outputs/lucas/` + show it fully inline + state the declaration (see §Delivery format)

---

## Skill-linkage guardrail (core)

**Only problems strongly related to a skill enter the reflex document.** Three-step judgement (details in `references/skill-linkage.md`):

1. **Locatable**: the problem can be pinned to one concrete skill (e.g. `lucas-paper-search`, `lucas-paper-polish`)
2. **In scope**: the problem falls inside that skill's function / triggering / process / output / conventions
   - Example: a problem for the search skill (`lucas-paper-search`) must concern search triggering, query construction, data-source selection, result parsing, or skill content within the search scope — **downstream needs unrelated to search (e.g. "write my weekly report once the search is done", "translate the results into Japanese") are not recorded**
3. **Attributable**: the problem maps to one component of the skill (frontmatter / prompts / references / scripts / guardrails / collaboration)

Failing any one step → **drop it**, and tell the user in the conversation that "this problem is outside lucas's recording scope (reason)".

---

## No-overreach guardrail (core)

This workspace uses a **single source** (see `docs/superpowers/specs/2026-07-14-lucas-skill-workspace-design.md`, option A): skill sources live only in `skills/<name>/`. lucas is **strictly forbidden** to modify any skill source:

- ❌ `Edit`/`Write` to `skills/**` (any skill's SKILL.md, prompts, references, scripts, assets)
- ❌ `Write` to `docs/**` (reflex is not committed to the repo)
- ✅ `Write`/`Edit` only under `./outputs/lucas/**` (archive documents, gitignored)
- ✅ `Read`/`Grep`/`Glob` may read `skills/**` for attribution analysis

Improvement suggestions are written into the reflex document's confirmation section with **"pending confirmation"** status; once the user confirms, **the user or the matching skill's maintenance workflow** performs the change (editing the `skills/<name>/` source directly, or syncing through the link scripts) — lucas itself does not execute it.

---

## Output and location

- **Directory**: `./outputs/lucas/` (gitignored, same level as `lucas-paper-search` output); when the user names another path, follow that path
- **Granularity**: one document per session; multiple problems in one session are merged into the same document
- **Naming**: `reflex_{YYYYMMDDHHmmss}_{topic-slug}.md`
  - Example: `reflex_20260714143022_lucas-paper-polish-code-abstraction.md`
- **Template**: `assets/reflex-template.md` (copy and fill); section-by-section filling rules in `references/template-guide.md`
- When appending a problem within the same session: **edit** the existing reflex document (do not create a new one), append to the problem list, and update the summary

---

## Multi-dimensional analysis (summary)

Details in `references/dimensions.md`.

| Dimension | Question it answers | What it is for |
|-----------|--------------------|----------------|
| Scenario | Under what input/trigger does it reproduce? How frequent? | Sets priority |
| Root Cause | Which layer of the skill does it come from (routing/process/conventions/scripts/boundaries/collaboration)? | Locates the change point |
| Impact | Consequence for the user's task (blocking/degraded/misleading/experience)? | Sets severity |
| Ownership | Which skill, which file, which section to change? | Assigns responsibility |
| Fix | How exactly to change it (file + change + type)? Minimal change | Makes it actionable |
| Verify | How to confirm the fix is right (manual test / trigger-word regression / added eval)? | Closes the loop |

---

## Delivery format

**One delivery, fully inline** — following `lucas-paper-search`: after completing the analysis silently, output once, with no process preamble and no standalone intermediate artifacts (no intake confirmation, no narration of the linkage judgement). Every delivery:

1. **Write to disk**: write the reflex to `./outputs/lucas/reflex_{ts}_{slug}.md` (gitignored, not committed)
2. **Inline display**: return the complete reflex (problem list + summary + confirmation section) inline, uncollapsed and untruncated — the user sees the reflex result without opening a file
3. **Declaration**: no skill source was modified; the improvement suggestions require user confirmation before the maintenance workflow executes them

---

## Follow-up handoff

lucas is the **endpoint** of the reflex chain: its output is the reflex document plus pending suggestions, and it **feeds no output to downstream skills**. There is only one follow-up path:

- **User reviews and confirms** → **the matching skill's maintenance workflow performs the change** (editing the `skills/<name>/` source directly, or syncing through the link scripts) — **lucas itself performs no change** (see §No-overreach guardrail)

> The delivery declaration already states this (no skill source modified; suggestions need confirmation before the maintenance workflow executes them); when the user says to change a specific skill, switch to that skill's maintenance workflow instead of doing it inside lucas.

---

## Reference file index

| File | When to Read |
|------|--------------|
| `references/skill-linkage.md` | After intake, when running the linkage judgement |
| `references/non-interference.md` | When judging whether another skill is being interfered with (yield / post-hoc / read-only / no rewriting of mis-triggers) |
| `references/dimensions.md` | During analyze: six-dimension criteria and examples |
| `references/template-guide.md` | During record: section-by-section filling rules and quality standards for the reflex document |
| `assets/reflex-template.md` | During record: copied as this session's archive document |

---

## Prompt file mapping

| Step | File | Purpose |
|------|------|---------|
| Step 1 | `prompts/intake.md` | Delimit the session scope, collect candidate problems, identify the skills involved |
| Step 2 | `references/skill-linkage.md` (specification, not a prompt) | Linkage judgement, dropping unrelated problems |
| Step 3 | `prompts/analyze.md` | Runs the six-dimension analysis |
| Step 4 | `prompts/record.md` | Fills in the template and writes to ./outputs/lucas |

---

## Quality floor

- **Hit the point**: every problem must land on a specific skill + specific component + specific change; vague ones are not recorded
- **Record only what is worth it**: record only problems that can improve a skill; when something is confirmed to be user misuse rather than a skill defect, label it "not a skill defect" and keep it out of the improvement suggestions
- **Do not exaggerate**: do not inflate a one-off incident into a systemic defect without reproduction evidence
- **Do not change things on your own**: see §No-overreach guardrail

---

## Version management

**Current version**: see `metadata.version` in the frontmatter and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**:
1. Bump `metadata.version` in the `SKILL.md` frontmatter
2. Write to `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. Tell the user the version number and the key changes
4. When this skill's source directory or frontmatter has additions, deletions, or renames, run the link scripts per workspace convention to sync the discovery layer

Versioning rule: MAJOR (process/guardrail breaking) / MINOR (new dimension, new prompt, new reference) / PATCH (wording, typo).

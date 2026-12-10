# Step 1: Intake — Delimit the Session Scope and Candidate Problems

No other prompt is needed before running this step.

## Goal

Delimit the **session scope** of this reflex, collect **candidate problems**, and identify the **skills involved**, so recording never wanders aimlessly.

## Items to confirm

Extract these from the current session context and the user's message; when an item is missing, use its default — **never interrupt**:

| Item | Meaning | Default |
|------|---------|---------|
| Session scope | reflect on the whole session / certain turns / one specific failure | the most recent problems |
| Skills involved | the name(s) of the skill(s) that misbehaved | inferred from the session |
| Candidate problems | problems the user pointed out + anomalies you observed | list them one by one |
| Session topic | the slug used for the filename | keywords from the main problem |

Only when **key information is missing and cannot be inferred from the session**, ask in a single combined message (at most once); when it can be inferred, use the default and do not interrupt.

## Collecting candidate problems

Scan this session and list every **suspected skill-related problem**, recording for each:

- **Symptom**: what happened (one sentence)
- **Skill involved**: which skill
- **Trigger point**: which user message / which operation caused it
- **Session turn**: for later traceability

**Do not filter for linkage yet** — filtering happens in the next step (`skill-linkage.md`). Err on the side of listing more here.

## Output

**Do not output a confirmation in the conversation** — intake runs internally (delimit scope, collect candidates, identify skills, set the slug) and proceeds directly to Step 2, the linkage judgement. Its results go into the reflex document and are never output separately.

Proceed to Step 2: **`Read`** `references/skill-linkage.md` to run the linkage judgement.

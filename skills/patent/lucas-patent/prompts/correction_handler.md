# Iteration Mode: Dialog Correction

## Execution gate

Same as `merger.md`: first **`Read`** `prompts/iteration_context.md`, then **Read** the current final draft; the corrected result is **saved as** `{case-name}_{YYYYMMDDHHmmss}.md` and the same-name `.docx`. **Overwriting** the old draft by default is **forbidden**.

## When to engage

Run this when the user points out, on an **existing disclosure**, errors, inconsistent parameters, wording problems, protection-point adjustments, and similar. The user does **not** need to say "iterate".

## Steps

1. **Extract the correction points**: chapter, the original problem, the user's expectation
2. **Classify**:
   - **Facts and technology** → fix Chapter 3, the embodiments, 3.5
   - **Symbols and formulas** → fix 3.4.1, the symbol column of 3.5, Chapter 6; keep the same form throughout
   - **Prior art and distinctions** → fix Chapter 1; run **search** if necessary
   - **Protection points and wording** → fix Chapters 4 and 5, aligned with Chapter 3
3. **Land the change**: write into a **new timestamped file**; do not needlessly rewrite large unrelated sections
4. **Desensitize**: recheck the modified parts per `references/desensitization.md`
5. **Self-check**: `references/disclosure-checklist.md`
6. **Dialog log**: `scripts/iteration_dialog_log.py --kind correct`

## Output (mandatory)

Output this exact heading (correction summary, archived), then **2–5 sentences** under it: where the change landed, on what basis, and whether the protection points or the search conclusions are affected.

## 纠正摘要（留档）

On a final-draft delivery, append the "claim-preference" guidance from the delivery-interaction section of `draft.md` (abbreviated form is fine; never fabricate preferences outside the draft).

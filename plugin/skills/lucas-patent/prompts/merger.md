# Iteration Mode: Incremental Merge (revision and supplementation)

## Execution gate (run first, cannot be skipped)

1. **`Read`** `prompts/iteration_context.md`
2. **`Read`** the user-provided **current final** `.md` (plus the supplementary material referenced in this round)
3. **Write to disk**: the merged result goes into a **new file** `{case-name}_{YYYYMMDDHHmmss}.md` and the same-name `.docx` (see `references/delivery-naming.md`). **Overwriting** the old draft is **forbidden** (unless the user explicitly asks)

**Forbidden**: under an iteration intent, running the full convert, or delivering only an "updated analysis" without writing a new timestamped file to disk.

## When to engage

Run this when the user supplements an **existing disclosure** with new material, extends chapters, merges new documents/fragments, or requests the **claim-style strengthening of Chapter 5** per the delivery-interaction section of `draft.md`. The user does **not** need to say "iterate".

## Flow

1. **Identify the increment**: which chapters the new content affects (background, 1.1, 3.4, embodiments, etc.)
2. **Non-destructive merge**: favor appending or locally rewriting
3. **Search linkage**: if the increment changes the technical substance, run a supplementary **search** and update 1.1
4. **Desensitize**: after merging, check the newly added content per `references/desensitization.md`
5. **Consistency**: verify against `references/disclosure-checklist.md`; when formulas are involved, keep 3.4.1 / 3.5 / Chapter 6 in sync
6. **Write to disk** + **dialog log**: `scripts/iteration_dialog_log.py --kind merge`

## Output (mandatory)

After delivery you **must** append in the same reply (output this exact heading, then the sentences under it):

## 合并摘要（留档）

(merge summary, archived) — **3–6 sentences**: which chapters changed, why, whether the protection points or the search conclusions are affected, and whether the self-check has been run.

If this round is a final-draft delivery, also append the "claim-preference guidance" per the delivery-interaction section of `draft.md` (conversation only, not into the body; the options must come from reasoning already present in the draft).

## Difference from correction

- **merger**: **extension** with new material, new functions
- **correction_handler**: fixing **errors and factual mismatches**

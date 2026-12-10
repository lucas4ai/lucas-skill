# Iteration Context (read before entering merger / correction)

## Role of this file

It fixes **what to do first when iterating and what to produce**, preventing the Agent from outputting analysis paragraphs without writing a new draft to disk, or wrongly falling back to the full convert/draft pipeline.

## When to read this file

When the user is clearly continuing work on an **existing disclosure or a previously delivered draft** (adding material, changing chapters, correcting errors, adjusting protection-point wording, etc.), read this **before** **`Read`** `merger.md` or `correction_handler.md`.

| Intent | Next template |
|------|------------|
| Supplement documents, extend the solution, merge new material | `merger.md` |
| Point out errors, factual/parameter mismatches, style or protection-point adjustments | `correction_handler.md` |
| The user requests claim-style strengthening of Chapter 5 (must stay consistent with the protection points already in the draft; inventing new scenarios is forbidden) | `merger.md` (with Chapter 5 as the focus) |

## Input and output

**Input**

- This round's instructions in the conversation; files the user references or pasted fragments
- **`Read`** the current baseline disclosure `.md` (the user's path or the latest delivered draft in the conversation)

**Output**

- The merged or corrected full text written into a **new file** (naming per `references/delivery-naming.md`)
- The same-name `.docx` generated in sync
- The old version stays in the same directory for comparison

### Revision dialog log (mandatory)

After each round of merging or correcting lands a new `.md`/`.docx`, maintain in the **case output directory**:

- **File name**: `交底书修订对话记录.md` (in an English environment `disclosure_revision_log.md` is acceptable)

**Every entry must contain**:

1. **Timestamp**: local time + UTC
2. **Type**: merge iteration / correction iteration
3. **Summary of the user's instructions**
4. **This round's delivered files**: the new timestamped `.md`, `.docx` file names
5. **Excerpt of the merge/correction summary**

**Recommended command**:

```bash
python3 ${SKILL_DIR}/scripts/iteration_dialog_log.py \
  --case-dir "{case-directory}" \
  --kind merge \
  --user "{summary of the user's instructions}" \
  --summary "{summary excerpt}" \
  --artifacts "{case-name_timestamp.md},{case-name_timestamp.docx}"
```

`--kind correct` is for correction iterations. When the script cannot run, **Read** the existing log (or **Write** to create it if none), and **append** one entry with the same structure at the end.

**Forbidden**: completing an iteration delivery without updating the dialog log file at all.

## Recommended execution order

1. Read this file → pick `merger.md` or `correction_handler.md` and **Read** it
2. **Read** the baseline draft + this round's supplementary material
3. Complete the merge or correction (self-check per `references/disclosure-checklist.md`)
4. **Write** the new timestamped `.md` → run **export** to generate the `.docx`
5. Append to **`交底书修订对话记录.md`** (the disclosure revision dialog log)
6. State the new file path in the reply, and output **「合并摘要（留档）」** (merge summary, archived) or **「纠正摘要（留档）」** (correction summary, archived)

## Prohibited

- Once an iteration intent has been established, skipping the merge/correction and the new timestamped file, yet running a full convert or outputting only an analysis
- Exception: the user **explicitly requests** "re-excavate / re-run the novelty search from scratch / rewrite the disclosure"

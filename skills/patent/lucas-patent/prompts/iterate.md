# Disclosure Q&A Iteration (iterate)

## When to engage

The user wants to work on an **existing disclosure**: answer questions, supplement chapters, correct parameters/facts, adjust wording, merge new material.

The user does **not** need to say "iterate"; default to this mode when a disclosure path is given or a draft was just delivered earlier in the conversation.

## Before executing (mandatory)

1. **`Read`** `prompts/iteration_context.md`
2. **`Read`** by intent:
   - Supplement/extend → `prompts/merger.md`
   - Correct/mismatch → `prompts/correction_handler.md`
3. **`Read`** the current disclosure in full

## Branch overview

| Branch | Template | Scenario |
|------|------|------|
| merger | `merger.md` | New material, added embodiments, claim-style strengthening of Chapter 5 |
| correction | `correction_handler.md` | Errors, inconsistent parameters, protection-point adjustment |
| Q&A supplement | latter part of this file | User asks → agent answers → optionally writes into the draft |

## Q&A supplement

The user asks → the agent answers → if the answer can go into the disclosure:

1. State which section it will be added to
2. After writing it in, follow the **merger** disk-write flow
3. If new prior art is involved, suggest **search**

## Writing to disk and revision logging (mandatory)

- **Naming**: `references/delivery-naming.md` (`{case-name}_{YYYYMMDDHHmmss}.md` + same-name `.docx`)
- **Never overwrite** the old draft (unless the user asks)
- **Revision dialog log**: after each round's delivery, append to `交底书修订对话记录.md` (the disclosure revision dialog log)

```bash
python3 ${SKILL_DIR}/scripts/iteration_dialog_log.py \
  --case-dir "{case-directory}" --kind merge|correct \
  --user "..." --summary "..." --artifacts "xxx.md,xxx.docx"
```

- In the conversation, output **「合并摘要（留档）」** (merge summary, archived) or **「纠正摘要（留档）」** (correction summary, archived) — see the merger/correction templates

## Loop

Continue until the user is satisfied; afterwards run **export** or **upgrade**.

## Prohibited

- Defaulting back to the full convert/draft pipeline when the intent is iteration
- Completing an iteration without updating the revision dialog log
- Fabricating technical facts not confirmed in the user's Q&A

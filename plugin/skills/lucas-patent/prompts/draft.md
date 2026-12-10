# Technical Disclosure Drafting (draft)

## Before executing

1. **`Read`** `references/regulatory-standards.md` Section 2 (disclosure constraints)
2. **`Read`** `prompts/standards_lookup.md` and **WebSearch** "技术交底书 撰写规范" (technical disclosure drafting standards) and "国知局 专利申请文件 撰写要求" (CNIPA patent application document drafting requirements)
3. **`Read`** `references/disclosure-structure.md`
4. **`Read`** `references/desensitization.md` (the final text must be desensitized)
5. **`Read`** `references/delivery-naming.md` (on-disk naming)
6. **`Read`** `references/disclosure-checklist.md` (internal self-check before finalizing)
7. Confirm the template:
   - User provides a template → follow its structure
   - Not provided and the user agrees → **Read** `assets/default-disclosure-template.md`

## Input

- 《专利素材摘要》 (patent material summary, from convert) or material supplied directly by the user
- 《查新与区别分析》 (novelty and distinction analysis, from search, if already run)

## Drafting principles

- **Must comply with** Section 2 of `references/regulatory-standards.md` and the latest drafting requirements found via the online search
- Organize around **technical problem → technical solution → technical effect**; this is not a translation of the paper
- The three-element loop runs through Chapters 1 to 5
- **Desensitize the final text**: handle industry names, product names, specific classifications, and sensitive values per `references/desensitization.md`
- Every prior-art entry in 1.1 carries a **verifiable URL**
- Prefer **mermaid** for 3.2 / 3.4 (no ASCII text diagrams)
- When formulas are involved, include **3.4.1 symbol table**; 3.5 must use the **same symbol forms** as 3.4.1
- Keep terminology consistent throughout

## Writing to disk and dual-format delivery (mandatory)

**Read** `references/delivery-naming.md` and follow it strictly:

1. Extract and normalize the case name from the `**案件名称**：` (case name) line
2. File names: `{case-name}_{YYYYMMDDHHmmss}.md` and the same-name `.docx`
3. Write into `./outputs/{case-slug}/` or the user-specified directory
4. Call `scripts/render_disclosure_docx.py` to generate the Word file

## Delivery interaction (mandatory)

Every time you **deliver a finalized draft** to the user (having stated the `.md`/`.docx` paths), append in the same reply (**not into the body**):

1. If Chapter 5 「技术关键点和欲保护点」 (technical key points and points to be protected) should be strengthened toward claim-drafting style, one sentence describing the emphasis is enough
2. How to continue: **Read** `iteration_context.md` → `merger.md`, save as a new timestamped file, and maintain `交底书修订对话记录.md` (the disclosure revision dialog log)
3. **No fabricated preferences**: the options offered must come from reasoning already present in the current final draft; do not invent scenarios or modules outside the draft

## After delivery

- Attach the **fixed disclaimer** to the user (see SKILL.md)
- Briefly state the pending items (if any)
- Ask whether **iterate** / **export** / **upgrade** is needed

## Prohibited

- The body contains no "self-check list" section
- The end of the body carries no skill/repository footnotes
- Do not write the fixed disclaimer into the disclosure body (unless the user asks)
- On delivery, never omit the timestamp or hand over only the MD without the DOCX (unless the DOCX tool failed and that was stated)

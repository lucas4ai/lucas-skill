# Full Invention Patent Application (upgrade)

## Prerequisites

- A finalized disclosure or equivalent complete technical material exists
1. **`Read`** `references/regulatory-standards.md` Section 3 (application constraints)
2. **`Read`** `prompts/standards_lookup.md` and **WebSearch** "权利要求书 撰写规范 专利审查指南" (claims drafting standards)
3. **`Read`** `references/claims-rules.md`
4. **`Read`** `references/patent-law-basics.md`

## Goal

On the basis of the disclosure, generate the **five parts of the Chinese invention patent application documents** (text):

1. Abstract of the description (≤300 characters)
2. Abstract-figure explanation
3. Claims (recommended ≤10 claims)
4. Description (technical field, background, summary of the invention, brief description of drawings, detailed embodiments)
5. Description-figure explanation (textual; black-and-white line block/flow diagrams standard)

## Conversion principles

- **Stay faithful to the disclosure/source material**: add no unsupported features, data, hardware, or scenarios
- The three-element loop must be reflected in the claims and the summary of the invention
- Claims: **banned words** (等 [and the like], 大约 [about], 优选 [preferred], 可以 [may], 比如 [for example], 不限于 [not limited to], …), **exactly one period at the end**
- The reference basis of a dependent claim must hold
- Detailed embodiments: step-wise patent language, not paper style; for every key step state what it is, what it solves, how it operates, and what effect it achieves

## Output

### Text mode

Output the complete application text in the order of the five parts.

### File mode (when the user asks for DOCX)

1. Write the five parts into `{case-name}_申请书_{YYYYMMDDHHmmss}.md` (the `_申请书_` infix, "application", marks the full-application draft)
2. Call `scripts/render_disclosure_docx.py` to generate the DOCX
3. Figures: textual description + a recommendation of which figure serves as the abstract figure; if SVG/PNG figure generation is needed, state that an additional toolchain is required

## Internal quality check

**Read** the application-related items in `references/disclosure-checklist.md`, revise in the background, then deliver.

## Delivery

- File paths
- Material gaps and the `【待补充】` (pending) list (if any)
- The **fixed disclaimer**

## Difference from the disclosure

| Disclosure | Application |
|--------|--------|
| Internal communication, implementation-detail leaning | Legal text, claim-defined protection scope |
| May contain contact person, notes | Five-part statutory structure |
| Novelty-search URLs in 1.1 | Detailed prior-art discussion + claim layout |

If the user only needs the disclosure, do **not** proactively generate the full application.

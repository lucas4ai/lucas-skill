# Patent Conversion and Material Review (convert)

## Before executing

1. **`Read`** `references/regulatory-standards.md` + `prompts/standards_lookup.md`
2. When algorithms / business logic / medical / biological subject matter is involved, **WebSearch** the corresponding Examination Guidelines chapters
3. **`Read`** `references/patent-law-basics.md` (the source-fidelity principle)

## Goal

Convert papers, technical reports, product descriptions, and similar inputs into **structured patent material that supports drafting a disclosure or application**, and identify the gaps.

## Steps

### 1. Read the input

- Supported: pasted text, Markdown/PDF/Word paths
- Word: first run `python3 ${SKILL_DIR}/scripts/docx_to_md.py --input {path}.docx --output {dir}/{name}.md`

### 2. Extract the patent elements

Organize into internal notes (a summary version may be shown to the user):

- Technical field, application scenarios
- Prior-art pain points (stated in the text or reasonably inferred, with the source paragraphs noted)
- Core technical solution (steps/modules/data flow)
- Key parameters, formulas, algorithm steps
- Technical effects (must have a technical cause-effect chain, not purely commercial phrasing)
- Attachable-figure information (block diagrams, flows)

### 3. Three-element loop check

Distinguishing point → technical problem → technical effect: complete? If incomplete, go to **4. Gap follow-up**.

### 4. Gap follow-up (loop until writable)

List the missing items by priority, **at most 5 questions at a time**, for example:

- Which schemes does the prior art specifically refer to? What are their shortcomings relative to this solution?
- What are the inputs/outputs/trigger conditions of step X?
- Value ranges or preferred embodiments for the key parameters?
- Is there comparative experimental data supporting the effect?
- Is there confidential content unsuitable for disclosure that needs desensitizing?

**Rules**:

- Before the user answers, do not fill the gap by inventing; use a `【待补充：…】` (pending) placeholder
- When the user explicitly says "write from the existing material", note the assumptions and risks, then continue
- Follow-up questions must be concrete and answerable; avoid vague "please provide more details"

### 5. Output the 《专利素材摘要》 (patent material summary)

Deliver it for the user to confirm, containing:

- Working case title (suggested invention title)
- The three-element loop table
- A structured outline of the technical solution
- The list of pending items (if any)
- Suggested next step: `search` → `draft`

## Red lines

- **Deep excavation ≠ inventive fabrication**: extract from and reasonably organize the source material only; never imagine hardware, scenarios, or algorithm variants
- Mathematical proofs and experimental curves in a paper can be stripped away; the **implementable method/structure/flow** is the core of the patent

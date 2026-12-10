# A4 Layout and Export (export)

## Goal

Deliver **Markdown + A4 Word (.docx)**; when the environment allows, suggest the user convert to PDF themselves.

## Steps

### 1. Confirm the source draft and naming

Use the latest `{case-name}_{timestamp}.md` or the user-specified path. Naming rules are in **`references/delivery-naming.md`**.

### 2. Diagrams (when mermaid is present)

When 3.2 / 3.4 contain mermaid fences that need embedding into the Word file:

- Prefer converting to PNG with Node `mmdc` / puppeteer, then embed (see `scripts/README.md`)
- When that tooling is unavailable: keep the mermaid source in the MD, note in the DOCX that "figures must be rendered before finalization" (定稿前需渲染附图), or offer a mermaid preview in the conversation

### 3. Generate the DOCX

```bash
pip install -r ${SKILL_DIR}/requirements.txt
python3 ${SKILL_DIR}/scripts/render_disclosure_docx.py \
  --input {path}.md \
  --output {path}.docx \
  --base-dir {directory-containing-the-md}
```

`md_to_docx.py` lays out with common A4 margins and built-in heading styles by default.

### 4. Delivery checklist

Tell the user:

- Full paths of the `.md` and `.docx`
- The file-naming rule (case name + timestamp)
- Figure/formula rendering limitations (if any)
- The **fixed disclaimer** (appended verbatim to the conversation, not written into the body)

### 5. Failure fallback

- DOCX fails: still deliver the MD, give the stderr and the manual command
- Missing dependency: suggest `pip install -r requirements.txt`

## Full application

When the user wants the formal text of the five-part application, switch to **`prompts/upgrade.md`** (a dedicated application DOCX may also be produced).

# Delivery File Naming (must follow)

Every technical disclosure `.md` / `.docx` **written to disk for the user** must follow these rules (identically for the first finalization and every iteration).

## 1. Extract the case name

Take the full invention title from the `**案件名称**：` (case name) line in the body; strip placeholders (`[待填写]`, `【待填写】`) and leading/trailing spaces.

## 2. Normalize

- Remove or replace characters illegal on Windows: `\ / : * ? " < > |` and line breaks
- Consecutive spaces may be collapsed to one or removed

## 3. Length

The file name (without extension) should be **≤ 80 characters**; when too long, truncate to about 80 characters while preserving meaning (e.g. cut before an ending word like "方法及系统" ("method and system")).

## 4. Timestamp suffix (every delivery carries one)

Base file name:

```text
{normalized-case-name}_{YYYYMMDDHHmmss}.md
{normalized-case-name}_{YYYYMMDDHHmmss}.docx
```

- `YYYYMMDDHHmmss` is the **local time at write time**, 14 digits (e.g. `20260703180530`)
- The same rule for the **first finalization** and for **iteration merges/corrections**
- **Never overwrite** an existing delivered file; every delivery means a new timestamp and a new file name (follow the user's instruction when explicitly asked to overwrite)
- Intermediate working drafts may be named freely; the **final delivery** must not omit the timestamp

## 5. Dual-format delivery

The finalization must deliver Markdown and Word **together**:

```bash
python3 ${SKILL_DIR}/scripts/render_disclosure_docx.py \
  --input "{case-name}_{timestamp}.md" \
  --output "{case-name}_{timestamp}.docx" \
  --base-dir "{case-directory}"
```

The Agent uses this naming when writing to disk and states the full path in the reply.

## 6. Output directory

Default `./outputs/{case-slug}/`; follow the user when a path is specified. `outputs/` is ignored by `.gitignore`.

## 7. Exceptions

- Follow the user when a file name is specified in writing (keeping the timestamp is still recommended)
- Fixed names are acceptable for teaching examples under the repository's `examples/`

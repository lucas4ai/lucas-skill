---
name: lucas-pdf-parse
description: >-
  Parses PDF/images/DOCX into structured Markdown via the MinerU API (layout
  restoration: two-column, tables, formulas, figures, reading order; images
  extracted to local disk). Supports local files and URLs, including arXiv PDFs,
  and batch mode. Use when the user mentions parsing PDFs, pdf to markdown,
  extracting PDF content, layout restoration, image extraction, or document
  digitization.
metadata:
  version: "1.0.4"
  author: lucas
  user-invocable: true
  command_hint: "[PDF path / image / URL / arXiv PDF link, multiple allowed]"
allowed-tools: Read Write Bash
---

# lucas-pdf-parse — PDF Layout Restoration into Structured Markdown

**Core idea: restore the layout faithfully, do not interpret the content. Turn scanned, two-column, formula-heavy PDFs into clean, editable, searchable Markdown plus image assets for downstream reading, translation, retrieval, and indexing.**

Call the **MinerU precision parsing API** through `${SKILL_DIR}/scripts/parse_pdf.py`: batch upload local files or submit URLs → poll → download the result package → unpack into **Markdown + images + layout/content JSON** (when the package contains HTML/DOCX/TeX, keep those too). The script only performs **structural transport** (layout, tables, formulas, figures, reading order); it does not summarize and does not judge — that is `lucas-paper-read`'s job.

## Path conventions

- **`${SKILL_DIR}`**: the root directory of this skill (the folder containing this `SKILL.md`). Under Claude Code it is equivalent to `CLAUDE_SKILL_DIR`; when loaded through the symlink discovery layer it resolves to `skills/paper/lucas-pdf-parse/`.
- For brevity, `$PARSE` below stands for `${SKILL_DIR}/scripts/parse_pdf.py`. **Always invoke it by absolute path** so that `cd scripts && ...` does not break under a different cwd.
- Parse output lands in `./outputs/lucas-pdf-parse/{slug}/` by default (follow the user's path when one is given).

## Division of labor with other skills in the system

| Scenario | Skill to use |
|------|----------|
| Literature search / related work / prior art | `lucas-paper-search` |
| **PDF layout restoration to Markdown (faithful structuring, image extraction, batch)** | **this skill (lucas-pdf-parse)** |
| Close reading of one paper / critical appraisal / reading notes (understanding content) | `lucas-paper-read` |
| Retrospective on problems this session exposed in the skill | `lucas` |

**Boundary with `lucas-paper-read`**: `lucas-paper-read` can also read PDFs, but its output is **reading notes** (understanding plus critique), it reads long PDFs in chunks through `Read`, and its restoration ability on complex layouts is limited. This skill outputs **faithful Markdown** (two-column reflow, tables transcribed, formulas preserved, images written to disk) and **does not understand the content**. The usual handoff: a complex-layout paper → restore it with this skill into clean Markdown plus images → then hand that Markdown to `lucas-paper-read` for close reading (more accurate, no figures lost).

---

## Trigger conditions

- Explicitly mentions: parsing a PDF, PDF to markdown, converting a PDF to md, extracting PDF content, layout restoration, extracting images, PDF structuring, document digitization, scanned document to text
- English: parse pdf, pdf to markdown, extract pdf, layout recovery, digitize pdf
- Slash command: `/lucas-pdf-parse`, `/pdf-parse`
- A PDF / image path or URL is supplied and the user wants the **editable full text / restored layout** rather than understanding of the content

**Do not trigger**:
- The user wants to understand a paper and get reading notes (→ `lucas-paper-read`; if the layout is complex, restore it with this skill first, then read)
- The user only wants to search for related papers (→ `lucas-paper-search`)
- The user only wants to read a short passage of PDF text (just use `Read`; no API parsing needed)

---

## Inputs (infer automatically — never ask for confirmation)

Parse from `$ARGUMENTS` and run on the first turn:

- **Local file paths**: `/path/to/x.pdf`, `./scan.png`, `report.docx` — multiple allowed; the script batch-uploads them
- **URLs**: `http(s)://...` — submitted to MinerU as remote files (e.g. `https://arxiv.org/pdf/2310.12345`)
- **Mixed**: local files and URLs can be given in the same batch; the script handles them by kind (URLs submitted one by one, local files uploaded in batch)
- **model_version**: `vlm` (default; vision-language model, better on complex layouts / formulas / tables) or `auto` (classic pipeline, faster); switch to `auto` only when the user explicitly asks for it

Existence check: when a local path does not exist, **report the error truthfully** (never skip it silently).

## Token configuration

The script reads credentials from the **`MINERU_TOKEN`** environment variable (`scripts/_env.py` loads the repo-root `.env` automatically; an already-exported shell value takes precedence). When it is not configured the script exits immediately with a message — **never run without a token**. See `references/mineru_api.md` for how to apply for one.

---

## How to run

```bash
python "$PARSE" <input> [<input> ...] [--model-version vlm] [--output-dir ./outputs/lucas-pdf-parse]
```

- `input`: a local path or URL, multiple allowed; anything starting with `http(s)://` is treated as a URL
- `--model-version`: `vlm` (default) / `auto`
- `--output-dir`: defaults to `./outputs/lucas-pdf-parse`
- `--timeout`: per-task polling timeout in seconds (default 600)
- `--poll-interval`: polling interval in seconds (default 5)
- `--max-workers`: concurrency for local file uploads (default 5)

The CLI prints two sections (the AI gets everything in one call):

- `===RESULT===`: a JSON array, each item carrying `input` / `slug` / `state` / `output_dir` / `files`
  (`markdown` / `images_dir` / `layout_json` / `content_json` / `html` …)
- `===SUMMARY===`: `succeeded X / failed Y`

If a task fails, the script writes the error into that result's `error` field and also prints it to stderr — **report it verbatim, never conceal it**.

---

## Output schema (one item of the script's `===RESULT===`)

```
{
  "input": str,            # original input (path or URL)
  "slug": str,             # kebab-case, used as the subdirectory name
  "task_id": str,
  "state": "done" | "failed",
  "output_dir": str,       # .../{slug}/parsed, the unpacked MinerU result dir (done only)
  "zip": str,              # .../{slug}/{slug}.zip, raw result package (kept for verification)
  "files": {               # located key files (path strings; done only)
    "markdown": str,       # main Markdown
    "images_dir": str,     # directory of extracted images
    "layout_json": str,    # layout JSON (if present)
    "content_json": str,   # content list JSON (if present)
    "html" | "docx" | "tex": str  # listed when present in the result package
  },
  "error": str             # only when state=failed
}
```

---

## Main flow

```
parse-inputs → run-script → locate-markdown → report → save
```

1. **Parse the inputs**: split `$ARGUMENTS` into local paths / URLs; report truthfully for any local path that does not exist
2. **Run the script**: `python "$PARSE" <inputs> --model-version <v>` (defaults to vlm)
3. **Locate the output**: read `===RESULT===` and take each document's `files.markdown` and `images_dir`
4. **(Optional) spot-check quality**: `Read` the first few screens of the Markdown to confirm that layout / tables / formulas were restored properly; flag anything abnormal in the report
5. **Write the parse report**: `Read` `assets/parse-report-template.md` and fill in a lightweight report per the template
   (frontmatter + input / model / file list / one-sentence content overview / quality notes), written to
   `./outputs/lucas-pdf-parse/{slug}/{YYYYMMDDHHmmss}_{slug}_parse-report.md`
6. **Deliver**: the output directory + the Markdown path + one or two key points (what was parsed, how good it is); **do not paste the full Markdown inline again** — the result is already on disk and repeating it is redundant noise; add one sentence on the suggested next step (see §Handoff)

---

## Output and storage

- **Directory layout** (one slug directory per input; images live under `parsed/images/` so the Markdown renders directly):
  ```
  outputs/lucas-pdf-parse/{slug}/
    ├── parsed/                          # unpacked MinerU result package
    │   ├── *.md                         # main Markdown (layout restored)
    │   ├── images/                      # extracted images (Figure / Table)
    │   ├── layout_drawing.json          # layout geometry (if present)
    │   ├── content_list.json            # content list (if present)
    │   └── *.html / *.docx / *.tex      # kept when present in the result package
    ├── {slug}.zip                       # raw result package (kept for re-unpacking / verification)
    └── {YYYYMMDDHHmmss}_{slug}_parse-report.md   # parse report (AI generated)
  ```
  - The slug comes from the file name / last URL segment (kebab-case); follow the user's path when one is given
- **Keep image references as they are**: the Markdown produced by MinerU already references `images/` by relative path — **do not rewrite it**; adjust only when cross-directory references are genuinely required
- **Preserve frontmatter**: if the input is a Markdown file with frontmatter (rare), preserve its frontmatter
- **Keep delivery terse**: after writing to disk, return only the output directory + the Markdown path + one or two key points; **do not re-display the full Markdown inline**

---

## Handoff

This skill produces **raw material** (faithful Markdown + images) and is the **middle link** of the search → parse → read chain — leave "understanding" to the downstream skill:

- **`/lucas-paper-read`** (most common, next step on the main chain): close reading / critical appraisal based on this Markdown — more accurate than reading the PDF directly, and complex layouts (two-column / tables / formulas) stay intact with no figures lost
- **`/lucas`**: retrospective on problems this parse exposed in the skill (restoration quality, parameter choices, error handling)

> Example phrasing: after the output directory and key points, add "For close reading and critique, continue with `/lucas-paper-read` on this Markdown (more accurate than reading the PDF directly, no figures lost)."

---

## Quality floor

- **Faithful transport, no rewriting**: the Markdown from MinerU is a layout-restoration result — **do not rewrite it, do not summarize it, do not "polish" it**; when an obvious restoration error appears (misaligned table, garbled formula, missing figure), flag it in the report instead of **quietly editing the source**
- **Grounded in the output, no invention**: the one-sentence overview and quality notes in the report are based on the Markdown actually parsed; never fabricate content for a parse that failed
- **Report errors verbatim**: on failure, report the `error` field to the user as-is; do not conceal it and do not retry blindly
- **Not a substitute for close reading**: this skill outputs raw material (Markdown + images); for understanding, critique, and notes, go to `lucas-paper-read`

---

## Reference file index

| File | When to read |
|------|-----------|
| `references/mineru_api.md` | When you need the MinerU API endpoints, token application, task states, limits, and failure modes |
| `assets/parse-report-template.md` | When writing the parse report; copy it as the skeleton for this run's report (frontmatter included) |

---

## Version management

**Current version**: see `metadata.version` in the frontmatter and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**:
1. Bump `metadata.version` in the `SKILL.md` frontmatter
2. Add an entry to `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. Tell the user the version number and the key changes
4. When this skill's source directory or frontmatter gains, loses, or renames entries, run `link-project.sh` per the workspace conventions to sync the discovery layer

Version numbering: MAJOR (breaking change to the flow / output conventions) / MINOR (new parameter, new reference, extended script capability) / PATCH (wording, typos).

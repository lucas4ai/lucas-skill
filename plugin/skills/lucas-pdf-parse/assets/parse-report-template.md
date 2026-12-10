---
title: "PDF parse: <file name / slug>"
source_input: "<original input: local path or URL>"
model_version: "vlm"
task_id: "<MinerU task_id>"
parse_date: "<YYYY-MM-DD HH:MM:SS>"
page_count: <N or n/a>
generator: "lucas-pdf-parse@1.0.4"
---

# PDF parse report: <file name>

> Input `<source_input>`, model `<model_version>`; output written to `outputs/lucas-pdf-parse/<slug>/parsed/`.

## File list

| Artifact | Path |
|------|------|
| Main Markdown | `parsed/<name>.md` |
| Image directory | `parsed/images/` |
| Layout JSON | `parsed/layout_drawing.json` |
| Content list JSON | `parsed/content_list.json` |
| Raw result package | `<slug>.zip` |

## Content overview

One or two sentences on what the document is (type / topic / length), based on the parsed Markdown.

## Quality notes

Whether layout / tables / formulas / images were restored properly; list obvious problems here (misaligned tables, garbled formulas, missing figures, and so on); write "Layout restored cleanly" when there are none.

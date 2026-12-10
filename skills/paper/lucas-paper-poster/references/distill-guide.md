# Distilling poster_copy.json from a lucas-paper-read note

After reading the whole note, **Write** `poster_copy.json` once, checking it against `assets/poster_copy.schema.json` and `copy-budget.md`.

## Field mapping

| JSON | Note source |
|------|----------|
| `meta.*` | YAML frontmatter (title / authors / venue + year / slug) |
| `problem` | §1.1 research problem and pain points (condensed; do not copy long passages) |
| `contribution` | §1.2 core contributions |
| `method` | §2 overall pipeline + 2.2 key points (no full pseudocode) |
| `results` | §3 main findings + key numbers |
| `takeaway` | TL;DR conclusion sentence |
| `caveat` | TL;DR caveat, or the single most important sentence in §4.1 |
| `figures.method` / `.result` | see `figure-pick.md` (paths relative to the note directory: `imgs/...`) |
| `qr.paper_url` / `code_url` | resource-links block, or frontmatter `source`/`arxiv`/`doi`; `null` when absent |

## Prohibited

- Fabricating numbers, citations, or conclusions
- Adding figures from outside the PDF or the note
- Putting a whole paragraph of the long §4 critique on the wall
- Pasting note passages that exceed the budget verbatim (distilling is mandatory)

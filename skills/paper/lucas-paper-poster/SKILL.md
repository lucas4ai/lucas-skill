---
name: lucas-paper-poster
description: >-
  Generates a conference-size editable poster (60x36 in) from a lucas-paper-read reading note:
  distills the copy, uses only an existing imgs/ directory, generates the QR code, fills a fixed
  HTML template, enforces the FULL 90% content gate in at most 3 rounds, and exports poster.pptx.
  Use when the user mentions a paper poster, making a poster from reading notes, or exporting
  poster pptx. Not a replacement for the ResearchStudio paper2poster pipeline.
metadata:
  version: "0.1.2"
  author: lucas
  user-invocable: true
  command_hint: "[lucas-paper-read note .md or slug directory]"
allowed-tools: Read Write Edit Bash Glob Grep
---

# lucas-paper-poster — reading note → editable conference poster

**Role**: the side-branch deliverable that runs after `lucas-paper-read` has written its note. Upstream input is only the note plus `imgs/`; the middle layer is a fixed HTML canvas (60x36 in); the main deliverable is an **editable `poster.pptx`**. It keeps the QR code and the **FULL 90% gate (at most 3 rounds)**; it does not do narration, institution logo scraping, multi-axis style randomization, or paper2assets figure extraction.

## Division of labor with the rest of the toolkit

| Scenario | Skill |
|------|------|
| Close reading / reading note | `lucas-paper-read` (upstream) |
| **Poster pptx from a note** | **This skill** |
| ResearchStudio's full poster pipeline (multi-axis + long fill) | third-party `paper2poster` (not through this skill) |

## Triggers / non-triggers

- Trigger: making a poster from a reading note, paper poster, poster pptx, `/lucas-paper-poster`
- Non-trigger: a bare PDF that needs the full ResearchStudio pipeline → use `/paper2poster`; close reading only → `/lucas-paper-read`

## Main flow

```
resolve note → distill poster_copy.json → validate (≤2)
  → copy_figures → make_qr → fill_html
  → slack gate loop (≤3, FULL 90%) → export_pptx → report
```

1. **Resolve**: `python3 skills/lucas-paper-poster/scripts/resolve_note.py <path> --json`
2. **Read** the note + `Glob` `imgs/*`; follow `references/distill-guide.md` / `figure-pick.md` / `copy-budget.md` to **Write**
   `outputs/lucas-paper-poster/{slug}/poster_copy.json`
3. **Validate**: `validate_copy.py … --note-dir <note_dir>`; on failure shorten the JSON, **at most 2 times**
4. **Figures**: `copy_figures.py --copy … --note-dir … --outdir …`
5. **QR**: `make_qr.py --copy … --outdir …` (exits 1 when there is no URL; safe to continue, the scan area then stays hidden)
6. **HTML**: `fill_html.py --copy … --outdir …` → `poster.html`
7. **Fill gate (at most 3 rounds)**: see `references/fill-loop.md`
   `run_slack_gate.py <outdir>/poster.html`
   - exit 0 → go to export
   - non-zero → edit `poster.html` per the slack report, **≤ 3 gate runs in total**; if the third run still fails, export anyway with a warning
8. **PPTX**: `export_pptx.py --html <outdir>/poster.html --out <outdir>/poster.pptx`
9. **Deliver**: absolute path of the pptx (plus the html); state which figures and QR were used; one line of follow-up suggestions

### Canvas size

- Design canvas / HTML `@page`: **60x36 in** (matching paper2poster landscape)
- OOXML caps a single page side at 56 in, so `html2pptx` scales proportionally to about **56x33.6 in** (measurement still uses the 60x36 design viewport)
- v0.1 does **not** support portrait A0

### Explicit non-goals (v0.1)

- Narration TTS, institution logo scraping, random style/theme/header axes
- PDF figure extraction / paper2assets
- Staged-fill beyond 3 rounds; the html2pptx visual audit loop (this skill calls the one-shot `html_to_pptx`)

## Output layout

```text
outputs/lucas-paper-poster/{slug}/
├── poster_copy.json
├── poster.html
├── poster.pptx
├── imgs/
└── assets/qr/{paper,code}.png
```

## Reference file index

| File | When to Read |
|------|-----------|
| `references/distill-guide.md` | Before writing `poster_copy.json` |
| `references/copy-budget.md` | While distilling, or when shortening after a validate failure |
| `references/figure-pick.md` | When choosing `figures.*` |
| `references/fill-loop.md` | When running the slack gate after `fill_html` |
| `assets/poster_copy.schema.json` | Cross-checking fields (already enforced by the validate script) |
| `assets/templates/poster_landscape_60x36.html` | Do not hand-edit the source template; `fill_html.py` writes it into the outdir |

## Follow-up

- The main deliverable is the poster pptx itself; the `/lucas` side branch can review this skill's gate/distillation issues afterwards

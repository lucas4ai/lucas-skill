---
name: lucas-paper-search
description: >-
  Parallel multi-source literature search across eight open APIs (arXiv, DBLP, OpenAlex,
  OpenReview, Semantic Scholar, Crossref, DeepXiv, Sciverse) plus the model's own knowledge,
  covering English-language CS and engineering work and top venues (NeurIPS/ICLR/ICML).
  Use when the user mentions find papers, search papers, literature search, prior art,
  related work, or recent publications on a topic.
metadata:
  version: "2.1.5"
  author: lucas
  user-invocable: "true"
  command_hint: "[optional: search topic / year range / specific sources]"
allowed-tools: Read Write Bash WebSearch
---

# lucas-paper-search — Parallel Multi-Source Literature Search

**Core idea: the value of a literature search is complete recall — a missed paper can mean a missed citation or a duplicated research effort.**

`${SKILL_DIR}/scripts/search_papers.py` queries **arXiv / DBLP / OpenAlex /
OpenReview (NeurIPS/ICLR/ICML) / Semantic Scholar / Crossref / DeepXiv /
Sciverse** — eight open APIs — **in parallel**. The script **merges the results into one
table** (the complete index: pure data, printed straight by the script); the AI turns that
into a **research guide** (development lineage / research hotspots / recommended reading).

## Path conventions

- **`${SKILL_DIR}`**: this skill's root directory (the folder holding this `SKILL.md`). Under
  Claude Code it equals `CLAUDE_SKILL_DIR`; when loaded through a symlinked discovery layer it
  resolves to `skills/lucas-paper-search/`.
- For brevity, `$SEARCH` below stands for `${SKILL_DIR}/scripts/search_papers.py`.
  **Always invoke it by absolute path**, so `cd scripts && ...` does not fail under a different cwd.
- Search reports land by default in `./outputs/lucas-paper-search/{YYYYMMDDHHmmss}_{slug}.md` (follow the user's path when one is given).

## Division of labor with other skills

| Situation | Skill to use |
|------|----------|
| **Literature search / related work / prior art** | **this skill (lucas-paper-search)** |
| Close reading of a paper / critical assessment / reading notes | `lucas-paper-read` |
| Draft exists, polish its wording and structure | `lucas-paper-polish` |
| End-to-end Chinese invention patent workflow | `lucas-patent` |
| Retrospective on the problems this session exposed in a skill | `lucas` |

---

## Trigger conditions

- Explicit mentions: find papers, search papers, literature search, related work, prior art, recent publications, what was published on a topic in the last X years
- Slash command: `/lucas-paper-search`
- Named venues: NeurIPS / ICLR / ICML / ACL / CVPR, and so on

**Do not trigger**: the user only wants the details of a single known DOI/URL (a direct WebFetch is enough), or is citing existing references inside a `lucas-paper-polish` pass (no fresh search needed).

---

## Inputs (all inferred — never ask the user to confirm)

Derive them from the user message and run on the first turn:

- **query**: rewrite the user's question into one focused search phrase.
- **start_year** (int): use the year the user gives; for "the last 2 years", count back from today. Default: 2 years ago.
- **end_year** (int): default: the current year.
- **max_papers** (int): results per source. Default: 10.
- **sources**: which sources to query. Default: the eight API sources plus model_knowledge, in this canonical order (highest signal first, so the best results render first):
  `semantic_scholar open_alex arxiv openreview crossref dblp deepxiv sciverse model_knowledge`.
  Narrow the list only when the user explicitly asks for it.

---

## How to run

Preferred: call the CLI directly. Basic search:

```bash
python "$SEARCH" \
    --query "<QUERY>" \
    --start-year <YYYY> \
    --end-year <YYYY> \
    --max-papers 10
```

Restrict the sources:

```bash
python "$SEARCH" \
    --query "<QUERY>" \
    --start-year 2024 --end-year 2026 \
    --sources arxiv semantic_scholar openreview
```

Disable concurrency (rarely needed):

```bash
python "$SEARCH" \
    --query "<QUERY>" \
    --start-year 2024 --end-year 2026 \
    --no-parallel
```

When you need a structured dict rather than CLI text, call the function directly (rarely needed; see `references/programmatic_api.md`).

---

## Available sources

| Source | Key |
|:---|:---|
| arXiv | `arxiv` |
| DBLP | `dblp` |
| OpenAlex | `open_alex` |
| OpenReview | `openreview` |
| Semantic Scholar | `semantic_scholar` |
| Crossref | `crossref` |
| DeepXiv (semantic search over arXiv/bioRxiv/medRxiv) | `deepxiv` |
| Sciverse (structured metadata search) | `sciverse` |
| Model knowledge (the LLM recalls from training data, no API call) | `model_knowledge` |

Per-source dependencies, token requirements and failure modes are in `references/sources.md`.

---

## Output schema

`search_papers()` returns a **flat `list[dict]`**, cross-source deduped and ordered by canonical
source order, then by `publication_date` descending within a source. Each paper:

```
{
  "title": str,
  "authors": [str, ...],
  "year": int,
  "abstract": str,
  "url": str,
  "venue": str,
  "citation_count": int,
  "publication_date": str,
  "source": str,                 # primary source (the original source of the most complete record)
  "sources": [str, ...],         # every source that matched after dedup (includes the primary)
  "code_links": [str, ...]       # GitHub / HuggingFace / project-page links extracted from the abstract
}
```

The CLI prints two sections in one run (so the AI gets everything at once):

- `===DATA===`: the flat JSON array above, **with full abstract / citation_count** → for the AI to read and analyse.
- `===TABLE===`: the merged markdown table (7 columns) → for the AI to paste into the report verbatim.
- Last line: `Total: <M> unique papers (<H> hits before dedup) from <K> sources.`

Both sections are in the same order: item i of `===DATA===` ≡ row i+1 of `===TABLE===` → the guide
cites the table with `[n]` and the numbering stays stable.

---

## Dedup and link extraction (automatic in the script)

Before returning, the aggregator applies two automatic passes over all sources; the LLM does not
intervene by hand:

1. **Cross-source title dedup**: titles are normalized (lowercase, punctuation stripped, whitespace
   collapsed) and identical ones merge into one record, **keeping the best version** — **DBLP has the
   lowest priority** (DBLP carries no native abstract and too little information, so whenever a
   duplicate group contains any non-DBLP source the DBLP copy is dropped); among non-DBLP sources the
   record with the most complete fields wins (abstract 3, URL 2, each other metadata field 1;
   `citation_count=0` counts as a valid field). The merged record is displayed under its primary
   source and records every matching source (DBLP included) in `sources`. Papers without a title skip
   dedup and are kept as-is.
   - **Only cross-source duplicates with identical titles are merged; no paper is ever deleted by score** (see Important conventions).
2. **Code / project link extraction**: for every kept record, GitHub, HuggingFace, GitLab, Bitbucket
   and similar links are regex-extracted from the abstract into `code_links`, for the Code/Resource
   column in Step 1.

> Both steps are done by `search_papers.py`; **semantic relevance scoring and technical-lineage
> analysis** are the LLM's job (below) and never enter the script.

---

## Delivering to the user

After the search completes, the order is: **research guide (AI analysis) first → complete index
(straight from the script) after it → model_knowledge appendix**. Cognition first, complete index to
guarantee recall.

**Why full recall matters**: users of this skill are writing literature reviews, related-work surveys
or prior-art checks. The value comes from seeing the full hit set — a missed paper can mean a missed
citation or a duplicated research effort. The guide **supplements** the complete index, it does not
replace it; never collapse the index "to save space". The user can skim past what they do not need,
but cannot recover a paper that was never shown.

### Step 1: run the script, take DATA + TABLE

```bash
python "$SEARCH" --query "<QUERY>" --start-year <YYYY> --end-year <YYYY> --max-papers 10
```

The output contains `===DATA===` (JSON) and `===TABLE===` (markdown table). **Adopt TABLE verbatim** —
no reordering, no analysis, no scoring. Index table columns:

| # | Title | Author | Date | Venue | Code/Resource | Source |
|---|-------|--------|------|-------|---------------|--------|

- **#**: a global running number (equals the DATA index + 1).
- **Title**: clickable link on the paper URL; plain text when there is no URL.
- **Author**: list all when ≤3 authors; with >3 list the first 3 plus `et al.`.
- **Date**: `YYYY-MM`; fall back to `year`; otherwise `—`.
- **Code/Resource**: from `code_links` (GitHub → `[code]`, HuggingFace → `[model]`); otherwise `—`.
- **Source**: every matching source, primary first, comma-separated.

When a source errors: the script prints the error to stderr — **report it as-is, never hide it**.

### Step 2: research guide (AI analysis, cognition first)

After reading `===DATA===`, write three sections in a **fixed order**. Cite papers by their index-table `[n]`.

1. **Technical development lineage**: a mermaid `flowchart TD` whose nodes are the key papers/methods
   (labelled `[n]`) and whose edges are evolution relations, layered top-down by time (foundational at
   the top, emerging at the bottom). Under the diagram add three to five sentences: starting point
   (foundational work) → key turning point → current mainstream → emerging direction; note how the
   dominant venues and citation magnitudes shift over time. **Stay restrained, do not expand on single
   papers** (deep reading is `lucas-paper-read`'s job).
2. **Research hotspots**: cluster all hits into 3–6 themes, one row each: `Theme | one-line description | representative papers [n] | trend (↑→↓) | counts (papers in this theme)`. Judge by
   papers per cluster, `citation_count` and temporal distribution.
3. **Recommended reading**: the 3–5 most relevant and most influential papers for the user's original
   query, ordered foundational → newest, each as `[n] title — one-line reason`. Reasons combine
   semantic relevance, `citation_count` and venue prestige — **this is where scoring judgement lands**;
   there is no separate score column.

---

## The model_knowledge source

`model_knowledge` differs from the other sources: no API, no script call. After the CLI search
returns, recall a further 5–10 papers matching the query and year range from your own training data
and present them as a separate source.

### Why include it

API search is high precision but low recall, and that shows up in two predictable cases:
1. **Foundational older work**: papers practitioners always cite but keyword search misses (e.g.
   searching a recent variant never surfaces the original BERT / ResNet paper).
2. **Cross-disciplinary classics**: work living in venues that APIs index poorly.

Model recall complements the APIs by surfacing the papers "everyone knows" that a fresh keyword
search does not necessarily return.

### How to fill it

After the CLI run:

1. Recall what you know about the query topic.
2. List up to 10 training-data papers matching the query and year range, with: title, main authors, year, venue, one-line relevance reason.
3. **Dedup** against the API results — if a paper already appears in any API source, do not repeat it under `model_knowledge`.
4. **State confidence honestly**. The model_knowledge column has no citation counts and no live URLs; if you are unsure whether a paper is exactly as you remember, mark it `(uncertain — verify)` in the table instead of presenting it as confirmed.

### Why honesty matters

Fabricating paper titles is the classic LLM failure mode for this task. A fake "Smith et al., 2023,
NeurIPS" looks exactly like a real one in a markdown table, and the user cannot tell. The point of this
source is to surface **real papers the APIs missed**, not to pad the count. If you cannot recall ≥5
papers with reasonable confidence, give fewer; an empty model_knowledge section is honest and
acceptable.

### Presentation format

`model_knowledge` **never enters the index table** (no JSON, no script involvement). After the CLI run,
the AI lists the recalled papers as an **appendix** at the end of the report, separate from the API
index table:

```
## Appendix: model_knowledge supplementary candidates (N papers, may include uncertain entries)

| Title | Main authors | Year | Venue | One-line relevance reason |
|-------|--------------|------|-------|---------------------------|
| [Title](https://scholar.google.com/scholar?q=Title) | Jane Doe | 2018 | NeurIPS | foundational; frequently cited by recent X work |
| [Title](...) | .. | 2024 | ICLR | (uncertain — verify) |
```

Titles may link to a search query (Google Scholar / arXiv search) rather than a canonical URL, since
there is no verified link.

---

## Examples

User: "Find papers on diffusion policy in robotics from 2023 to 2024."

Run (`$SEARCH` as defined in Path conventions):
```bash
python "$SEARCH" \
    --query "diffusion policy robotics" \
    --start-year 2023 --end-year 2024 \
    --max-papers 10
```

Search specific sources only:
```bash
python "$SEARCH" \
    --query "diffusion policy robotics" \
    --start-year 2023 --end-year 2024 \
    --sources arxiv openreview semantic_scholar \
    --max-papers 10
```

Then read the output and summarise it by the rules above.

---

## Important conventions

- **Write the search report to disk.** After the search, write a markdown file to
  `./outputs/lucas-paper-search/{YYYYMMDDHHmmss}_{slug}.md` following `assets/report-template.md`.
  - **Frontmatter is mandatory at the top**: at least `title`, `query`, `sources`, `year_range`,
    `total_hits` (before dedup, the CLI last-line `H`), `unique_papers` (after dedup, `M`),
    `generated_at`, `generator` (this skill's name and version).
  - Body order: **research guide (three sections) → complete index (script TABLE verbatim) → model_knowledge appendix**, never truncated.
- **The table is pure data.** The index table = the script's `===TABLE===` adopted verbatim; the AI
  does not reorder it, score it, or add or drop columns. Scoring / clustering / lineage judgement
  **appears only in the guide**.
- **Show the full report inline too.** Return the complete report inline — the three guide sections +
  the full index table + the appendix — never collapsed.
- **Dedup ≠ deletion.** Cross-source dedup only merges duplicate entries with identical titles (keeping
  the best version — DBLP lowest priority, see above) and never discards a paper.
- **Never ask for confirmation.** All inputs are inferred (see Inputs). Run on the first turn.
- **Report errors as-is.** When a source fails, relay the stderr message to the user truthfully rather
  than hiding it or retrying blindly.
- **Close delivery with a handoff.** When delivering the written report, add one line on the most
  relevant next step alongside the path and key points (see Handoff).

---

## Handoff

Once the guide and index are written, close the delivery with one line on the most relevant next step.
This skill is the **starting point** of the search → parse → read chain:

- **`/lucas-pdf-parse`** (most common, the next link in the chain): parse the PDF of the paper picked
  from "Recommended reading" into clean Markdown — complex layouts (two-column / formula-dense /
  table-heavy) survive intact and images are not lost.
- Then hand that Markdown to **`/lucas-paper-read`** for close reading (full chain: search → parse →
  read; more accurate than reading the PDF directly and no figures are lost).
- **`/lucas`**: retrospective on the problems this search exposed in the skill (query construction,
  source selection, dedup / guide quality).

> Sample wording: after the report path and key points, add "Pick the one you want to read deeply, run
> `/lucas-pdf-parse` to turn it into Markdown, then `/lucas-paper-read` to read it closely (more
> accurate than reading the PDF directly, and no figures are lost)."

---

## Reference file index

| File | When to read |
|------|--------------|
| `references/sources.md` | When you need each API source's dependencies, token requirements or failure modes |
| `references/programmatic_api.md` | When you need to call `search_papers()` directly and consume the structured dict |
| `assets/report-template.md` | When writing the search report to disk; copy it as the skeleton (frontmatter included) |

---

## Versioning

**Current version**: see `metadata.version` in the frontmatter and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**:
1. Bump `metadata.version` in the `SKILL.md` frontmatter
2. Add an entry to `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. Tell the user the version number and what changed

Version rules: MAJOR (breaking workflow/output-spec change) / MINOR (new source, new prompt, new reference) / PATCH (wording, typo).

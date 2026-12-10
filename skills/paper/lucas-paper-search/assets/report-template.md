---
title: "Literature search: <short QUERY description>"
query: "<the actual search phrase sent>"
sources: [semantic_scholar, open_alex, arxiv, openreview, crossref, dblp, deepxiv, sciverse]
year_range: [<START>, <END>]
max_papers_per_source: <N>
total_hits: <H, before dedup, from the CLI last line>
unique_papers: <M, after dedup, from the CLI last line>
generated_at: "<YYYY-MM-DD HH:MM:SS>"
generator: "lucas-paper-search@2.1.5"
---

# Literature search report: <short QUERY description>

> Years `<START>`–`<END>`, hits from `<K>` sources; **<M>** papers after cross-source dedup, all listed in the index table below — skim it to confirm nothing is missing.

---

## 1. Research guide

> Analysed from the script's `===DATA===` section (full abstract / citation_count); cite papers by their index-table `[n]`.

### 1.1 Technical development lineage

```mermaid
flowchart TD
    A["Foundational work [n]"] --> B["Key turning point [n]"]
    B --> C["Current mainstream [n]"]
    B --> D["Emerging direction [n]"]
```

Starting point (foundational [n]) → key turning point → current mainstream → emerging direction; how dominant venues and citation magnitudes shift over time. Three to five sentences, restrained, no single-paper expansion.

### 1.2 Research hotspots

| Theme | Description | Representative papers | Trend | counts |
|-------|-------------|----------------------|-------|--------|
| Hotspot A | one-line description | [1][3] | ↑ | 6 |
| Hotspot B | one-line description | [5][8] | → | 4 |
| Hotspot C | one-line description | [2] | ↓ | 2 |

### 1.3 Recommended reading

3–5 papers ordered foundational → newest, one line of reasoning each (combining relevance / `citation_count` / venue prestige):

- **[n]** Title — one-line reason
- **[n]** Title — one-line reason

---

## 2. Complete index

> The script's `===TABLE===` section pasted verbatim; 7 columns, numbering matching the guide's citations one to one.

| # | Title | Author | Date | Venue | Code/Resource | Source |
|---|-------|--------|------|-------|---------------|--------|
| 1 | [Title](url) | A, B et al. | 2024-03 | NeurIPS | [code](github url) | arxiv, semantic_scholar |
| 2 | [Title](url) | C | 2023-11 | ICLR | — | openreview |

---

## Appendix: model_knowledge supplementary candidates

> Not available from the CLI; the AI recalls them from training data, dedups against the API results, and marks doubtful entries `(uncertain — verify)`. Fewer or none is fine.

| Title | Main authors | Year | Venue | One-line relevance reason |
|-------|--------------|------|-------|---------------------------|
| [Title](https://scholar.google.com/scholar?q=Title) | Jane Doe | 2018 | NeurIPS | foundational; frequently cited by recent X work |

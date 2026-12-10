---
name: lucas-paper-read
description: >-
  Deep-reads one academic paper (PDF / link / arXiv ID / pasted text) and produces a structured
  reading note covering core contributions, method overview, critical assessment and reusable
  takeaways, combining a six-dimension close-reading framework with multi-perspective critique
  (including the strongest counterargument), from the reader's viewpoint — not a referee report
  for the authors. Use when the user mentions read this paper, paper read, deep-read this paper,
  walk me through this paper, what is this paper about, is this paper worth reading, reading
  notes for a paper, or a critical assessment of a paper.
metadata:
  version: "1.10.5"
  author: lucas
  user-invocable: true
  command_hint: "[paper path / arXiv ID / URL / pasted text]"
allowed-tools: Read Write Bash WebFetch
---

# lucas-paper-read — Close Reading and Critical Assessment of a Paper

**Core idea: understanding a paper is not restating what it says — it is judging why it matters, where it is trustworthy, where it is doubtful, and what it is worth to me.**

Take one paper as input (PDF / `.tex` / `.md` / arXiv ID / URL / pasted text), take it apart layer by layer with the **six-dimension close-reading framework**, pressure-test it with **five critical lenses** (including the strongest counterargument), and finally land a structured reading note on disk. Everything is framed from the **reader's viewpoint**: the goal is to genuinely absorb the paper yourself and leave a reusable note behind, not to write a referee report or an accept/reject decision for the authors.

## Division of labour inside this workspace

| Situation | Skill to use |
|------|----------|
| Literature search / finding papers / related work | `lucas-paper-search` |
| **Close-reading one paper / critical assessment / reading note** | **this skill (lucas-paper-read)** |
| Polishing an existing draft | `lucas-paper-polish` |
| End-to-end workflow for a Chinese invention patent | `patent-skills` |
| Retrospecting problems a skill exposed in this session | `lucas` |

**Handoff from `lucas-paper-search`**: once search has produced a candidate list, pick out the paper worth a deep read and hand it to this skill. Search owns "find them all"; this skill owns "read one through".

---

## Trigger conditions

- Explicit mentions: read this paper, close-read it, walk me through this paper, what is this paper about, explain this paper, is this paper worth reading, reading note
- Slash command: `/lucas-paper-read`
- An arXiv ID / paper URL / PDF path is given and the user wants to understand its content

**Does not trigger**:
- The user only wants to search for related papers (→ `lucas-paper-search`)
- An existing draft needs polishing (→ `lucas-paper-polish`)
- The user only wants one known fact / the details of a DOI (a plain WebFetch is enough, no close-reading flow needed)
- A referee report is needed for a submission decision (this skill takes the reader's viewpoint; its output can be rewritten for that purpose)

---

## Input

The paper source is **resolved automatically from `$ARGUMENTS` and the conversation context**; only when no paper can be found at all do you **ask once** where it is (a reading task cannot proceed without input — this is the only question you are allowed to ask):

- **File path**: `/path/to/paper.pdf`, `./papers/foo.tex`, `bar.md` — use `Read` (PDF paging is supported)
- **arXiv ID**: `2310.12345` or `arXiv:2310.12345` — prefer `WebFetch` on `arxiv.org/html/<id>` (full-text HTML, best suited to close reading and convenient for extracting figure URLs to embed in the note); if no HTML version exists, download the PDF and read it with `Read` in chunks; the `abs` page only fills in metadata
- **URL**: any paper page — fetch it with `WebFetch`
- **Pasted text**: the user drops the title + abstract / body straight into the conversation — read it directly

**How deep to read** (inferred automatically, never asked):
- Short paper (abstract + body of 4 pages or less): read the whole text
- Long paper (PDF of more than 10 pages): read in chunks (the `pages` argument of `Read`, 5 pages at a time); abstract / intro / method / results / conclusion are mandatory, related work and appendix are skimmed as needed
- When the user says "just the method" or "just the experiments", focus on those sections but still deliver the full note skeleton

---

## Main flow

```
locate → read-full → six-dim-read → critique-lenses → note → save
```

1. **Locate the paper**: resolve `$ARGUMENTS`; if not found → **ask once** where the paper is, then continue
2. **Read the full text**: read it following the "how deep to read" policy; chunk long PDFs (the `pages` argument of `Read`, 5 pages at a time); keep an eye out for figures and **build a figure list** — for each figure worth keeping record "Figure number → content → home section (2.1 architecture / 2.2 modules / 3.1 results)", then download it into `{slug}/imgs/` (named `figX_<content>.jpg`). **Downloading is a commitment to embed**: every figure that enters `imgs/` must be referenced by `![]()` in the body, otherwise the Step 5 self-check reports it as an orphan figure
3. **Six-dimension close read (guidance)**: `Read` `references/reading-dimensions.md` and **examine** the paper through the six entry points — this is internalized guidance while interpreting the paper, **not the output structure of the note**; there is no need to fill in a row per dimension
4. **Critical lenses (guidance)**: `Read` `references/critique-lenses.md` and **hunt for problems** with the five lenses — likewise guidance rather than output structure; weave the genuinely valuable findings into **natural critical prose**, without pasting lens labels on them
5. **Land the note**: `Read` `assets/reading-note-template.md` and **fill it in section by section, strictly following the template** (YAML frontmatter included); if a section has no content write `n/a` plus the reason — **never delete a section**; write to `./outputs/lucas-paper-read/{slug}/{YYYYMMDDHHmmss}_{slug}.md`, copying the source figures into the sibling `{slug}/imgs/` directory (follow the user's path when one is specified).
   **Run the figure-integrity self-check after writing**: `python3 skills/lucas-paper-read/scripts/check_imgs.py outputs/lucas-paper-read/{slug}/`, which verifies that every figure in `imgs/` is referenced by `![]()` in the body; if it reports orphan figures → embed them into the right section (2.2 modules / 3.1 results), or, once they clearly carry no independent information, delete them from `imgs/` — **never leave a "downloaded but unused" orphan figure**
6. **Deliver**: the note path plus one or two sentences of explanation (one-line positioning of the paper + verdict); **do not inline the full note again** — the complete content is already on disk and reprinting it is redundant noise; add one line of follow-up suggestion (see §Follow-up handoffs)

---

## Six-dimension close-reading framework (summary)

**Role**: the six dimensions are **examination entry points** while interpreting (they help you look at the paper from every side), not the output structure of the note — the note's critical assessment is written as natural prose, not matched dimension by dimension. Details in `references/reading-dimensions.md`.

| Dimension | Question it answers | What the reader gains |
|------|-----------|----------|
| 1. Positioning and contributions | What is the research question? What is the core claim? How does it differ from existing work? | Knowing where this paper sits in the field |
| 2. Method and design | How was it done? What are the key assumptions? What data / experimental setup? | Being able to judge whether the method is sound and reusable |
| 3. Results and evidence | What are the main findings? How strong is the evidence? Do the data support the conclusions? | Telling "proved" apart from "hinted at" |
| 4. Logic and argumentation | Is the argument chain complete? Any leaps / overgeneralization? What is the strongest counterargument? | Not being swayed by fluent writing |
| 5. Writing and presentation | Is it clear? Are figures and tables self-consistent? Is notation consistent? | One side signal on credibility |
| 6. Reusability and impact | What use is it to me? Methods / data / ideas worth borrowing? Worth citing? | Turning the paper into your own asset |

---

## Critical lenses (summary)

**Role**: the five lenses are **ways to poke holes** while interpreting (they help you find problems), not the output structure of the note — findings are woven into the critical prose without lens labels and without row-by-row mapping. Details in `references/critique-lenses.md`. The five lenses as examination angles:

| Lens | What to do |
|------|--------|
| Assumption stress test | Find the key assumptions the paper's validity rests on and ask of each "what if it does not hold" |
| Strongest counterargument | Stand on the opposite side and construct the strongest rebuttal of the paper's core claim (adopted from the Devil's Advocate of academic-paper-reviewer) |
| cherry-picking / confirmation-bias detection | Check whether only favourable results are picked out, unfavourable experiments hidden, or wording leading |
| The "so what" test | Even if the conclusion fully holds, what does it actually change for the field / for practice |
| Alternative explanations | Are there other explanations for the same results (confounding, selection bias, weak baselines) |

---

## Output and storage

- **Directory structure** (one folder per paper, figures under its `imgs/` so that they render in the note):
  ```
  outputs/lucas-paper-read/{slug}/
    ├── {YYYYMMDDHHmmss}_{slug}.md   # reading note
    └── imgs/                         # copied source figures (Figure / Table images)
  ```
  - The slug comes from the paper title or the arXiv ID (kebab-case) and doubles as the folder name; follow the user's own path when one is specified
  - Example: `outputs/lucas-paper-read/diffusion-policy-robotics/20260714143022_diffusion-policy-robotics.md` + `imgs/fig1_arch.jpg`
- **Figure copying**: every source figure cited in the note is **copied into `{slug}/imgs/`** and displayed directly in the body through the relative path `![](imgs/figX_xxx.jpg)`; writing only "see the original figure at …" as a text path is forbidden (it breaks across directories and cannot be viewed)
- **Template**: `assets/reading-note-template.md` (copy and fill); the note carries YAML frontmatter (`title`/`authors`/`year`/`venue`/`arxiv`/`doi`/`read_date`/`verdict`/`slug`/`tags`) so that it can later be retrieved by verdict / tag
- **Lean delivery**: after writing, return only the path plus one or two key points (paper positioning + verdict), **do not inline the full note again** — the full content is already written to file and reprinting it is redundant noise

---

## Follow-up handoffs

Once the reading note is on disk — this skill is the **end** of the "search → parse → read" main chain, and the note is the final deliverable. Everything that follows lies outside the main chain (ordered by how often it is used):

- **`/lucas-paper-poster`**: distil this note + `imgs/` into a conference-sized (60×36 in) **editable poster pptx** (QR included; no re-extraction of figures from the PDF)
- **`/lucas-paper-search`**: use the related-work leads / key method names in this paper to **search back out** for similar papers, expanding "read one through" into "see the whole area" (back to the start of the main chain for another round)
- **`/lucas`**: retrospect the problems this skill exposed during this deep read (use of the six dimensions / five lenses, template filling, the depth-of-read judgement)

> Phrasing example: after the note path + verdict, add one line — "For a conference poster, `/lucas-paper-poster` can turn this note into an editable pptx; to expand along this paper, `/lucas-paper-search` can search back out for similar papers."

---

## Reading note structure

The note's structure and fields **follow `assets/reading-note-template.md`** — when generating, fill it in section by section strictly following the template. Metadata goes **only in the YAML frontmatter** and is not repeated in the body. **Directly under the H1 title sits a multi-line blockquote** that preserves the paper itself and its associated resource links in full (paper page / code / dataset / project page / demo, one per line, `n/a` if none) — see "Template conventions". Main sections:

- **TL;DR**: a 2–3 sentence summary that can travel on its own (core claim + key evidence + main caveat)
- **1. Paper Overview**: 1.1 research question, pain point and motivation (**research question / pain point / motivation · why it matters / field positioning** — all four points) / 1.2 core contributions / 1.3 related-work lineage (a mermaid flowchart)
- **2. Method Overview**: method route, key assumptions, data / experimental setup; **first one paragraph walking through the overall processing pipeline** (module composition + data flow); then explain each module's **implementation principle** in depth (2.2); when the paper has pseudocode / an algorithm, **retell it and read it step by step** (2.3)
  - 2.1 Architecture diagram (if the paper has an architecture figure, embed the original and **do not add a redundant mermaid redraw**; redraw a simplified mermaid diagram only when the paper has no figure at all)
  - 2.2 Module details (for each module **explain the implementation principle in depth**: input → processing → output, plus why it is designed this way and the key parameters; **not a parameter checklist**)
  - 2.3 Algorithm / pseudocode (**when the paper provides one, retell it and read the key steps step by step**; never invent pseudocode the paper does not have; `n/a` when absent)
- **3. Key Results**: main findings, strength of evidence, the evidence that most supports the conclusion; **every important experiment comes with its source figure / table and a point-by-point reading of the key results**
  - 3.1 Key result figures / tables (copy source figures into `imgs/` and display them with `![]()`; tables are always reproduced as markdown, so transcribe them even when the source table is an image)
- **4. Critical Assessment and Value** (merged detail): 4.1 critical assessment (natural prose, with the six dimensions + five lenses as internalized guidance) + 4.2 limitations and reproducibility + 4.3 reusable takeaways and next steps
- **Verdict**: deep read recommended / skim / skip + the reason

Sections 1–3 interpret the paper's content — the factual layer, **rich and not to be simplified**; section 4 is the reader's assessment.

---

## Template conventions

- **Metadata only in the frontmatter**: title/authors/year/venue/arxiv/doi/source/read_date/verdict/slug/tags go into YAML; the body does not list a separate metadata section
- **Resource link block (under the H1, before the TL;DR)**: directly under the H1 `# Reading Note: <title>` sits a **multi-line blockquote** that preserves the paper itself and its external links in full — **the paper page (arXiv abs / PDF / DOI, taken from the frontmatter `arxiv`/`doi`/`source`)** plus code repository / dataset / project page / demo / leaderboard and so on (gather the external links from the abstract / intro / footnotes / appendix); **one link per line** (in the form `> - Paper: <url>`), listing as many as there are, and `> n/a` when there are none. **Never drop or truncate a URL** — this is the reader's first entry point for reproduction / follow-up. Example:
  ```
  > **Resources**
  > - Paper: https://arxiv.org/abs/xxxx.xxxxx
  > - Code: https://github.com/org/repo
  > - Dataset: https://huggingface.co/datasets/xxx
  > - Project page: https://project-url
  ```
- **Fill in every section, delete none**: every section of the template (including sub-bullets) must appear in the note; where there is no content write `n/a` plus the reason
- **Frontmatter required fields**: `title`/`read_date`/`verdict`/`slug` are required; other fields are left as empty strings / empty arrays when absent
- **The critical assessment is natural prose**: the six dimensions and five lenses are **internalized guidance**, never a fixed output structure matched item by item, and no framework labels are attached; findings are woven into the prose; a strong counterargument may be set out separately (not mandatory); an overall credibility judgement must always be present
- **Fact vs. assessment**: sections 1–3 (Paper Overview / Method Overview / Key Results) are objective description; section 4 (Critical Assessment and Value) is the reader's assessment and is marked with an "Assessment:" prefix or an unmistakably evaluative tone
- **Rich interpretation, fine-grained assessment**: write Paper Overview / Method Overview / Key Results in full; section 4 merges critical assessment + limitations/reproducibility + reusable/next steps into three sub-points, where 4.2/4.3 keep one line per item without expansion
- **Related work as a flowchart**: section 1.3 uses a mermaid flowchart to show how related work developed toward this paper; nodes are labelled "work + authors year", arrows denote development / inspiration relations, and this paper's method is highlighted as the endpoint
- **mermaid diagrams: semantic node IDs, and commentary refers to content, not letter IDs**: use **semantic slugs** for mermaid node IDs (kebab- or snake-case work/module names such as `doclayout_yolo`, `mask_head`), **never meaningless letters like A/B/C** — letters are only syntax placeholders; the lineage / divergence commentary under a diagram always refers to **node content (work name + year / module name)** and **never uses references such as "A→B→C" or "DLAFormer (I)" to node letter IDs**, which would send readers back to the diagram to look up letters. This applies to both the 1.3 related-work flowchart and the 2.1 architecture diagram
- **List marker rules: unordered for parallel items, ordered line-by-line for steps, no cramming `1.` `2.` `3.` or (1)(2)(3) into a paragraph**: parallel points always use an unordered list (`-`), one per line — **do not cram numbered markers into one paragraph**; if you want points, put them on separate lines as list items. **Genuine steps / stages / progressions ("processing in N steps", training / inference pipelines, multi-stage encoder aggregation, feature-pyramid paths) always use an ordered list `1.` `2.` one per line, never (1)(2)(3) inline in a paragraph**; parallels without progression (multiple contributions, multiple assumptions, multiple findings, multiple cautions) use unordered `-`, not ordered
- **Split paragraphs where you can; do not compress into long blocks**: when one paragraph packs several semantically independent points (multiple mechanisms / reasons / conditions / sub-capabilities), **split it into an unordered list or separate paragraphs** to make it scannable; keep a single paragraph only when the ideas are genuinely coherent and form one complete argument. The goal is readable source and clean rendering, not cramming related information into one block
- **No hard line breaks inside a paragraph (one paragraph, one line)**: body paragraphs and every list item are **written on one line** in the source; never fold mid-sentence at column width (e.g. do not break after "…linear attention via" and continue "Kimi Linear develops into…" on the next line); separate paragraphs with blank lines, one list item per line. Hard breaks make the source and some renderers treat one paragraph as several (a visual paragraph split); together with the previous rule — **split into lists / paragraphs where semantics call for it, keep semantically coherent paragraphs on one line** — neither relies on mid-sentence folding. Follows the "Document output conventions" in CLAUDE.md
- **Explain the method thoroughly**: one paragraph on the overall pipeline + **each module's implementation principle explained in depth** (input → processing → output, plus design rationale and key parameters — not a pile of bullet points) + the paper's pseudocode retold with a step-by-step reading + a concrete example wherever the exposition is abstract (numbers / scenario / comparison); a reader who has not read the paper must be able to follow
- **Copy and embed figures (both method and results need figures)**: every source figure is **copied into `{slug}/imgs/`** and displayed directly in the body with `![](imgs/figX_xxx.jpg)`; absolute URLs are fine for online sources such as arXiv HTML. **Never write only "see the original figure at …" as a text path** — it must be embedded visibly, otherwise the link breaks and nothing shows
- **When a source figure exists, do not add a mermaid redraw (overlap conflict)**: if a section already embeds a source figure (architecture figure / results figure and so on), **do not draw an extra mermaid redraw alongside it** — two overlapping versions conflict and only add noise; mermaid is for the cases where the paper has no corresponding figure and you must summarize a visualization yourself (typically the 1.3 related-work lineage). Source figure and mermaid are mutually exclusive, never both
- **Only retell pseudocode the paper already has**: when the paper provides an Algorithm / pseudocode, retell it in full and explain the key steps (what this step computes, and why); **never invent pseudocode the paper does not have**; when the paper has no explicit algorithm, write `n/a`
- **Show tables wherever possible**: key result tables are always reproduced as markdown (transcribe tables that are images in the source and note "see Table X in the original"); do not stop at the conclusion — put the key numbers that support it on the page
- **Mark uncertainty**: anything you did not understand or are guessing at is marked `(uncertain)`
- **Math in proper LaTeX (inline `$`, display `$$`, and actively repair broken formulas)**: inline formulas use a single dollar sign `$...$` (e.g. `$x_t$`, `$\alpha+\beta$`), and a formula on its own line uses `$$...$$` (with a blank line before and after). **Actively repair LaTeX that was broken during transcription** — subscripts and superscripts with `_`/`^`, Greek letters as standard macros such as `\alpha \beta \gamma`, operators as `\times \cdot \sum \prod \frac{}{}` instead of bare characters, missing `{}` and delimiters restored; turn OCR / HTML transcription garbage back into renderable LaTeX wherever possible (e.g. `x2`→`$x_2$`, `θ`→`$\theta$`, `a^b c`→`$a^{bc}$`) — do not paste broken or half-finished formulas into the note. When a variable symbol first appears in prose, also use inline `$...$`, consistent with the paper's notation
- **Do not write formula expressions in areas that do not render LaTeX, such as mermaid / code blocks**: mermaid diagrams (node labels, edge labels) and ``` code blocks / pseudocode blocks **do not render `$...$` / `$$...$$`** — the LaTeX delimiters show up as literal characters and can even trigger mermaid syntax errors. To express math / logic inside those areas **use words and short symbols instead** (in a mermaid node write "offset along the chord normal" instead of `$d_i$`; in pseudocode write `sigmoid(...)` or "sigmoid" instead of `$\sigma$`); formal formulas belong in the body with `$$` / `$` (see the previous rule). If a mermaid node or a pseudocode step must carry a formula, **move the formula out into a `$$` block in the body** and keep only words / plain symbols inside the block

## Quality floor

- **Grounded in the paper, never invented**: point every assessment at a concrete section / figure / formula wherever possible; say plainly "this part was not read clearly" where you could not read it — never fabricate details
- **Explain the core content in depth, give examples where it is complex**: methods / algorithms / core mechanisms must be explained thoroughly — **one paragraph on the overall pipeline first** (module composition + how data flows), then for each module "what it is, why it is designed this way, how it works, what role it plays", **explaining the implementation principle (input → processing → output) rather than piling up a parameter list**; **retell the pseudocode the paper already has and read it step by step — never invent an algorithm the paper does not have**; when the exposition is too abstract, add one concrete example (a number, a scenario or a comparison) so that a reader who has not read the paper can follow
- **Separate fact from judgement**: what the paper states uses objective tone, the reader's assessment uses an "Assessment:" prefix — never blur the two
- **Critique constructively**: when pointing out a problem, also state "to reuse / borrow from this work, X must first be verified"
- **Reader's viewpoint**: no accept/reject decision, no referee-report tone; the note is for your own future re-reading
- **Mark uncertainty honestly**: when your understanding of some part of the paper is incomplete, mark it `(uncertain)` in the note instead of pretending to have understood it
- **No idle figures**: every figure in `imgs/` must appear at least once in the body through `![]()`; run `scripts/check_imgs.py` after writing and embed or delete any orphan figure it reports — "downloaded but never embedded" is not allowed
- **Does not replace search**: when the deep read reveals a need to look up related work / find more similar papers, point the user to `lucas-paper-search` rather than running WebFetch searches yourself — this skill only reads the one paper it was given

---

## Reference file index

| File | When to Read |
|------|-----------|
| `references/reading-dimensions.md` | During the six-dimension close read: criteria, red flags and examples per dimension |
| `references/critique-lenses.md` | While executing the critical lenses: methods and examples for the five lenses |
| `assets/reading-note-template.md` | When writing: copy it as this reading note |

---

## Version management

**Current version**: see the frontmatter `metadata.version` and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**:
1. bump `metadata.version` in the `SKILL.md` frontmatter
2. write to `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. tell the user the version number and the key changes
4. when this skill's source directory or frontmatter gained / lost / renamed anything, run `link-project.sh` as the workspace convention requires to sync the discovery layer

Version numbering: MAJOR (breaking process / output conventions) / MINOR (new dimension, new lens, new reference) / PATCH (wording, typo).

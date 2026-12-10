---
title: "<Paper title>"
authors: ["..."]
year:
venue: ""
arxiv: ""        # arXiv ID, e.g. 2310.12345; leave empty if none
doi: ""
source: ""       # paper source: URL / file path / arXiv ID
read_date: ""    # YYYY-MM-DD
verdict: ""      # recommend / skim / skip
slug: ""         # file-name slug, e.g. diffusion-policy-robotics; also the output folder name
tags: []         # topic tags, e.g. [diffusion-policy, robotics, rl]
---

<!-- Reading-note template — lucas-paper-read fills this in section by section -->
<!-- Metadata lives only in the frontmatter; the body starts at TL;DR -->
<!-- Filling rules: replace [...] with real content; write n/a plus a reason when there is nothing; mark uncertainty with (uncertain) -->
<!-- The interpretation (TL;DR through Key Results) is rich and not to be simplified: explain every module's implementation principle (not just a parameter list), retell the paper's pseudocode step by step, copy figures into imgs/ and display them with ![](imgs/xxx) -->
<!-- Math in proper LaTeX: inline `$...$`, display `$$...$$` (blank lines around), and actively repair formulas broken in transcription (see "Template conventions" in SKILL.md) -->
<!-- No hard line breaks inside a paragraph: body paragraphs and each list item are written on one line, never folded mid-sentence at column width (a paragraph split across lines = a visual paragraph break); separate paragraphs with blank lines (see "Template conventions" in SKILL.md + "Document output conventions" in CLAUDE.md) -->
<!-- The critical assessment is natural prose (the six dimensions + five lenses are only internalized guidance) -->

# Reading Note: <Paper title>

<!-- Resource link block: directly under the H1, a multi-line blockquote preserving the paper itself (arXiv/PDF/DOI) and its associated GitHub / dataset / project page / demo links, one per line; n/a if there are none. Never drop or truncate a URL -->
> **Resources**
> - Paper: [url or n/a]
> - Code: [url or n/a]
> - Dataset: [url or n/a]
> - Project page: [url or n/a]

## TL;DR

<!-- 2–3 sentences that can travel on their own: which method solves which problem, what the core conclusion is, and what the main caveat is -->
This paper uses **[method]** to solve **[problem]**. The core conclusion is **[claim]**, supported by **[the single piece of evidence that most supports it]**. Main caveat: **[the most important reservation]**.

## 1. Paper Overview

<!-- What the paper studies, what the pain point is, what it contributes, and where it sits in the development of related work -->

### 1.1 Research Question, Pain Point & Motivation

- **Research question**: state in one sentence "this paper wants to answer X" — [...]
- **Pain point**: [the concrete problem with existing methods / the status quo: what fails, why it fails, what the consequence is; be specific about the phenomenon, not generic]
- **Motivation / why it matters**: [the value of solving this pain point; for whom it matters; the cost of not solving it]
- **Field positioning**: [theoretical direction / applied direction; upstream and downstream work]

### 1.2 Core Contributions

<!-- Parallel points use unordered `-`, one per line (multiple contributions usually have no progression, so do not use 1. 2. 3.); one sentence per point; distinguish "incremental improvement" from "new paradigm" -->
- [...]
- [...]
- [...]

### 1.3 Related-Work Lineage

<!-- Use a flowchart to show how related work developed toward this paper. Nodes are labelled "work + authors year", arrows denote development / inspiration relations;
     this paper's method is highlighted as the endpoint. Below the diagram add one or two sentences on the key inheritance and divergence — referring to work names + years, never to node letter IDs
     (A/B/C are only mermaid syntax placeholders and mean nothing to readers). Use semantic slugs for node IDs, never A/B/C.
     If the related work has a break / no clear predecessor, replace the diagram with a prose description. -->

```mermaid
flowchart LR
    foundational_work["Foundational work<br/>Author, 2018"] --> improvement["Improvement<br/>Author, 2020"]
    improvement --> this_paper["This paper<br/>2024"]
    foundational_work --> this_paper
    parallel_line["Parallel line<br/>Author, 2021"] --> this_paper
```

- **Key inheritance**: [what the foundational work → improvement → this paper chain inherits]
- **Divergence**: [how this paper differs from the parallel line]

## 2. Method Overview

<!-- Rich and not to be simplified: method route, key assumptions, data / experimental setup + one paragraph on the overall pipeline + each module's principle explained in depth + the paper's pseudocode retold and read + figures -->
- **Method route**: [theory / experiment / system / survey]
- **Key assumptions**:
  - Explicit: [...]
  - Implicit (identified by the reader): [...]
- **Data / experimental setup**: [data sources, scale, baselines, metrics, train/test splits]
- **Training objective**: [briefly describe a separate loss / objective if there is one; for work like ROAP where "the additive bias is backpropagated end to end", explain it here too; merge into the items above if there is none]

**Overall pipeline** (bird's-eye view: which modules make up the method, how data / signals flow between them, how the output is finally produced. One **coherent paragraph** for the global picture; details belong to the step-by-step module breakdown in 2.2 and are not repeated here. If the pipeline naturally has several distinct stages, switch to an ordered list of stages, one per line — do not compress multiple stages into one paragraph):

[A paragraph…]

### 2.1 Architecture Diagram

<!-- If the paper has an architecture figure → embed the original directly (copied into imgs/, shown as ![](imgs/figX_xxx.jpg)) and do **not add a mermaid redraw** — that would duplicate the figure in two overlapping versions.
     Only when the paper has no architecture figure may you redraw a simplified architecture in mermaid (for quick recall, not for exact reproduction).
     The original figure and mermaid are mutually exclusive, never both. Never write only "see the original figure at …" as a text path without embedding (it breaks and does not render). -->

![Architecture](imgs/fig1_xxx.jpg)

### 2.2 Module Details

<!-- Explain each module's implementation principle in depth, not a parameter checklist. For each module cover:
- what the input is, what the output is
- how it computes from input to output, step by step (processing flow / data flow) — **multi-step / multi-stage processing always uses an ordered sub-list, never (1)(2)(3) inline in one paragraph**
- why it is designed this way (design rationale)
- the role of the key parameters / mechanisms
  Add one concrete example for a complex mechanism. Do not replace the explanation of the principle with a pile of bullets under "role · design rationale · key parameters".
  If a module has its own structure diagram / schematic (e.g. the internal structure of a head, a data-augmentation pipeline, an attention visualization), embed it under that module's entry with `![](imgs/figX_xxx.jpg)` — these sub-structure figures are the easiest to forget, do not rely on prose alone. -->

- **Module A (…)**: input → output
  - Processing flow: 1. ... 2. ... 3. ... (multiple steps as an ordered sub-list, one per line)
  - Design rationale: ...
  - Key parameters: ...
- **Module B (…)**: ...

### 2.3 Algorithm / Pseudocode

<!-- If the paper already gives pseudocode / an algorithm (e.g. Algorithm X), retell it in full and explain the key steps (what this step computes, and why);
     never invent pseudocode the paper does not have. If the paper has no explicit algorithm, write n/a plus the reason. -->

(Retell Algorithm X from the paper, with a step-by-step reading)

## 3. Key Results

<!-- Rich: main findings, strength of evidence, the evidence that most supports the conclusion; every important experiment gets its figure / table and a point-by-point reading -->
- **Main findings**: [...]
- **Strength of evidence**: [effect size / confidence intervals / number of repetitions; distinguish statistical from practical significance]
- **The single piece of evidence that most supports the conclusion**: [...]

### 3.1 Key Result Figures / Tables

<!-- Cite the experimental figure / table that most supports the conclusion. Figures must be copied into imgs/ and displayed with ![](imgs/figX_xxx.jpg) (never only a text path);
     embed every result figure that matters — the main result figure + the ablation comparison figure + the qualitative example figure each in its own place, not just one main figure (these are the easiest to miss);
     reproduce every table as markdown (transcribe tables that are images in the source). Do not stop at the conclusion — put the key numbers on the page, and read each key experiment point by point. -->

![Key result figure](imgs/figX_xxx.jpg)

| Method | Metric A | Metric B | Note |
|------|--------|--------|------|
| ... | ... | ... | ... |

- **Key reading**: [for each figure / table — which experiment / comparison / metric, the trend / turning point / contrast that matters most, and what it shows]

## 4. Critical Assessment and Value

<!-- Merges critical assessment + limitations/reproducibility + reusable/next steps into three sub-points.
     4.1 is natural prose (the six dimensions + five lenses serve as internalized guidance, not a structure to match); 4.2/4.3 keep one lean line per item. -->

### 4.1 Critical Assessment

<!-- Focus on whether the core claim holds, whether the evidence is strong enough, whether the method carries a favourable bias, whether the argument chain is complete,
     and whether the contribution is positioned honestly; develop the few points most worth making. No framework labels; set out a strong counterargument separately if there is one. -->

[Critical narrative]

**Overall credibility**: [high / medium / low] — [one-line reason]

### 4.2 Limitations and Reproducibility

<!-- One line per item, no expansion -->
- **Admitted by the paper**: [...]
- **Found by the reader**: [...]
- **Reproducibility**: code [yes/no] · data [yes/no] · hyperparameters [yes/no] · (uncertain) [what was not read clearly]

### 4.3 Reusable Takeaways and Next Steps

<!-- One line per item -->
- **Worth borrowing**: [method / component / data / idea]
- **When to cite**: [when this paper would be cited]; candidate BibTeX key [author-year-keyword]
- **Next step**: [ ] [action]

## Verdict

**[deep read recommended / skim / skip]** — [one-line reason]

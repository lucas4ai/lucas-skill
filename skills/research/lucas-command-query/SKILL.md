---
name: lucas-command-query
description: >-
  Given a topic, idea, or requirement, first confirm the understanding is right,
  then research commercial products, open-source projects, and related papers,
  organize the requirement into an evidence-backed list, and finish with a
  next-step opinion and feasibility plan (recommended route plus risks). Use when
  the user mentions research this idea, is this idea feasible, has anyone built
  this, competitive research, is there an open-source version, requirement
  organization, feasibility analysis, should I build it, how should I build it,
  is it worth building, or pre-project research.
metadata:
  version: "1.0.1"
  author: lucas
  user-invocable: "true"
  command_hint: "[topic / idea / requirement description]"
allowed-tools: Read Write Bash WebSearch WebFetch
---

# lucas-command-query — Requirement Research and Feasibility

**Core idea: the value of research is not the volume of information, but translating "what we want to build" into "how far others have already got, and what we should do". Get the understanding wrong and the more thoroughly you search, the more you lose.**

## Main flow

```
Confirm understanding → Research (products / open source / papers) → Requirement write-up (with evidence) → Opinion and feasibility plan → Save to disk
```

### 1. Confirm understanding

Start by restating the requirement you understood in two or three sentences:

```
What I understand you want to build: <what>, for <whom>, solving <which problem>.
Key assumptions: <1-3 items that may shift the research direction>.
```

- If there is ambiguity that **affects direction** (what the goal is, who it is for, must it be self-hosted, are there hard constraints) → ask everything in one round, giving candidate answers for each question
- If there is no ambiguity, or the user says "stop asking, search first" → go straight to research and record the assumptions in the report
- Do not ask questions the research itself can answer ("is there any competitor on the market" is the task itself)

### 2. Three research tracks

| Track | What to look for | Key criteria |
|-------|------------------|--------------|
| Commercial products | Who is building it, features, pricing/business model, user reviews and complaints, direction of evolution | Positioning differences, price bands, **where users are dissatisfied** (the entry point for differentiation) |
| Open-source projects | Ready-made wheels on GitHub / PyPI / HuggingFace | Latest commit, release cadence, issue responsiveness, maintainers, license, cost of adaptation |
| Papers (as needed) | Only for technical requirements: search arXiv / Google Scholar; look only at methods and engineering reachability | Data/compute barriers, gap between SOTA and the real pipeline, availability of code |

Key points:

- **Search once in Chinese and once in English**, with a time filter (last 1-2 years)
- **Star counts are a weak signal**: with no commit for 18 months, state explicitly "likely abandoned"; the license decides whether commercial use is possible and must be reported
- **Numbers must be traceable** (star counts, prices, performance all carry a collection date); if you cannot find it, write `(uncertain)` — never fill it in from impression
- For technical requirements you may reuse `skills/lucas-paper-search/scripts/search_papers.py` for paper search; use WebSearch when it is unavailable
- **If coverage is incomplete, say so** and record it under information gaps

### 3. Requirement write-up

Break it down by layer; every item must be verifiable:

- **Goal**: why build it, what counts as done
- **Users and scenarios**: who uses it, when, how they cope today
- **Functional requirements**: one by one `R1..Rn`, each starting with a verb, each verifiable (do not write "works well")
- **Constraints**: budget, staffing, time, tech stack, deployment shape, compliance
- **Out of scope**: the boundary of this version

Attach research evidence to each requirement and distinguish the strength of the evidence:

```
R1 Bulk import — both competitors A/B have it; user complaints concentrate on manual one-by-one entry (negative review of product A, issue #12)  [evidenced]
R2 Self-hosted deployment — customer compliance requirement; open-source project C can be adapted                                        [inferred]
R3 Latency <200ms — paper D reports 180ms, excluding preprocessing, needs measurement                                                  [to verify]
```

### 4. Opinion and feasibility plan

- **Conclusion first**: do it / do it conditionally / do not do it or reframe, with a one-sentence reason
- **Option comparison** (at least two, and "do not build it yourself" must be one of them): buy directly, adapt an open-source project, build a minimal core in-house, reframe to shrink scope; compare on capability coverage, cost, time to launch, maintenance, lock-in risk, compliance
- **Recommended route**: step by step, where the first step is **the smallest action that can validate feasibility** (interviews, a prototype, getting the open-source project running) — not building a large system first
- **Main risks**: every risk gets a validation action that can be completed within one or two weeks and whose criterion is falsifiable
- **Out of scope**: prevent scope creep

### 5. Save to disk

Write to `./outputs/lucas-command-query/{slug}/{YYYYMMDDHHmmss}_{slug}.md`, with frontmatter containing `title` / `topic` / `generated_at` / `generator` / `uncertain_count`.

The report structure is fixed: requirement understanding → research findings (products / open source / papers) → requirement write-up (with evidence) → opinion and feasibility plan → information gaps → sources.

On delivery give only the path + the key points of the conclusion + the one thing that most needs validating first; do not inline the full text again.

## Delivery requirements

- Conclusion first; do not deliver nothing but a competitor feature table
- Separate facts from judgements; mark anything unverified as `uncertain`
- Write paragraphs and list items on a single source line; do not wrap at column width
- End the deliverable with one follow-up handoff line: to deep-read papers use `/lucas-pdf-parse` + `/lucas-paper-read`; to publish externally use `/lucas-report-blog`

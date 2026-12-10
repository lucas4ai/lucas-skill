# Six-Dimension Close-Reading Framework

This file is the **guidance framework `lucas-paper-read` uses while interpreting a paper** — read the paper through these six entry points to understand it comprehensively. **It is not the output structure of the note**: the note's critical assessment is written as natural prose, not a row-by-row table. Overlap between dimensions is normal — they are simply different entry points for examination.

## Dimension 1: Positioning & Contribution

**Questions to answer**:
- What is the research question? State in one sentence "this paper wants to answer X"
- What is the core claim? (Not the abstract — the proposition the authors assert to hold)
- Where does it differ from existing work? How do the authors position their contribution?
- Is the difference an "incremental improvement" or a "new paradigm"? Incremental to what degree?

**Red flags**:
- Vague contribution ("we explore…" instead of "we propose… and show that…")
- The difference from the closest baseline cannot be articulated
- Words such as "first / best" without comparative grounds

## Dimension 2: Method & Design

**Questions to answer**:
- What is the overall method route? (theory / experiment / system building / survey)
- What are the key assumptions? (explicit assumptions + implicit ones)
- Where do the data come from, at what scale, collected how?
- Experimental setup: baselines, metrics, train/test splits, hyperparameter selection
- Is the method reproducible? Are code / data released?

**Red flags**:
- Assumptions quietly buried inside the method and never discussed as limitations
- Outdated or obviously weak baselines
- Only the favourable metric reported
- Hyperparameters tuned on the test set

## Dimension 3: Results & Evidence

**Questions to answer**:
- What are the main findings?
- Strength of evidence: statistical vs. practical significance; how large is the effect size; repeated runs or a single run
- Are the conclusions genuinely supported by the data / experiments, or do they reach beyond the evidence
- Are errors / confidence intervals reported

**Red flags**:
- Only relative gains reported, no absolute values
- A p-value without an effect size
- The best result on a subset cherry-picked for the report
- A "proof" in the conclusion that is, in the data, only a failure to reject

## Dimension 4: Logic & Argumentation

**Questions to answer**:
- Is the chain problem → method → results → conclusion complete?
- Are there logical leaps (e.g. jumping straight from correlation to causation)?
- Is there overgeneralization (conclusions from a specific setting extended to the general case)?
- What is the strongest counterargument? (see the Devil's Advocate lens in `critique-lenses.md`)

**Red flags**:
- Fluent writing papering over gaps in the argument
- "Obviously" / "it is easy to see" followed by a step that is not obvious
- "Cannot rule out X" smuggled in as "X holds"

## Dimension 5: Writing & Presentation

**Questions to answer**:
- Is the exposition clear? Can a reader outside this subfield follow the main line?
- Are figures and tables self-consistent (labels, units, legends, and captions readable on their own)?
- Is notation consistent throughout?
- Does the abstract faithfully reflect the body?

**Red flags**:
- Figures and tables missing axis labels / units
- Numbers in the abstract that do not match the body / tables
- A key definition hidden in the appendix yet used repeatedly in the body
- Complex sentence structures used to obscure uncertainty

**Note**: writing quality is a **side signal** of credibility, not direct evidence — a well-written paper can still be wrong, and a rough one can still be right. Do not invert the order of importance.

## Dimension 6: Reusability & Impact

**Questions to answer**:
- What use is it to my (the reader's) current work?
- What can be borrowed: method components / datasets / evaluation protocols / ideas / baselines
- In which situations would I cite this paper?
- If I were to build on it, what is the most natural next step?

**Red flags**:
- Looks useful but actually depends on unreleased data / code
- The method is tied to specific hardware / scale and hard to transfer

---

## Scoring (optional)

Each dimension can be scored 1–5 (5 = strong and trustworthy on that dimension, 1 = severe flaw). The score is a **quick memory anchor for the reader**, not feedback to the authors. If there is not enough information to score, write `n/a` instead of inventing one.

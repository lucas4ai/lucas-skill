# Critical Lenses

This file is the **critical guidance `lucas-paper-read` uses while interpreting a paper** — read the paper through these five lenses to help you find problems. **It is not the output structure of the note**: the note's critical assessment is written as natural prose, without treating the five lenses as a fixed structure matched item by item and without lens labels; only the genuinely valuable findings are woven into the prose. Grade findings by severity (`CRITICAL`/`MAJOR`/`MINOR`) in your head to decide which are worth writing into the prose and which can be dropped.

## Lens 1: Assumption Stress Test

**How**:
1. List the key assumptions the paper's core claim rests on (implicit ones included)
2. For each assumption ask: if it does not hold, does the conclusion still hold? How large is the impact?
3. Flag the **fatal assumptions** — those where "the conclusion collapses if this fails"

**Examples**:
- The paper assumes an i.i.d. data distribution → with temporal correlation, the confidence intervals are too narrow
- The paper assumes stationary user behaviour → with concept drift, online performance decays

## Lens 2: Strongest Counterargument (Devil's Advocate)

**How**: Stand on the opposite side of the paper and make the **strongest possible** rebuttal of the core claim. This is the most important of the five lenses — adopted from the Devil's Advocate of academic-paper-reviewer.

Output:
- **The strongest counterargument** (200–300 words): not contrarianism, but finding the point where the paper is most likely to be overturned
- If the counterargument is stronger than the paper's own argument → mark `CRITICAL`

**Examples**:
- The paper says "method A beats B" → counter: B's hyperparameters were never tuned; with a stronger B configuration the gap disappears
- The paper says "X causes Y" → counter: there is a confounder Z affecting both X and Y

## Lens 3: cherry-picking / Confirmation-Bias Detection

**How**:
- Are only favourable results reported, with unfavourable ones omitted or buried in the appendix
- Across multiple datasets / settings, are only the good-looking ones shown
- Is the wording leading ("significant improvement" while the absolute value is tiny)
- Are negative results reported honestly

**Examples**:
- Five datasets, only the three wins reported → mark `MAJOR`
- Improvement reported as a percentage rather than an absolute value, because the absolute value is tiny

## Lens 4: The "so what" Test

**How**: Assume the paper's conclusions fully hold, then ask:
- What does it change for the field? A new direction, or a marginal improvement?
- What actionable implications does it have for practitioners?
- Will this paper still be remembered in three years? For what?

**Note**: this lens is not a denial of the paper — plenty of solid work is an incremental contribution. The purpose is to help the reader decide "is it worth investing time in a deep read right now". If the conclusion holds but the impact is limited, mark `MINOR` and recommend "skim" in the verdict.

## Lens 5: Alternative Explanations

**How**: For each key result of the paper, ask "is there another explanation for the same result":
- Confounding variables
- Selection bias (non-random sample)
- Weak baselines or an unfavourable setting
- Coincidence / uncorrected multiple comparisons
- Implementation differences (A performs better only because more engineering went into it)

**Examples**:
- "Method A trains faster" → alternative explanation: A used a better initialization, unrelated to the method itself

---

## Boundaries between the lenses

The five lenses overlap (e.g. "alternative explanations" and "counterargument"), and overlap is not duplication — each lens is a different questioning entry point, and one pass through them in your head is enough; there is no need to force an independent problem out of every lens. Only the **genuinely valuable** findings end up woven into the note's critical prose, and the rest are dropped — the note does not copy the lens structure.

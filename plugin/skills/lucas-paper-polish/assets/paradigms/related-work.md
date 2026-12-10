# Related Work Paradigm

## Section-specific review dimensions

**Symbol-note consistency + constructive negation**: in a survey's comparison matrix the symbols must be self-consistent and agree with the note column (if "部分覆盖" ("partial coverage") is marked, the note must explain what is missing); criticism must be constructive — "locate the defect + imply this paper's completion" — not pure negation.

## Organization paradigm: organize by thread + differentiate, leading to this paper's irreplaceability

### Variant A: research
- Group by **technical thread** (2-4 groups) and comment on the differences **narratively** group by group (no need for a large matrix); close with one sentence, "the difference between this paper and the above is …".
- The summary may carry a compact comparison table (only the 2-3 dimensions most relevant to the difference from this paper), not aiming for exhaustiveness.

### Variant B: survey (comparison matrix + precise criticism)
1. **Build the comparison matrix**: define multidimensional evaluation criteria (e.g. C1…Ck), with the header `| Reference | Year | Type | C1 | … | Ck | Notes |`.
2. **Symbolic marking**: use ✓/✗/∂/μ and the like to mark each paper's coverage of each dimension.
3. **Precise criticism in the notes column**: criticize specifically the dimensions that are uncovered or only touched on.

**Sentence patterns for differentiated commentary (fair, precise, no straw men)**:
- Narrow coverage: "对于 C6，应用覆盖范围狭窄且仅局限于语义场景。" ("For C6, the application coverage is narrow and limited to semantic scenarios.")
- Lack of depth: "对于 C5，仅简要提及优化而缺乏方法论深度。" ("For C5, optimization is only briefly mentioned without methodological depth.")
- Lagging technology: "对于 C3，关注 GAI 但排除了 Mamba、SSM 等较新架构。" ("For C3, GAI is considered but newer architectures such as Mamba and SSM are excluded.")
- Missing solution: "对于 C5，提及了优化挑战但未提出具体解决方案。" ("For C5, optimization challenges are mentioned but no concrete solution is proposed.")
- This paper's positioning: "本文提供一份全面且最新的综述，包含深入讨论、分析、挑战及未来方向。" ("This paper provides a comprehensive and up-to-date survey, including in-depth discussion, analysis, challenges, and future directions.")

## Reviewer pitfalls (hidden rigour accidents)

- [survey] **Symbols with no legend / symbols inconsistent with the notes**: using μ/∂/ω/∇ without a legend explaining them, or marking "部分覆盖" ("partial coverage") while the notes column does not explain what is missing → the reviewer judges the work academically imprecise. A clear legend must sit below the table; **every symbol that is not full coverage must have text in the notes column accounting for the gap**.
- [survey] **Purely negative criticism**: saying only "前人不好/做得很差" ("previous work is bad / was done poorly") → reads as narrow and subjective. The top-level move is **constructive negation**: the two-clause pattern "defect located + this paper fills it" — saying "前人提及优化挑战但未提具体方案" ("previous work mentions optimization challenges but proposes no concrete solution") (in the notes) already implies that this paper proposes the concrete optimization scheme. Stay academically objective and avoid overly negative vocabulary.
- [general] **Straw men**: belittling or distorting prior work to make this paper shine → reviewers see it and it is dishonest. Criticism targets "what was not done / how shallowly it was done" (fact), not the value judgement "it was done badly".
- [survey] **Matrix criteria unrelated to this paper's contributions**: columns for the sake of columns, dimensions piled up → the criteria must correspond to the gaps this paper fills and must lead in the last paragraph to "this paper's irreplaceability".

## Related-work self-check + fairness guardrails
- [ ] Is it organized by thread (not a paper-by-paper running account)? Is the differentiation precise down to specific dimensions?
- [ ] **Symbol consistency**: does every non-full-coverage symbol have text in the notes column accounting for the gap? Is the legend clear?
- [ ] **Constructive negation**: is the criticism "defect located + this paper fills it" rather than pure negation?
- [ ] **Fairness**: is prior work flattened into a straw man to make this paper shine?
- [ ] Are the matrix criteria relevant to this paper's contributions (not columns for the sake of columns)?

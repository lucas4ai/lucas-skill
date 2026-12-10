# Quality Gates

Load before finalizing a report. The entry `SKILL.md` carries only the headline checks;
this file is the complete gate, including what to do when a gate fails.

- [ ] Concept decomposition covers the real requirement and its subproblems.
- [ ] A local reuse gate was applied before external search, or its skip is explained.
- [ ] Relevant source categories were searched, or the omission is explained.
- [ ] At least one refinement round followed the first search pass, or Quick mode applies.
- [ ] Every top recommendation has at least one inspected primary source.
- [ ] Capabilities are never inferred from a project name alone.
- [ ] Maintenance and license claims carry evidence or are marked unknown.
- [ ] Papers, models, datasets and code are not conflated.
- [ ] Existing project constraints were checked before recommending external replacements.
- [ ] The report distinguishes facts, assessments and assumptions.
- [ ] The report compares at least two viable design-space regions (Quick mode may compress this).
- [ ] The decision is stated as adopt / configure / extend / compose / port / learn / build.
- [ ] The user can follow the links and reproduce the research trail.
- [ ] External skills used (or unavailable) are declared in the coverage section.

## When a gate fails

Do not delete the gate or silently claim it passed. Record the state in the report:

- **Not applicable** — name the condition (e.g. Quick mode, no local repository) and say what was done instead.
- **Unverified** — mark the specific claim `uncertain` in the report and list the evidence that would settle it in "Confidence and gaps".
- **Unavailable source** — state which source/channel could not be reached; never phrase it as "nothing exists".
- **Decision-changing gap** — lower confidence, flag it in the recommendation, and add the smallest concrete next step to the implementation plan.

A gate failure does not block delivery unless it changes the reuse decision; in that case
state the decision as provisional and say exactly what would confirm it.

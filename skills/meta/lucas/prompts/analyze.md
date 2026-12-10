# Step 3: Analyze — Six-Dimension Analysis

Execute after **Read**ing `references/dimensions.md`.

## Prerequisites

Intake is complete and the linkage judgement (`skill-linkage.md`) has passed; analyze **only the surviving problems**.

## Goal

Break every problem down to an executable level: locate the concrete skill component, and give a minimal change suggestion plus a verification method.

## For each surviving problem

Answer the six dimensions in order (criteria and examples in `references/dimensions.md`):

| Dimension | Must provide |
|-----------|--------------|
| Scenario | the input/trigger conditions that reproduce it; estimated frequency (occasional/common/always) |
| Root Cause | one layer: routing (frontmatter) / process (prompts) / conventions (references) / script (scripts) / boundary (guardrails) / inter-skill (collaboration) |
| Impact | consequence type (blocking/degraded/misleading/experience) + scope |
| Ownership | target skill + file + section (e.g. `prompts/intake.md §mode routing`) |
| Fix | concrete change (add/fix/refactor/new); minimal change; do not execute it yourself |
| Verify | how to confirm: manual test case, trigger-word/routing regression, added eval (eval framework not yet built) |

## Quality gate (hit the point)

Every problem's six dimensions must be **fully actionable**; any vague dimension (root cause written as "the design isn't good enough", fix written as "optimize it") → rewrite it, or downgrade it to an "observation item" and keep it out of the improvement suggestions.

## Output

One six-dimension table per problem, for Step 4 to fill into the reflex document. Do **not** write any file in this step.

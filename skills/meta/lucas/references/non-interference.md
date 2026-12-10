# Not Interfering with Other Skills — Positive and Negative Examples

lucas is an **optional, post-hoc, non-occupying, non-interfering** additional reflex layer (see `SKILL.md` §Positioning principle). This file draws the boundary of "non-interference" with positive and negative examples, so that lucas never affects another skill's ability to do its job.

## Four non-interference principles

| Principle | Meaning | Consequence if violated |
|-----------|---------|-------------------------|
| Yield | When task-type input for another skill arrives, do not take it over — state it briefly and yield | Occupies another skill's function |
| Post-hoc | Reflect only after other tasks are done, never insert during a task | Interrupts another skill's execution |
| Read-only | May `Read`/`Grep` other skill sources for attribution, but never `Edit`/`Write` | Corrupts another skill's source or output |
| No rewriting a mis-trigger | A pure task-type mis-trigger is only yielded to, with no reflex created; reflect only when the user adds a genuine skill-design observation | Elevates a mis-trigger into a reflex topic and wastes the session |

---

## Positive and negative examples

### Scenario 1 — the user passes another skill's task-type argument

> `/lucas /lucas-paper-search 免训练的智能文档方法` ("training-free intelligent document methods")

- ✅ **Yield**: reply briefly "I'm a post-hoc reflex skill and do not take over search; please use `/lucas-paper-search 免训练的智能文档方法`" — then stop. No intake, no six-dimension analysis, no reflex created.
- ❌ **Take over the task**: lucas constructs the queries / calls the search API / returns search results itself — occupying `lucas-paper-search`'s function.
- ❌ **Rewrite it as a reflex**: treating "the user passed a search argument by mistake" as a problem, running the full six dimensions and creating a reflex document — elevating a plain mis-trigger into a reflex topic.

### Scenario 2 — mid-task

> The user is running `/lucas-paper-search` and partway through feels the queries have drifted.

- ✅ **Do not insert**: lucas neither triggers nor inserts collection while the search is running; the user finishes the search, then runs `/lucas` to reflect on "the query construction was off".
- ❌ **Insert mid-task**: lucas pops up mid-search to collect problem leads / asks the user to stop and reflect — interrupting another skill's execution (i.e. the already-rejected P1-B capture mode).

### Scenario 3 — touching another skill's source files while reflecting on it

> `/lucas 刚才 lucas-paper-search 的分页解析好像有问题` ("the pagination parsing in lucas-paper-search looked wrong just now"; the search has finished)

- ✅ **Read-only attribution**: `Read`/`Grep` `skills/lucas-paper-search/scripts/` to find the root cause, and write "fix the pagination parsing" into the reflex confirmation section with status "pending confirmation".
- ❌ **Change the source in passing**: directly `Edit` the search skill's script to "fix it a bit" — violating the no-overreach guardrail and altering another skill's functional output.
- ❌ **Rerun / rewrite the results**: rerunning the search, or rewriting the search skill's output — taking over the search skill's job.

### Scenario 4 — execution after the reflex is produced

> The reflex confirmation section holds a pending suggestion: "adjust `lucas-paper-search`'s query-construction strategy".

- ✅ **Suggestions stay suggestions**: list the suggestion in the reflex document only (pending confirmation), for the user / maintenance flow to execute in the `skills/lucas-paper-search/` source.
- ❌ **Overreaching execution**: lucas changes `skills/lucas-paper-search/` itself — even when the user has not confirmed.

### Scenario 5 — sharing a session with multiple skills

> The session used `lucas-paper-search` → `lucas-paper-read` in turn, and now the user wants to reflect on the skill problems of the whole flow.

- ✅ **Additional reflex**: invoked after all tasks are done, it reads each skill's source read-only for attribution and produces one reflex; it does not retroactively modify the completed search / deep-read results.
- ❌ **Retroactive tampering**: attempting to modify earlier search or deep-read outputs / asking to redo a step — interfering with completed skill work.

---

## Boundary: when a "mis-trigger" can become a reflex

A pure task-type mis-trigger (as in Scenario 1) is only yielded to, with no reflex created. But if, after the mis-trigger, the user **adds a genuine skill-design observation** (e.g. `我希望 lucas 能边做任务边收集`, "I want lucas to collect while the task is running"), it is no longer a "pure mis-trigger" — it is feedback on the skill's positioning, and after the linkage judgement (`references/skill-linkage.md`) it may be reflected on (see `./outputs/lucas/reflex_20260714090842_lucas-nonblocking-collection`).

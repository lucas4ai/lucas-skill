<!-- Single source for this file under lucas-paper-polish; edit it here directly. -->

# Paper Structure Decoupling and Format Conventions

> **When to read**: when polishing "theoretical sections" such as the system model / problem formulation / method, or when auditing a whole paper. This file covers **cross-section structural discipline** — decoupling theory from experiments, symbol entry, figure/table and naming conventions — and is orthogonal to `section-conventions.md` (what each section should say) and `assets/paradigms/` (how each section is organized): those two cover "content responsibilities and writing method", this one covers "cross-section hard discipline".
>
> Decision rule: for every sentence, ask "is this the setting of the general model, or an instance of one particular experiment?" — if it is the latter, move it out of the theoretical section.

## 1. Decoupling theoretical sections from experiments / code

Modeling / system model / problem formulation sections describe **general variables and idealized scenarios only**. The following belong to the experiment or implementation layer and must not appear in theoretical sections:

- **Experimental values**: concrete numeric parameters ($B=1$, $n=18$, "本文取 $u_{\mathrm{th}}=U-1$" ("this paper sets $u_{\mathrm{th}}=U-1$")). Numbers are experiment configuration and belong in the parameter table of the experimental section; theory keeps only symbols and relations.
- **Experimental procedure details**: seed generation, a shared plan for comparison experiments, deterministic workloads, online / offline engineering details — all implementation layer; move them to the experimental section or delete them.
- **Code references**: "见开源代码" ("see the open-source code"), "具体取值见仓库" ("see the repository for the exact values"). The paper must be self-decoupled from the code (consistent with the self-decoupling principle in SKILL.md §Output and storage).
- **Binding to a specific algorithm ahead of time**: writing "以 QMIX / 算法 X 实现" ("implemented with QMIX / algorithm X") already at the model or problem stage. Concrete algorithms are introduced in the method or experiments section; theory stays backbone-agnostic.
- **Experiment previews**: "机制验证实验以最大化 X 为目标" ("the mechanism-validation experiment targets maximizing X") — writing the experiment's purpose into the theory conflates the levels; theory defines the objective function only, and the experiment's purpose belongs to the experimental section.
- **Section previews**: "第五节将以 X 为主报告指标" ("Section 5 will report X as the main metric"). Theoretical sections do not preview how the experiments will be presented.

> Online inference vs. offline labelling must be stated clearly: if the theory involves an "inference" action (e.g. a module reads its input online), state its trigger timing explicitly (e.g. "任务释放即触发在线推断" ("inference is triggered online as soon as a task is released")) and never write it as "提前已标注好" ("annotated in advance") — otherwise the method's mechanism is misread.

## 2. Symbol and formula entry discipline

- **Use a symbol only where it is first defined**: do not forward-reference before the definition. §3.3 should not use $s(j,i)$, which is only defined in §4.3; either define it first, or switch to a verbal description and cite (§4.3).
- **No formulas in the Introduction / related work / contribution list**: these sections say "what is done and why", not the mathematics; formulas (including fragments such as $s(j,i)$ and $1/(1+d)$) belong to the method / formulation section. The contribution list can describe the mechanism in words.
- **Clean up derived quantities and redundant symbols**: state variables introduced but never consumed by any formula or constraint (e.g. $B_i(t)$, defined only to write a recursion and unused afterwards), symbols introduced but absent from the final formula (e.g. the path multiplier $\lambda$) — delete them or fold them into the body text.

## 3. Figures and tables

**Figure captions (图说)**:

- Keep only the basic description ("图 1 系统模型示意图" ("Figure 1: system model overview")). Do not describe the data flow, module connections, symbols, or parameter values inside the figure.
- Delete scaffolding text: "（占位·待绘）" ("placeholder, to be drawn"), "18×18、$N=5$ 的抽象示意" ("a schematic at 18×18, $N=5$") — these are development-time notes and do not belong in the final version.

**Tables**:

- **Put them in the right place**: parameter / value tables go in the experimental section (simulation environment subsection), not in theoretical sections; symbol tables sit where the symbols first appear or in a consolidated nomenclature.
- **Table notes (表注) ≠ body text ≠ footnotes**: a table note is the table's own explanation (immediately below the table, in small type, starting with "注：" ("Note:")), not mixed into body paragraphs and not a page footnote (the superscript-numbered kind anchored in the running text). Do not use a markdown blockquote `>` as a table note; in LaTeX use `tablenotes` / `threeparttable`.
- **Delete comparison tables that add no information**: a table listed only to justify one experimental choice (e.g. "统一报 ep40k 而非 best" ("report ep40k uniformly rather than best")) can be deleted when the conclusion fits in one sentence; keep the one-sentence statement instead.

## 4. Method naming consistency

- **The overall method needs an umbrella name**: do not concatenate sub-module abbreviations into the overall framework name ("SATCPP-UAR 双模块协同方法" ("the SATCPP-UAR two-module cooperative method")). Name the whole method, with the sub-modules as levels beneath it (e.g. SUAC = SATCPP + UAR, where SATCPP / UAR are its perception / routing modules).
- **Consistent throughout**: the overall method name is unified in the title, abstract, introduction contributions, method overview, and conclusion; a rename must be propagated through the whole paper with no leftover concatenations. Naming is the author's branding decision — you may suggest candidates, but the author makes the final call.

## 5. Terminology and field convention

- Use the terms current in the target field / journal; do not coin terms or overuse niche renderings. Example: for the configurations of an ablation study, Chinese CS / MARL papers conventionally use "实验组 / 配置" ("experimental group / configuration"); "实验臂" ("arm", from multi-armed bandits / clinical trials) is not wrong but is not conventional and only adds reading burden.
- On first use, give the full name with the abbreviation in parentheses; keep the abbreviation style consistent with the existing modules.

## 6. Removing structural redundancy (complements `ai-tone-guardrails.md`)

`ai-tone-guardrails.md` checks "word-level AI tone"; this section adds redundancy at the "sentence / paragraph structure" level:

- **Section guides / previews**: table-of-contents-style guides such as "以下 §3 给出…§4 给出…§5 给出…" ("§3 gives …, §4 gives …, §5 gives …") — delete them (the table of contents already lists the sections).
- **Hard-numbered lists**: "其一（感知层）…其二（行动层）…其三…" ("first, the perception layer … second, the action layer … third …") — rewrite as continuous prose ("at the perception level … at the action level … and, most critically, at the closed-loop level …").
- **Redundant summary sentences**: "换言之，策略须先…再…方能…" ("in other words, the policy must first …, then …, before it can …") — a reworded restatement of what was already said; delete it.
- **Self-promotion / colloquial closers**: "据我们所知…这正是本文 X 的切入点" ("to our knowledge … this is exactly where this paper's X enters"), "三缺口—三回应" ("three gaps, three responses") and the like — delete them or turn them into objective statements.

## One line

Theory stays theory, experiments stay experiments, code never enters the paper; symbols appear only where they are first defined; figure captions name the figure only, and table notes stay table notes; one name for the method, terminology follows the field; no structural piles of contents lists and bullet inventories.

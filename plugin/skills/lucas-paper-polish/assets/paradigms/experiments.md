# Experiments / Evaluation Paradigm

## Section-specific review dimensions

**Controlled variables + numbers with preconditions + honest limitations**: comparisons must use the same dataset / same environment (otherwise they are invalid); every quoted performance number must carry its preconditions (dataset / scenario / density); reflection on limitations must be candid (a dedicated Limitations column/section — concealing defects only draws harsher punishment).

## Organization paradigm: setup → results → analysis (isolating effects / reflection)

### Variant A: research (the author's own experiments)
1. **Experimental setup and evaluation protocol**: data / environment / baselines / metrics / training protocol (in service of reproducibility).
2. **Overall performance**: absolute value of the main metric + relative gain (with a table/figure).
3. **Ablation / factorial isolation of effects**: break down each module's/component's contribution (throw the innovation's effectiveness into relief).
4. **Robustness and limitations**: performance under different conditions + honest limitations.

**Common faults**: ① conclusions with no supporting numbers; ② factorial/ablation detail so elaborate that it crowds out the main results; ③ reporting only the good news (key unfavourable results hidden).

### Variant B: survey (summarizing other people's experiments)
1. **Organize by scenario**: subsections by application level / task type.
2. **Summary table of experimental goals and algorithms**: `| Scenario | Technique | Reference | Goal/Performance |`.
3. **Distil quantitative results**: extract the key performance-gain figures (e.g. "碰撞率降低 81.04%、感知人类似度提高 50%" ("collision rate reduced by 81.04%, perceptual human-likeness improved by 50%")).
4. **Reflect on limitations**: point out defects in the experimental setups (e.g. "缺乏对原始数据的直接访问" ("no direct access to the raw data"), "未在真实云基础设施实测" ("not tested on real cloud infrastructure")).

## Reviewer pitfalls (hidden rigour accidents)

- [general] **Comparisons without controlled variables**: if the summary table does not list "dataset / simulation environment" and "optimization goal", the two algorithms being compared are not on the same dataset or run under different channel conditions → the reviewer rules the comparison invalid. **The header must include dataset/environment + optimization goal**, and scenario assumptions must be stated explicitly. Recommended survey header: `| Reference | Algorithm/Model | Dataset/Environment | Optimization goal | Main metrics | Limitations |`.
- [general] **Performance numbers detached from their preconditions**: quoting "精度 99.8%" ("accuracy 99.8%") or "碰撞率降低 81.04%" ("collision rate reduced by 81.04%") without saying on which dataset / scenario / density → a number without its precondition means nothing to a top journal. **Every quoted number must carry its precondition** ("在 NSL-KDD 上 Acc=99.8" ("Acc = 99.8 on NSL-KDD"), "在 UE 密度>100 的 V2X 场景下碰撞率降 81.04%" ("collision rate reduced by 81.04% in a V2X scenario with UE density > 100")).
- [general] **Tiptoeing around limitations**: portraying existing methods as perfect and hiding their defects → this is what reviewers dislike most. Top-level papers **provide a dedicated Limitations column/section** and state them candidly (e.g. "缺乏真实云基础设施实测" ("no testing on real cloud infrastructure"), "不进行模型篡改无法达最优" ("optimality is unreachable without model tampering")) — that candour raises credibility.
- [research] **Reporting only the good news**: key unfavourable results hidden → state them honestly, and recommend the author run a credibility self-check first.
- [general] **Numbers contradicting the body text / tables**: a number in the text does not match the table → check every item for consistency.

## Experiments self-check
- [ ] Research: are the main results quantified (absolute + relative)? Does the ablation throw the innovation's effectiveness into relief? Is anything reported as good news only?
- [ ] Survey: is the scenario classification clear? Are the quantitative figures annotated with source and precondition? Is the reflection on limitations concrete?
- [ ] **Controlled variables**: does the comparison use the same dataset / same environment? Does the header include dataset/environment + optimization goal?
- [ ] **Numbers with preconditions**: does every quoted number state its dataset / scenario / density precondition?
- [ ] **Honest limitations**: is there a dedicated Limitations section? Is it candid rather than portraying everything as perfect?
- [ ] Are the numbers consistent with the body text / tables (no contradictions)?

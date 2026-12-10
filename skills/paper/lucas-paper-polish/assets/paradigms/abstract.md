# Abstract Paradigm

## Section-specific review dimensions

**Evidence anchor / falsifiability**: the abstract is the paper's "miniature court verdict", and every claim ("现有缺 X" ("X is currently missing"), "本文填补空白" ("this paper fills the gap")) must have a matching "case file" in the body (comparison matrix / taxonomy tree / experiment table) to back it. Claiming "全面" ("comprehensive") while the body builds no dimension matrix is a false claim and academic marketing.

## Organization paradigm

### Meta-skeleton (common core): positioning → body → findings → direction

| Segment | Function | What a research paper fills in | What a survey fills in |
|----|------|--------------|--------------|
| 1 Positioning | what it is, in which problem / field | pain point / gap + what is to be solved | article type + topic + why it is needed now |
| 2 Body | what was done | environment modeling + method (innovative modules + their roles) | scope of coverage (scenarios / classification / modules + organizing logic) |
| 3 Findings | what was obtained | experimental conclusions (absolute value of the main metric + relative gain) | gaps / risks revealed + the value of filling them |
| 4 Direction | looking forward | (optional) core take-away / significance | future directions and recommendations |

> The soul of a research paper = **new method + hard evidence**; the soul of a survey = **breadth of coverage + gap positioning + direction guidance**.

### Variant A: research (problem → setup → method → results)
Four elements: **existing problem / environment modeling / method / experimental conclusions**. The most common faults are a missing setup and a main metric left hanging. Orientation: the setup establishes the reference frame, highlight the innovation, quantify the gain, use field terminology for professionalism, focus on the highlight and do not expand limitations.

### Variant B: survey (positioning → content coverage → gaps found → future recommendations)
Four elements: **research positioning / content coverage / gaps found / future recommendations**. Orientation: highlight breadth of coverage and organizational clarity, position the gaps precisely, make the recommendations concrete and actionable (no empty "future work deserves attention"). Example (IIoT survey): positioning "IIoT 综述" ("a survey of IIoT") → content "系统探讨智慧医疗/城市/交通/工业应用 + 安全隐私威胁 + 对策" ("systematically discusses smart healthcare / city / transport / industrial applications + security and privacy threats + countermeasures") → findings "现有研究缺少 ML/DL/FL/DRL 应对 IoT 安全隐私的全面梳理，本文填补" ("existing research lacks a comprehensive review of ML/DL/FL/DRL for IoT security and privacy, and this paper fills that gap") → recommendations "聚焦资源管理/模型设计/公平性/经济性等方向" ("focus on resource management / model design / fairness / cost-effectiveness and similar directions").

### Expression reference bank (borrow, do not apply mechanically — mechanical application is itself AI tone)
Survey: positioning words ("综合综述" ("comprehensive survey"), "全面分析" ("comprehensive analysis"), "系统梳理" ("systematic review")), content verbs ("探讨" (discuss) / "分析" (analyse) / "梳理" (organize) / "涵盖" (cover) / "归纳" (generalize)), finding lead-ins ("结果显示" ("results show") / "研究发现" ("the research finds") / "揭示…填补该空白" ("reveals … and fills that gap")), recommendation lead-ins ("建议未来聚焦" ("recommend focusing future work on") / "鼓励研究者借助…推动…落地" ("encourage researchers to use … to drive the deployment of …")). Research: method lead-ins ("本文提出" ("this paper proposes") / "设计" (design) / "构造" (construct)), result lead-ins ("在…上达到" ("achieves … on") / "较基线提升" ("improves over the baseline")); for verb strength matching the evidence see `../../references/academic-phrasebank.md`.

## Reviewer pitfalls (hidden rigour accidents)

- [general] **Claims unsupported by the body**: writing "本文全面分析/填补空白" ("this paper comprehensively analyses / fills the gap") without building a dimension matrix or taxonomy tree in the body → the reviewer asks for the evidence and, failing to find it, rules it a false claim. Every "全面/填补/首次" ("comprehensive / fills / first") in the abstract must be locatable to a corresponding matrix / table / tree in the body.
- [survey] **Vague gap statement**: saying only "现有研究不足" ("existing research is insufficient") without saying **which dimension** is missing → be precise down to the dimension ("现有综述主要聚焦 LLM，对 world model 关注不足" ("existing surveys mainly focus on LLMs and pay insufficient attention to world models")), aligned with C1-Ck of the body's comparison matrix.
- [research] **Main metric left hanging**: saying only "效果很好" ("the results are very good") without an absolute value or relative gain → with a missing setup this matters even more; add the reference frame, and if there is no data, mark "(建议补主指标)" ("recommend adding the main metric") instead of inventing it.
- [general] **Abstract expands on limitations**: putting limitations into the abstract dilutes the highlight → move limitations to the Discussion / conclusion and keep the abstract focused on the take-away.

## Abstract self-check
- [ ] Is the right variant chosen for the paper type? For research, does the setup give the main metric a reference frame, does the method state the innovation, and do the experiments quantify it? For a survey, does the coverage show breadth, and are the gaps and recommendations concrete?
- [ ] Can every "全面/填补/首次" ("comprehensive / fills / first") be located to a corresponding matrix / table / tree in the body (evidence anchor)?
- [ ] Is field terminology consistent? Are limitations kept out of the abstract? Is there no inflation (unfounded strong words / invented mechanisms / mechanically applied template sentences)?

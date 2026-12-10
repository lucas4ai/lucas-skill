# Introduction Paradigm

## Section-specific review dimensions

**Verifiable contributions + differentiation coordinates + navigation-figure/body correspondence**: each contribution item must be specific enough to be verified one by one later in the paper; a survey must build differentiation axes that position its atomic-level difference from existing surveys; the subsection titles in the navigation figure / organization table must correspond one-to-one with the body.

## Organization paradigm: funnel progression (macro → specific) + explicit contribution statement

Shrink from the broad field background down to the specific problem this paper solves, and close with an itemized contribution list.

### Variant A: research
1. **Background and motivation**: field trends + why this problem matters (restrained, no straw men).
2. **State of the art and blind spots**: what existing work has done and what is still missing (fair: state the difference precisely, do not belittle prior work).
3. **Gap**: condense the blind spots into the targets this paper attacks (1-3 coupled gaps).
4. **This paper's work and contributions**: itemized contributions (each = which gap it faces + the new method + quantitative evidence).
5. (optional) **Paper organization**: section-by-section navigation.

**Common faults**: ① the "state of the art" and "gap" subsections repeat each other (the same blind spot told twice) — tighten the former into pure description and leave the condensation to the gap, or merge them; ② contribution items only list module names without saying "what is new"; ③ the background runs so long that the gap never arrives.

### Variant B: survey
1. **Background and motivation**: the inevitable trend of the technology's evolution (why this survey is needed now).
2. **Comparison with existing surveys**: briefly point out the coverage and blind spots of existing surveys (can connect to the §related work matrix).
3. **This paper's contributions**: an explicit itemized list of the gaps filled.
4. **Paper organization**: a section-by-section "navigation map".

**Expression reference**: contribution statement "通过全面总结与系统分析现有文献，本文为读者提供关于[主题]的完整知识框架，涵盖基础回顾/应用回顾/挑战与未来方向" ("By comprehensively summarizing and systematically analysing the existing literature, this paper provides the reader with a complete knowledge framework on [topic], covering foundational review / application review / challenges and future directions"); organizational navigation "如图 X，第二节介绍…，第三节探讨…，第 N 节总结全文" ("As shown in Figure X, Section 2 introduces …, Section 3 discusses …, and Section N summarizes the paper").

## Reviewer pitfalls (hidden rigour accidents)

- [general] **Contributions vague and unverifiable**: writing empty phrases such as "本文全面分析了…" ("this paper comprehensively analyses …") → the reviewer looks for the corresponding detail later in the paper and, not finding it, rules it a false claim. Every contribution must be specific to "which gap it faces + the new method/classification + the section/component where it can be located later" (e.g. "提出 MEI4LLM 框架，由 AI 原生架构/参数共享缓存/分布式训练/分布式推理组成" ("proposes the MEI4LLM framework, consisting of an AI-native architecture / parameter-sharing cache / distributed training / distributed inference") — the body must then detail these four components).
- [survey] **No differentiation coordinates (pseudo-survey)**: merely listing existing surveys with no matrix-style comparison → the reviewer concludes the survey has no reason to exist. Related survey work must build C1-Ck dimension axes that position the difference precisely (e.g. "Most existing surveys primarily focus on LLMs, paying insufficient attention to world models").
- [general] **Navigation figure does not match the body**: the subsection titles of the taxonomy figure / organization table must correspond one-to-one with the body; the reviewer checks the figure against the framework for missing modules, and any mismatch reads as disorganized structure.
- [general] **Background runs too long**: the gap never arrives and pages are wasted → tighten the background and condense to the targets this paper attacks as fast as possible.

## Introduction self-check
- [ ] Is the funnel actually narrowing (not a parallel list)? Do the state of the art and the gap repeat each other?
- [ ] Are the contributions itemized, each stating "what is new + the evidence", and can each be located to the corresponding detail later (verifiable)?
- [ ] For a survey, is there a differentiation-coordinate matrix? Do the subsection titles of the navigation figure / organization table correspond one-to-one with the body?
- [ ] Is there any mechanical template application (use "激发了本研究" ("motivated this study"), "完整知识框架" ("complete knowledge framework") and similar information-free boilerplate with care)?

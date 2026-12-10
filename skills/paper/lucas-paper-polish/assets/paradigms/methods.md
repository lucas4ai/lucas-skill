# Method / Framework Paradigm

## Section-specific review dimensions

**Self-explanatory figure + orthogonal and complete taxonomy + abbreviations expanded at first use + physical constraints not missed**: the overall architecture figure must be understandable on its own without the body text, and block names must correspond one-to-one with the body's subsection titles; the taxonomy must be orthogonal (non-overlapping) and complete (fully covering); abbreviations get their full name at first use, and RL frameworks must cite a formal definition; no field-specific physical constraint is missed (e.g. UAV aerodynamics and energy).

## Organization paradigm: global architecture → component decomposition → mechanism explained through

### Variant A: research (this paper's method)
1. **Walk through the overall pipeline in one paragraph**: module composition + how data flows (give the reader the big picture first).
2. **Explain each module's principle in depth**: each module's input → processing → output + why it is designed this way + key parameters — **explain the implementation principle, do not list a parameter inventory**.
3. **Pseudocode / algorithm**: if the original has it, restate it and walk through the key steps; if not, n/a — do not conjure it.

**Common faults**: ① listing only module names / parameter tables without saying "why it is designed this way and how it works"; ② drawing a mermaid diagram again when an architecture figure already exists, or adding a separate table on the same topic (figures and tables complement, never repeat — see the cross-cutting dimensions in `README.md`); ③ pseudocode conjured out of nothing when the original has none.

### Variant B: survey (architecture decomposition + layered enabling technologies)
1. **Present the framework as a whole**: name + core goal + composition (e.g. "MEI4LLM 框架，支持边缘部署 LLM，由 AI 原生架构/参数共享缓存/分布式训练/分布式推理组成" ("the MEI4LLM framework, which supports edge-deployed LLMs and consists of an AI-native architecture / parameter-sharing cache / distributed training / distributed inference")).
2. **Foundational architecture and taxonomy**: underlying model categories (Transformer/Diffusion/Mamba; LLM/LVM/LMM; pre-training/fine-tuning/alignment).
3. **Key enabling technologies, module by module**: explain the implementation path for each module (e.g. "紧凑模型与压缩/能量感知计算/鲁棒连接/知识表示" ("compact models and compression / energy-aware computation / robust connectivity / knowledge representation")).
4. **Concrete algorithm mechanisms**: name representative mechanisms (e.g. "采用跨模态注意力图识别高语义图像区域" ("uses a cross-modal attention map to identify high-semantic image regions")).

## Reviewer pitfalls (hidden rigour accidents)

- [general] **Architecture figure not self-explanatory**: the overall architecture figure must be understandable on its own without the body text; each block's name must correspond **one-to-one** with the body's subsection titles, since the reviewer checks the figure against the framework for missing modules (a missing module makes it a castle in the air).
- [survey] **Taxonomy not orthogonal or not complete**: the taxonomy must be **orthogonal** (non-overlapping) and **complete** (fully covering) — the reviewer will press "under your taxonomy, which class does model XX fall into? If none, that is a defect". Cover the newest architectures proactively (e.g. when splitting large models into LLM/LVM/LMM, do not omit world models, or you will be criticized for "limited model coverage").
- [general] **Abbreviation at first use without its full name**: any abbreviation (SSM/GAI/MEI/MARL/PPO…) must be expanded at first occurrence.
- [general] **RL / formal frameworks with no definition**: when describing the state / action / reward of a framework such as MARL/MADDPG/PPO, even a survey should cite a formal definition, not only talk in general terms.
- [general] **Physical / field constraints missed**: the framework must satisfy the field's physical constraints (e.g. a UAV framework must comply with aerodynamics and energy availability; missing aerodynamic or energy control makes it a castle in the air).
- [general] **Drawing a mermaid diagram again when an architecture figure exists**: choose one, do not repeat.

## Method self-check
- [ ] Is there a "walk through the overall pipeline in one paragraph" that gives the big picture first? Is each module's principle explained in depth (rather than listing an inventory)?
- [ ] Is the architecture figure self-explanatory, with block names corresponding one-to-one to the body's subsection titles (no missing module)?
- [ ] For a survey: is the taxonomy orthogonal and complete (covering the newest architectures)? Are the architecture / taxonomy / enabling-technology layers clear?
- [ ] Are abbreviations expanded at first use? Do RL / formal frameworks cite a definition?
- [ ] When an original figure exists, is a duplicate mermaid diagram avoided? Does the pseudocode restate only what the original already has?

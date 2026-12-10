<!-- Single source for this file under lucas-paper-polish; edit it here directly. -->

# Polishing Paradigm Index (per-section paradigms)

## Positioning (division of labour with references)

- `references/section-conventions.md` covers **what each section should say** (must-answer questions, order, common faults);
- `references/academic-phrasebank.md` covers **how to say it** (verb ladder, alternative expressions);
- `references/ai-tone-guardrails.md` covers **how to remove AI tone / soften inflation**;
- this directory (`assets/paradigms/`) covers **which paradigm and depth to organize with, and how a reviewer will attack it** — one file per section, Read on demand, no need to read them all;
- **this README is the global layer** (paper-type decision + per-section dimension quick reference + **whole-paper consistency checklist** + overall creed): for whole-paper polishing, read it first and run the **global check** (cross-section consistency); **each `<section>.md` is the local layer**: when polishing one section, Read the matching file on demand and do **local optimization**. The two layers do not duplicate each other — the README catches cross-section hard faults, the section files handle per-section depth.

Polishing is not indiscriminate smoothing: by section responsibility it throws **the right things into relief, gathers what is scattered, and fills what is missing**, while holding the **reviewer's rigour baseline** (which hidden accidents will be attacked).

## Identify the paper type first (using the wrong variant is a common hard fault)

Every section distinguishes **research** (proposes a new method and runs its own experiments) from **survey/review** (maps the field, identifies gaps, and points the way). Decide the type first, then choose the skeleton — giving a survey "we propose X, improving Y%" or giving a research paper "this paper provides the reader with a complete knowledge framework" are both misfits.

## Per-section review-dimension quick reference

When polishing a section, besides the general faithfulness / calibration / AI-tone checks, focus on that section's own dimensions:

| Section | Read file | Section-specific review dimensions |
|---|---|---|
| Abstract | `abstract.md` | evidence anchor / falsifiability (a claim of "comprehensive / fills the gap" must be backed by a matrix in the body) |
| Introduction | `introduction.md` | verifiable contributions + differentiation coordinates + navigation-figure correspondence with the body |
| Related work | `related-work.md` | symbol-note consistency + constructive negation (defect located + this paper fills it) |
| Method / framework | `methods.md` | self-explanatory figure + orthogonal and complete taxonomy + abbreviation expanded at first use + physical constraints covered |
| Experiments / evaluation | `experiments.md` | controlled variables + numbers with preconditions + honest limitations (a dedicated Limitations section) |
| Conclusion | `conclusion.md` | three elements for future directions (problem + enabling technology + goal) + opening-closing loop back to the Introduction's gap |

## Whole-paper check: global consistency checklist

Paragraph-by-paragraph polishing easily loses the forest for the trees. **Before delivering a whole paper (or when the user asks to "check / audit / review"), you must `Read` the full text once**, run the checks across the table below, and output a problem list — **flag only, do not change** data / formulas / structure, and mark data and derivation items "pending author confirmation". This is the **safety net** under paragraph-level polishing and complements the forward paradigms in each section file.

| Check | What to check | Typical violation (example) |
|---|---|---|
| Cross-section number / parameter consistency | the same parameter ($B$, $N$, $T$, a threshold) is consistent across body text / tables / figure captions | Figure 1 caption "$B{=}3$" vs Table 1 "$B{=}1$" vs body "本文实验取 $B{=}1$" ("the experiments in this paper use $B{=}1$") — iteration leftovers |
| Formula dimension consistency | the same physical quantity keeps consistent dimensions across sections; parameter labels match their definitions | §5.1.2 $E_\mathrm{tot}$ missing $\tau$ vs §3.1 $\Delta E{=}P_f\tau$ vs Table 5-3b with $\tau$; "$P_f/E_\mathrm{cap}$" should be "$P_f\tau/E_\mathrm{cap}$" |
| Symbols / abbreviations defined at first use | abbreviations and symbols get their full name or definition at first occurrence; cross-section homonyms do not conflict | — |
| Terminology unified across sections | one concept has one name throughout | §1.4 "骨干相关" ("backbone-related") vs §5/§6 "骨干依赖" ("backbone-dependent") |
| Table / figure numbering system | numbering is continuous and uses one system (no mixing "Table 1/3/5-X", no skipped numbers after deleting a table, no two parallel figure numbering schemes) | after deleting Table 2, "Table 1 → Table 3" skips; "Table 3" and "Table 5-X" mixed |
| Citation closure | every figure / table / reference / appendix cited in the text exists; no dangling citations | after deleting Table 2, "see Table 2" remains (the citation was not removed with it) |
| Figures and tables complement, never repeat | figures give visualization / architecture / trade-offs, tables give exact numbers / multidimensional comparison; the same topic is not presented twice | §4.1 already has an architecture figure (Figure 2) and also lists a 2-row table on the same topic (its information is a subset of the figure) — delete the table and let the caption carry it |
| No cross-section text repetition | the same argument / closed loop is not restated at length in several sections; a summary is not a carbon copy of the conclusion | §4.3.5 "感知-行动闭环" ("perception-action closed loop") whole subsection vs §4.1 + Figure 2 already covering the loop; §5.7 summary vs §6 conclusion's three points nearly verbatim |
| Section transitions | sections are connected (the previous section ends by leading into the next, the next opens by referring back), not hard-spliced independent blocks | §2 related work to §3 system modeling lacks a transition (abrupt jump) |
| Content rigour (flag, do not fix) | derivations reproducible, claims supported, no logical leaps; dimensions match definitions | §3.2 $\delta_u$ derivation jumps ($\tilde{\delta}_u{=}R_\mathrm{span}/u$ gives 3.4–17, but the table says 7–32; "$\tilde{\delta}{\to}\delta$" is opaque) — mark "建议作者补换算" ("recommend the author add the conversion"), **do not write it for them** |

> This table is the **reverse check** of whole-paper polishing (finding errors) and complements the **forward paradigms** in the section files (how to write well). Long-paper polishing easily becomes "polish every section, lose the connections" — always run this before delivery.

---

## Overall creed (the top-journal reviewer's chain of follow-up questions)

> Use matrices instead of adjectives, symbols instead of vagueness, limitations instead of boasting, closure instead of diffusion.

Every sentence must survive a three-step cross-examination: **why say this / where is the evidence / so what**. Tables, figures, and symbols are not decoration; they are the load-bearing walls of a self-evidencing logic chain.

## Boundary restatement (paradigms do not override integrity)

Paradigms and review dimensions guide **direction and depth**, but the following principles take priority and win any conflict:

- **Faithful to intent / never fabricate**: added content uses only elements already in the draft; data, mechanisms, and citations absent from the original are never added.
- **Calibration**: wording strength matches the evidence; words such as "significant / substantial / comprehensive" need substantive support.
- **Fairness**: do not belittle prior work to make this paper shine (related work especially).
- **De-AI-toning**: every template sentence and high-frequency word is **borrowed, never applied mechanically**; boilerplate that carries no information is deleted.
- **Pick the paper type correctly**: the research and survey variants are not interchangeable.

"Highlight the strengths and avoid the weaknesses" is an **organizing strategy** (throw the strong points into relief, do not expand limitations in the abstract) — **not** a licence to inflate or conceal.

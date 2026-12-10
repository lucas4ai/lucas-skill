# Chinese manuscript → English LaTeX translation

Consult this file when converting a Chinese manuscript to LaTeX. Translation here is "academic translation" — take the scientific content the author wrote in Chinese, re-express it in idiomatic academic English, then typeset it into LaTeX. **It is not sentence-by-sentence literal rendering, and not a second polish** (polishing is `lucas-paper-polish`'s job; this skill stops once the Chinese is translated well, and never polishes English manuscripts).

## 1. Protect first, then translate

Before translating, pull LaTeX-sensitive fragments into placeholders (workflow step 3), and restore them when done:

- `$...$` `$$...$$` `\[...\]` `equation` `align` → `[[M0]]` `[[M1]]` (formula content is **not translated**)
- `\cite{key}` `\ref{sec:x}` `\label{...}` `\url{...}` `\href{...}` → `[[C0]]` (commands and keys are **not translated**)
- Code blocks, `` `inline code` `` → `[[V0]]` (code is **not translated**)
- Existing `\textbf{}` `\usepackage{}` custom macros → `[[C1]]` (kept as-is)

Translate only the Chinese narrative outside the placeholders. After restoring, `grep '\[\['` and confirm zero residue.

## 2. The five principles of academic translation

### ① Grasp the meaning, then build the sentence

Do not walk word by word along Chinese word order. Restate each sentence's core proposition plainly in your own words, then write it as idiomatic academic English.

- ❌ A word-for-word carry-over: the Chinese source's "the advantage of this method is self-evident" becomes "The advantage of this method is obvious" — Chinese word order kept and a needless copula added
- ✅ "The advantage of this method is evident" / "This method offers a clear advantage"

### ② Restore the logic hidden by Chinese word order

Chinese academic writing often hides contrast, causation, concession, and progression in word order; English must make them explicit with connectives:

- Chinese source: "this method is accurate, the computation is heavy" — two clauses with no connective; is it parallel? contrast? causal? the Chinese does not say
- English must pick one relation: "The method achieves high accuracy **but** incurs substantial computational cost." (contrast) / "The method **trades** computational cost **for** high accuracy." (trade-off)

When you cannot tell which relation the original means, **do not decide for the author** — pick the most conservative reading, or keep the original parallel structure and add a translator's note asking the author to decide.

### ③ One stable translation per term throughout

For technical terms, gene / protein names, model names, dataset names, and statistical terminology: pick one rendering and **use it consistently throughout**, never paraphrase into something vague.

- Build a term table (term → translation) and keep it consistent across the whole manuscript
- Spell out an abbreviation at first occurrence with the short form in parentheses: `Gradient Descent (GD)`, then GD
- English terms in mixed manuscripts (Transformer, BERT, ResNet) **keep their English form** — never translate them into something else

### ④ Fix common Chinglish

The high-frequency lesions of Chinese-to-English, corrected during translation:

| Lesion | Fix |
|------|------|
| Missing articles (bare count noun as predicate: "deep learning is popular technology") | Add a / the: "Deep learning is **a** popular technology" |
| Missing plurals (Chinese has no plural marker: "multiple model") | Add the plural -s: "multiple **models**" |
| Wrong tense (Methods should use past tense) | Methods / Results use past tense; general facts use present tense; citations of published work use present or past per field convention |
| Topic-first openings (the Chinese topic-comment frame carried over: "this method, its advantage…") | Rewrite as subject-verb: "**The advantage of** this method…" |
| Piles of weak verbs (make / do / get / use) | Use precise verbs: construct / perform / obtain / employ |
| Redundant category nouns (literal renderings of Chinese verb-object pairs: "conduct research", "achieve improvement") | Delete the redundancy: "research" (not "conduct research" in a compact sentence), "improve" (not "achieve improvement") |
| Stacked nominalizations ("the implementation and optimization of the feature extraction module") | Restore the verbs: "implementing and optimizing the feature extraction module" |
| Absolutes ("obviously", "proves", "completely") | Academic hedging: appears to / suggests / substantially (see §6 on no inflation) |

### ⑤ Punctuation, numbers, units

- Full-width Chinese punctuation → half-width English: full-width comma → `,`; full-width period → `.`; full-width colon → `:`; full-width semicolon → `;`; full-width parentheses → `( )`
- Chinese quotation marks → LaTeX ``` ``...'' ``` (two backticks on the left, two single quotes on the right); single quotes → `` `...` ``
- Ellipsis `……` → `\dots` (in math) or `...` (in body text)
- Em dash `——` → `---`
- Put a space between numbers and units: `20 ms`, `90\%` (a percent sign in LaTeX body text must be escaped as `\%`), `32\,000` or `32{,}000` (thousands separator)
- Number ranges: `10--20` (en dash), not `10-20`
- Angles / degrees Celsius: `$20^{\circ}\mathrm{C}$`

## 3. Handling mixed Chinese-English manuscripts

Common case: Chinese narrative carrying English terms, formulas, and citations. Handling:

- **English terms stay in English**: Transformer, softmax, cross-entropy, ImageNet — do not translate
- **Chinese narrative is translated into English**: connectives, verbs, descriptive content
- **Formulas and citations are protected as-is**: they go through the placeholders and are not translated

A mixed manuscript is treated as a Chinese manuscript (goes down the translation branch), but the translation volume is smaller than for an all-Chinese manuscript — only the Chinese parts are translated.

## 4. LaTeX handling of numbers, percent signs, and units

Handle the LaTeX syntax while translating:

- Percent signs in body text: `90%` → `90\%` (`%` is the comment character and must be escaped)
- Percent signs in math: `$90\%$` also works, or express the proportion as `0.90`
- Temperature / angles: `20$^{\circ}$C` or `$20^{\circ}\mathrm{C}$`
- Multiplication: `3×10^8` → `$3 \times 10^{8}$` (Unicode `×` becomes `\times`)
- Ranges: `3-5` → `3--5` (en dash for ranges)

## 5. Section-by-section register (reference while translating)

English register differs by section, consistent with `lucas-paper-polish`'s section conventions:

- **Abstract**: present tense for general facts + past tense for what this paper did; compact, 150–250 words
- **Introduction**: present tense for what is known, present perfect for recent progress, first person we propose / we present for this paper's contributions
- **Methods / Methodology**: past tense ("We trained...")
- **Results**: past tense for findings ("The model achieved..."), present tense when pointing at figures and tables ("Table 1 shows...")
- **Discussion**: present tense for interpretation, past tense when citing your own results
- **Conclusion**: present tense to summarize contributions and state significance

## 6. No inflation (inherits polish's calibration)

Translation never changes the strength of an argument. A cautious Chinese sentence does not justify a stronger English one:

- "may", "suggests", "to some extent" → may / suggest / partly; never prove / demonstrate / conclusively
- "first", "best", "crushes", "disruptive" → without evidence, never first / optimal / outperform everything / groundbreaking; soften it or flag it for the author to confirm
- When unsure about the strength of a claim in the Chinese, **err on the weaker side** — translate into the more conservative English and let the author decide whether to strengthen it

For the full verb ladder and inflation word list, see `references/academic-phrasebank.md` and `references/ai-tone-guardrails.md` in `lucas-paper-polish` — this skill uses the same scale while translating, but does not perform a second polish on English manuscripts.

## 7. No fabrication

Translation also honors polish's floor:

- Data, citations, experimental results, or mechanistic explanations absent from the original are never added
- Where the original is vague ("a certain method", the method left unspecified) — keep the vagueness or add a translator's note `[which method?]`; never fill in specifics for the author
- Illegible Chinese (OCR noise, typos) — add a `% TODO: source unclear here; translation to be confirmed` comment; do not guess

## 8. Self-check: after translation

Compare the Chinese source against the English `.tex` sentence by sentence:

- Is the scientific content of this English sentence the same thing the Chinese wrote? (every "not quite the same" must be reverted or flagged)
- Is the terminology consistent throughout? (grep the key terms and confirm one rendering)
- Are formulas / citations / commands untouched? (placeholders restored, `grep '\[\['` comes up empty)
- Did any cautious Chinese get translated into a strong English claim? (err on the weaker side)

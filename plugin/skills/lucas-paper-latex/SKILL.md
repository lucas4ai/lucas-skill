---
name: lucas-paper-latex
description: >-
  Converts a polished academic manuscript (Markdown / pasted text / existing .tex draft) into
  compilable LaTeX; Chinese manuscripts are first translated into academic English then typeset,
  English ones typeset without rewriting; protects math formulas, \cite/\ref/\label and custom
  macros, escapes special characters, maps titles/lists/figures/tables/citations legally, picks
  the right document class and packages, and compile-verifies (three-platform LaTeX setup in
  references/setup-latex.md). Never fabricates data/citations/claims. Use when the user mentions
  convert to latex, make it a tex paper, typeset as latex, markdown to latex, compile a tex
  submission.
metadata:
  version: "1.1.2"
  author: lucas
  user-invocable: true
  command_hint: "[Polished manuscript file path / pasted text / .tex draft]"
allowed-tools: Read Write Edit Bash Glob
license: CC-BY-NC-SA-4.0
---

# lucas-paper-latex — Polished manuscript to LaTeX

**Core principle: faithfully move the author's finished content into a compilable LaTeX document — swap the container, never the content; Chinese manuscripts take one extra pass of academic translation; English manuscripts are typeset as-is.**

Take a polished academic manuscript (Markdown / pasted text / existing `.tex` draft) and produce a compilable LaTeX document, with an **actual compile check**. If the body is Chinese, do an academic translation into English first, then typeset; if the body is English, typeset it directly, **without rewriting or polishing the language** (that is `lucas-paper-polish`'s job). Protect math formulas, `\cite`/`\ref`/`\label`, and custom macros throughout; escape special characters correctly; map Markdown structure onto legal LaTeX environments.

The role of this skill is a rigorous typesetter plus translator — put the author's finalized words into a compilable LaTeX skeleton and, for Chinese, deliver submittable English along the way. It is **not** a second polish; it does **not** rewrite claims, invent data, or add citations for the author.

## Division of labor with other skills in the system

| Scenario | Skill to use |
|------|----------|
| Literature search / finding papers | `lucas-paper-search` |
| Deep-reading a paper / reading notes | `lucas-paper-read` |
| Parsing PDF / images / DOCX into Markdown | `lucas-pdf-parse` |
| Existing draft; polish phrasing / remove AI tone / Chinese-to-English rewriting | `lucas-paper-polish` |
| **Typesetting the polished manuscript into compilable LaTeX (translate + typeset for Chinese / typeset English)** | **This skill (lucas-paper-latex)** |
| Reviewing problems this session's skill exposed | `lucas` |

> This skill is a **side-branch downstream** of the paper pipeline: it takes the output of `lucas-paper-polish` (polished manuscript → LaTeX final) and handles the **author's own** manuscript. Its direction is the inverse of `lucas-pdf-parse` (PDF → Markdown), and its responsibility is disjoint from `lucas-paper-polish` (changing language) — this skill only converts format; language problems in English manuscripts are handed back to polish.

---

## Trigger conditions

- Explicit mentions: convert to latex, generate tex, typeset as LaTeX, paper to LaTeX, Chinese draft to English latex, export tex, organize as LaTeX, produce a tex submission, make it a compilable tex, markdown to latex
- English: convert to latex, generate tex, markdown to latex, make a tex file, typeset as latex, export as tex, build the latex source
- Slash command: `/lucas-paper-latex`
- The user supplies a polished manuscript (MD / txt / `.tex` draft / pasted text) and wants LaTeX source

**Does not trigger**:
- Polish phrasing / reword / remove AI tone / Chinese-to-English rewriting → `lucas-paper-polish` (this skill does not change language; language issues in an English manuscript are out of scope here)
- Writing paper content from scratch / brainstorming ideas → this skill requires an existing manuscript; it does not write content
- Parsing only a PDF into Markdown → `lucas-pdf-parse`
- A `.tex` already exists and the user wants a review-style health check / a list of formatting problems → this skill produces "an organized .tex", not a problem list

---

## Inputs

Parsed automatically from `$ARGUMENTS` and context; the input is "existing text" — with no text there is nothing to convert (the only permitted follow-up question):

- **File path**: `./polished.md`, `./draft.tex`, `./intro.txt` — read with `Read`; Markdown / LaTeX / plain text are all fine
- **Pasted text**: the user pastes the manuscript directly into the conversation — process it directly
- **Scope**: when users say "convert only the abstract / only the Method", focus on that section while still keeping the overall structure and cross-references in view
- **Companion resources**: when the source cites images (`figures/*.png`) or already has `references.bib`, include them in the output directory (image paths preserved; see §Output and storage)

**Output language** (determined automatically, do not ask): a Chinese body is translated into English LaTeX (default); an English body is typeset as-is. **Do not** infer from the language of the user's question — many people discuss in Chinese while the manuscript is English. If the user explicitly wants Chinese LaTeX, switch to xelatex + xeCJK with Chinese fonts (see §Language decision).

---

## Main workflow

```
read → detect-lang → protect → (translate) → map-structure → escape → emit → restore → compile → save
```

1. **Understand the source**: `Read` the source file; map out section hierarchy, figures and tables, formulas, citations, code blocks, and the language of the body narrative. Structures you cannot understand (broken tables, formulas embedded in images) are flagged as-is, never guessed.
2. **Decide the language**: look at the **language of the body narrative** — Chinese (including mixed Chinese-English whose skeleton is Chinese) goes down the translation branch; English skips translation. The decision ignores the user's question language and ignores English inside terms / formulas / citations.
3. **Protect sensitive fragments (critical)**: before translating or escaping, pull the following fragments out as placeholders (e.g. `[[M0]]` `[[C0]]`); neither the translation nor the escape step touches them — this is the life-or-death switch for LaTeX validity:
   - Math environments: `$...$`, `\(...\)`, `$$...$$`, `\[...\]`, `equation`/`align`/`gather`/`eqnarray`/`multline`, and any formula carrying a `\label`
   - Cross-references and bibliography commands: `\cite` `\citep` `\citet` `\ref` `\eqref` `\autoref` `\label` `\url` `\href` `\pageref`
   - Code and monospace: code blocks, `` `inline code` ``
   - Existing LaTeX commands and custom macros: `\newcommand` definitions, `\usepackage{...}`, and any `\textbf{}` etc. already present in the source
4. **Translate (Chinese manuscripts only)**: perform academic translation on Chinese narrative outside the placeholders (principles in `references/zh-to-en-latex.md`); convert Unicode math symbols to LaTeX commands along the way (table in `references/latex-hygiene.md`).
5. **Structure mapping**: map Markdown structures to LaTeX environments (mapping table in `references/markdown-to-latex.md`): headings → `\section`/`\subsection`, lists → `itemize`/`enumerate`, tables → `tabular` + `booktabs`, images → `figure`, code blocks → `lstlisting`/`verbatim`, formulas verbatim.
6. **Escape the body**: escape the LaTeX reserved characters (`& % $ # _ { } ~ ^ \`) in the body; **do not escape inside math environments or command arguments** (they were protected in step 3).
7. **Apply the template**: pick the document class and packages (default `article`; for a user-specified conference / journal use the matching class, see `assets/templates/README.md`), then place the body into `\begin{document}...\end{document}`; package load order in `references/latex-hygiene.md` (`hyperref` loads last).
8. **Restore placeholders**: restore the placeholders from step 3 back into the original LaTeX fragments, and confirm nothing remains.
9. **Compile verification (requires a LaTeX environment, mandatory)**: detect with `which latexmk pdflatex xelatex` — if present, actually compile (English: `latexmk -pdf main.tex`; Chinese: `latexmk -xelatex main.tex`), read the `.log`, and fix what is fixable; **with no LaTeX environment, follow `references/setup-latex.md` to give the user platform-specific (Windows / Linux / macOS) install guidance**, and first run a round of static checks (`grep` for unescaped `&%/_`, unpaired `\begin/\end`, undefined `\cite/\ref`, leftover placeholders), telling the user "static checks passed; after installing LaTeX please re-verify locally with `latexmk -pdf`". Details in §Compile verification.
10. **Write to disk and deliver**: write to `./outputs/lucas-paper-latex/{slug}/main.tex` (`references.bib` / `figures/` alongside as needed), and deliver path + key points (source language, target language, template, compile status, pending placeholders).

---

## Supreme rule: swap the container, never the content

This rule overrides every other conversion consideration. Conversion is typesetting and (where needed) translation — **not** rewriting or completing.

- Do not add or remove the author's claims, data, thresholds, or experimental results; anything absent from the original is never added.
- Translation must not change meaning: same standard as `lucas-paper-polish`'s Chinese-to-English — swap only the linguistic shell, neither strengthen nor weaken conclusions, never turn correlation into causation, and never silently drop qualifiers.
- Placeholders and to-be-filled items in the source (`[repository URL to be added]`, `[dataset license to be confirmed]`) are kept as-is and listed at delivery — never invented, never silently dropped.
- When unsure whether something should change, leave it unchanged and flag it.

Acceptance test: after conversion, compare the source against the `.tex` paragraph by paragraph and ask, "Is the scientific content of this paragraph the same thing the author wrote down?" Every "not quite the same" must be reverted or flagged.

## LaTeX validity is a hard floor

Output must compile (or pass static checks in an environment without LaTeX). The classic fatal errors all live in the "protect" and "escape" steps:

- **Math environments survive intact**: `$...$`, `equation`, `align` etc. are preserved verbatim — never translated internally, never escaped internally.
- **Commands survive intact**: `\cite{key}`, `\ref{sec:x}`, `\label{...}`, `\url{...}` are kept whole; translation must not translate the `key` away and escaping must not turn `\` into `\textbackslash{}`.
- **Body reserved characters must be escaped**: escape `& % $ # _ { } ~ ^ \` in body text (table in `references/latex-hygiene.md`); but `&` in tables (column separator), `\\` (line break), and `_`/`^` in math are part of the syntax and are **not** escaped.
- **Environment pairing**: every `\begin{x}` has an `\end{x}`; `{}`, `$$`, `\[\]` all pair.
- **Package order**: `hyperref` loads last (or nearly last), `xurl` after `hyperref`, `natbib`/`biblatex` before `hyperref`.
- **Engine matches content**: pure English uses `pdflatex`; anything with Chinese or special Unicode uses `xelatex` + `xeCJK`.

## Protecting sensitive fragments

Both translation and escaping can mangle LaTeX — the translator's instinct will translate the key inside `\cite`, and the escape routine will turn `_` in math into `\_`. The defense is **placeholder first, restore last** (workflow steps 3 and 8):

- Use markers that cannot appear in body text as placeholders (e.g. `[[M0]]` for math fragment 0, `[[C0]]` for command 0).
- Translation, Unicode symbol replacement, and body escaping operate only on non-placeholder text.
- After restoring, `grep` for placeholder markers once and confirm none remain — a leftover `[[M0]]` is a direct compile error.

This step decouples "translate / convert format" from "LaTeX validity" and cannot be skipped.

## Language decision and Chinese-to-English translation

**Decision**: look at the body narrative language. Common cases:

- All Chinese → translate into English LaTeX (default action)
- All English → typeset directly; no translation, no polishing
- Mixed Chinese-English (Chinese narrative with English terms / formulas / citations) → treat as Chinese; translate the Chinese narrative and keep English terms and all LaTeX fragments
- The user explicitly wants Chinese LaTeX → do not translate; use `xelatex` + `\usepackage{xeCJK}\setCJKmainfont{...}`, and tell the user the corresponding Chinese fonts must be installed locally

**Translation principles** (details in `references/zh-to-en-latex.md`): grasp the meaning first then build the sentence; restore the logical turns hidden by Chinese word order; keep one stable translation per term throughout the manuscript; fix common Chinglish (articles / plurals / tenses / redundant category words); no inflation (a cautious Chinese sentence does not justify a stronger English one). Translation is "academic translation" — not sentence-by-sentence literal rendering, and not a second polish.

## Markdown → LaTeX structure mapping

Common mappings (full table and edge cases in `references/markdown-to-latex.md`):

| Markdown | LaTeX |
|----------|-------|
| `#` H1 | `\title{}` (top-level headings inside the body use `\section`) |
| `##` `###` | `\section{}` `\subsection{}` |
| `**bold**` `*italic*` | `\textbf{}` `\textit{}` |
| `` `code` `` | `\texttt{}` or `\verb||` |
| ``` code block ``` | `lstlisting` / `verbatim` |
| `- ` / `1.` | `itemize` / `enumerate` |
| `![alt](path)` | `\begin{figure}...\end{figure}` |
| `\|table\|grid\|` | `tabular` + `booktabs` three-line table |
| `[text](url)` | `\href{url}{text}` |
| `> quote` | `\begin{quote}` |
| `$...$` `$$...$$` | preserved verbatim |

## Templates and document class

Default `article` (generic preprint / unknown journal / arXiv); skeleton in `assets/templates/article.tex`. For a user-specified conference / journal, switch to the matching document class (IEEEtran / acmart / NeurIPS / ICML / llncs / apa7 etc.); switching points and pitfalls in `assets/templates/README.md`. **When the official `.cls`/`.sty` is not available, do not force IEEE/ACM/NeurIPS classes** (the compile will fail); fall back to `article` and tell the user at delivery that the document class must be replaced later.

## References handling

- Source comes with `references.bib` → use `\cite` + `\bibliography{references}`, and compile via the `bibtex` sequence (see `references/latex-hygiene.md`).
- Source has only `[1]` / `(Smith, 2024)` / footnote-style citations, no `.bib` → convert to `\cite{key}` and generate **placeholder `.bib` entries** from the source information, flagged "to be completed" (mark each missing field — author / title / year — individually). **Never fabricate** complete bibliographic records.
- Source uses Markdown links `[text](url)` → convert to `\href{url}{text}`; bare URLs → `\url{...}`.

## Compile verification (requires a LaTeX environment)

This skill produces a `.tex` that must compile, so compile verification is a **mandatory step**, not optional. Detect first, then branch on the result:

1. **Detect**: `which latexmk pdflatex xelatex` — the same command across all three platforms.
2. **LaTeX present**: actually compile (English: `latexmk -pdf main.tex`; Chinese: `latexmk -xelatex main.tex`), read the `.log` to capture warnings / errors, and fix what is fixable (unpaired environments, unescaped characters, missing packages — add missing packages on the fly with `tlmgr` / MiKTeX, see `references/setup-latex.md`); list anything that cannot be determined automatically (missing `.bib` entries, missing figures, missing Chinese fonts) for the user. A generated `main.pdf` means success.
3. **No LaTeX**: follow `references/setup-latex.md` to give the user **platform-specific** (Windows / Linux / macOS) install guidance, and run a round of static checks as a fallback — `grep` for unescaped `& % _`, unpaired `\begin/\end`, `??`-style undefined references, leftover placeholders, and whether `hyperref` loads last. State clearly: "static checks passed; after installing LaTeX please re-verify locally with `latexmk -pdf main.tex`".
4. **Never claim a compile that did not happen**: if `latexmk` was not run, do not say "compiles"; only say "static checks passed, pending local re-verification".

> If the current session environment has no LaTeX, the compile dimension cannot be completed in this session — that is a real constraint. Delivering the `.tex` to the user with good install guidance so they re-verify locally is acceptable delivery; but **never** present "static checks" as "compiled".

## Long documents

Treat long manuscripts with the same care as short ones; no front-load of precision and tail-off. When chunking is necessary, label every chunk ("part i / N") and make every chunk a complete compilable or spliceable artifact. Once the whole document is spliced together, run one complete structure-and-escape self-check and never claim the work is done without it.

## Content that cannot be read

When the source contains unreadable parts (formulas embedded as images in Word exports, broken tables, illegible figures): **do not guess the content and write a plausible-looking LaTeX snippet to fill the hole**. Tell the author clearly where the element is and that human review is needed, and leave a `% TODO: source <element> could not be parsed; pending manual review` comment at the corresponding spot.

---

## Delivery

- Give the on-disk path first (`main.tex` + adjacent `references.bib` / `figures/`), then three to five key points: source language → target language, document class, **compile status (compiled OK / static checks only + install guidance given)**, list of pending placeholders.
- **Do not inline the full `.tex` again** — a `.tex` easily runs to hundreds of lines; pasting it a second time after writing to disk is redundant noise; when the user wants to see it, give the path.
- Meaning-risk changes (sentences whose translation might have shifted the original meaning), pending placeholders, and unreadable content are **listed item by item** for the author to sign off — never handled silently.

## Output and storage

- **One directory per paper**: `./outputs/lucas-paper-latex/{slug}/`, where `slug` comes from the paper title / topic (kebab-case, **no timestamps**); repeated conversions of the same paper accumulate into the same directory — when it exists, update `main.tex` and `references.bib`; **never modify the author's polished manuscript in place** (the polished manuscript is polish's output; this skill saves its own copy).
- **Directory layout**:
  ```
  outputs/lucas-paper-latex/{slug}/
    ├── main.tex            # LaTeX source (final deliverable)
    ├── references.bib      # generated when the source has citations (placeholder entries flagged)
    ├── figures/            # images referenced by the source (original filenames preserved)
    └── main.pdf            # compile artifact (generated when the environment has LaTeX)
  ```
- **Image paths preserved**: `figures/*.png` etc. referenced by the source ship alongside the document, and their relative paths stay as-is inside the `.tex` (`figures/arch.pdf`) so it compiles directly locally; this is a deliberate exception to the "self-decoupling" rule — figure paths are required for compilation, not development traces.
- **frontmatter**: no YAML frontmatter on `.tex` (LaTeX has no such convention); when the source has frontmatter (e.g. polish output), map its title / author / date / abstract to `\title` `\author` `\date` `\begin{abstract}` — do not strip, do not rewrite existing information.
- **No hard line breaks inside paragraphs**: per CLAUDE.md — each `.tex` body paragraph is written on one line (LaTeX already breaks paragraphs on blank lines and ignores single newlines); never fold lines mid-sentence at column width; each list `\item` on its own line.
- **Lean delivery**: after writing to disk, give only path + key points + pending items, **never inline the full `.tex` again**.

---

## Follow-up handoffs

After the LaTeX is on disk, in order of common use:

- **`/lucas-paper-polish`**: if you want the translated English to go through another polish pass (wording calibration, AI-tone removal, syntax polishing), hand the English body of `main.tex` to polish — this skill only covers "translate well + typeset legally" and does not poach polish's work.
- **`/lucas`**: review the problems this conversion exposed in the skill (was the translation sentence-by-sentence literal? did math / command protection miss anything? did escaping mangle anything? was the template choice reasonable? were compile errors handled well?).

> Sample phrasing: "`main.tex` has been saved to `outputs/lucas-paper-latex/{slug}/main.tex` (`main.pdf` generated alongside); the Chinese was translated into English, using the article class, compiled OK with `latexmk -pdf`; 2 `\cite` keys still need bib entries from you (see the flags in `references.bib`). If this session has no LaTeX, switch the phrasing to 'static checks passed; after installing the environment please re-verify with `latexmk -pdf`' — install guidance in `references/setup-latex.md`. To make the English more idiomatic, follow up with `/lucas-paper-polish`."

---

## Key conventions

- **Swap the container, not the content**: conversion is typesetting + translation where needed; no rewriting, no completing, no changing claims.
- **Protect first, then translate/escape**: math environments and commands are pulled into placeholders first and restored last; `grep` confirms no placeholder residue.
- **Escape the body, never inside math**: LaTeX reserved characters are escaped only in body text; table `&`/`\\` and math `_`/`^` are syntax and are left alone.
- **No polishing of English manuscripts**: English input gets format conversion only; language problems go back to polish; this skill never oversteps into rephrasing.
- **Compiling is mandatory**: output must actually be compile-verified (`latexmk`); with no LaTeX in the environment, guide the user per `references/setup-latex.md` (three-platform install), run the static checks first, and honestly flag "not compiled, pending re-verification" — never dress static checks up as a compile.
- **Never fabricate references**: without a `.bib`, generate placeholder entries flagged as pending; no invented bibliographic records.
- **One directory, no in-place edits to the polished manuscript**: output lands in `outputs/lucas-paper-latex/{slug}/`; the author's polished manuscript stays untouched; the `.tex` carries no provenance comments or repository info.

## Quality floor

- **Self-check content against the source paragraph by paragraph**: for each paragraph ask "is the scientific content the same thing the author wrote down"; every "not quite the same" is reverted or flagged.
- **Zero collateral damage to math / commands / macros**: compile or static checks show no "math environment translated / escaped" or "`\cite` key changed" type errors.
- **Zero placeholder residue**: after restoring, the placeholder-marker `grep` must come up empty.
- **Zero escaping collateral damage**: body reserved characters all escaped; zero mis-escapes inside math / commands.
- **Compile verification (compile for real when possible)**: with LaTeX, compile passes and `main.pdf` is generated; without LaTeX, static checks come up empty + install guidance given, honestly flagged as not compiled.
- **No coasting on long manuscripts**: the same care across the full text; when chunked, every chunk is complete; never claim completion falsely.

---

## Reference file index

| File | Read when |
|------|-----------|
| `references/setup-latex.md` | Before compile verification: detecting / installing the LaTeX toolchain (Windows / Linux / macOS), handling missing packages, verifying the compile |
| `references/markdown-to-latex.md` | Doing structure mapping (full mapping table and edge cases for headings/lists/tables/figures/code/formulas/citations) |
| `references/latex-hygiene.md` | When escaping, protecting, replacing Unicode symbols, ordering packages, choosing the document class, or debugging compiles (reserved-character escape table, Unicode→LaTeX symbol table, compile sequences, error fixes) |
| `references/zh-to-en-latex.md` | Translating a Chinese manuscript (academic translation principles, protect-first workflow, term stability, Chinglish fixes, punctuation and number handling) |
| `assets/templates/README.md` | Choosing the document class / switching templates (switching points and pitfalls for article/IEEE/ACM/NeurIPS/ICML/LNCS/apa7, engine choice) |
| `assets/templates/article.tex` | Using the default article skeleton (generic English article starting point, pdflatex-compilable) |

---

## Version management

**Current version**: see frontmatter `version` and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**:
1. Increment `version` in the SKILL.md frontmatter
2. Write to `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. Tell the user the version number and the key changes
4. When the skill's source directory or frontmatter gains/removes/renames entries, run `./scripts/link-project.sh` per workspace convention to sync the discovery layer

Version numbering: MAJOR (breaking workflow / output-spec changes) / MINOR (new reference, new guidance, new template) / PATCH (wording, typos).

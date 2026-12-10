# LaTeX hygiene: escaping, protection, symbols, packages, compiling

Consult this file when escaping, replacing Unicode symbols, choosing packages, or debugging compiles. Core discipline: **body reserved characters must be escaped; math / command interiors get zero collateral damage**.

## 1. Protect first (mandatory step before translating / escaping)

Both translation and body escaping can mangle LaTeX fragments. Before starting, pull the following fragments out as placeholders (e.g. `[[M0]]` `[[C0]]` `[[V0]]`), process the body, then restore:

| Category | Contents |
|------|------|
| Math (`[[M]]`) | `$...$`, `\(...\)`, `$$...$$`, `\[...\]`, `equation`, `align`, `gather`, `multline`, `eqnarray`, and any fragment delimited by `$` |
| Commands (`[[C]]`) | `\cite` `\citep` `\citet` `\ref` `\eqref` `\autoref` `\pageref` `\label` `\url` `\href` `\usepackage` `\newcommand` `\renewcommand`, and any `\xxx{...}` already present in the source |
| Code (`[[V]]`) | Code blocks, `` `inline code` `` |

After restoring you must `grep` for the placeholder markers (e.g. `grep -n '\[\[' main.tex`) and confirm zero residue — a leftover `[[M0]]` is a compile error.

## 2. Escaping body reserved characters

Escape only in **body text**; math environments, command arguments, and code block interiors are **not** escaped (they are already protected).

| Character | Escape | Notes |
|------|------|------|
| `&` | `\&` | Column separator in tables — do not escape there; escape ampersands in body text |
| `%` | `\%` | Comment character; a percent sign in body text must be escaped ("90\% accuracy") |
| `$` | `\$` | Math delimiter; a dollar sign in body text must be escaped |
| `#` | `\#` | Macro parameter character; escape hashes in body text |
| `_` | `\_` | Subscript character; escape underscores in body text (filename `file\_v2`) |
| `{` | `\{` | Grouping |
| `}` | `\}` | Grouping |
| `~` | `\textasciitilde{}` | Non-breaking space; a tilde in body text |
| `^` | `\textasciicircum{}` | Superscript character; a caret in body text |
| `\` | `\textbackslash{}` | The escape character itself |

Frequent pitfalls:
- Percent signs are the most commonly missed: `accuracy 90%` → `90\%`; in math `$90\%$` also works, but body text usually just uses `90\%`.
- Underscores: `_` inside filenames and variable names must be escaped in body text (`file\_name`), is a subscript in math (`$x_i$`, not escaped), and inside `\texttt{}` should use `\verb` or the `underscore` package.
- Quotes: Chinese curly quotes and English straight quotes `"` → LaTeX's ``` ``...'' ``` (two backticks on the left, two single quotes on the right); single quotes `'...'` → `` `...` ``.

## 3. Unicode math symbols → LaTeX commands

Chinese manuscripts (especially those copied out of Word / web pages) often carry Unicode math symbols; replace them while escaping the body. Do the same for English manuscripts that contain them (typically from pasting). Before replacing, confirm the symbol is not inside a protected math environment — if a math environment does contain Unicode symbols, the source math itself is non-standard and the replacement must be done inside the math environment too (replacement inside math is not "escaping" but "symbol normalization", and proceeds as usual).

**Operators**
| Unicode | LaTeX |
|---------|-------|
| × | `\times` |
| ÷ | `\div` |
| ± | `\pm` |
| ∓ | `\mp` |
| · | `\cdot` |
| ∘ | `\circ` |

**Relations**
| Unicode | LaTeX |
|---------|-------|
| ≤ | `\leq` / `\le` |
| ≥ | `\geq` / `\ge` |
| ≠ | `\neq` |
| ≈ | `\approx` |
| ≡ | `\equiv` |
| ∼ / ~ | `\sim` (math similarity; a tilde in body text uses `\textasciitilde{}` instead) |
| ∝ | `\propto` |
| ≪ / ≫ | `\ll` / `\gg` |

**Arrows**
| Unicode | LaTeX |
|---------|-------|
| → | `\to` / `\rightarrow` |
| ← | `\leftarrow` / `\gets` |
| ↔ | `\leftrightarrow` |
| ⇒ | `\Rightarrow` / `\implies` |
| ⇐ | `\Leftarrow` |
| ⇔ | `\Leftrightarrow` / `\iff` |
| ↦ | `\mapsto` |

**Sets and logic**
| Unicode | LaTeX |
|---------|-------|
| ∈ | `\in` |
| ∉ | `\notin` |
| ⊂ / ⊆ | `\subset` / `\subseteq` |
| ⊃ / ⊇ | `\supset` / `\supseteq` |
| ∪ / ∩ | `\cup` / `\cap` |
| ∅ | `\emptyset` / `\varnothing` |
| ∀ / ∃ | `\forall` / `\exists` |
| ¬ | `\neg` / `\lnot` |
| ∧ / ∨ | `\wedge` / `\vee` |

**Greek letters**
| Unicode | LaTeX | | Unicode | LaTeX |
|---------|-------|-|---------|-------|
| α | `\alpha` | | Γ | `\Gamma` |
| β | `\beta` | | Δ | `\Delta` |
| γ | `\gamma` | | Θ | `\Theta` |
| δ | `\delta` | | Λ | `\Lambda` |
| ε / ϵ | `\epsilon` / `\varepsilon` | | Ξ | `\Xi` |
| ζ | `\zeta` | | Π | `\Pi` |
| η | `\eta` | | Σ | `\Sigma` |
| θ / ϑ | `\theta` / `\vartheta` | | Φ | `\Phi` |
| ι | `\iota` | | Ψ | `\Psi` |
| κ | `\kappa` | | Ω | `\Omega` |
| λ | `\lambda` | | | |
| μ | `\mu` | | | |
| ν | `\nu` | | | |
| ξ | `\xi` | | | |
| π / ϖ | `\pi` / `\varpi` | | | |
| ρ / ϱ | `\rho` / `\varrho` | | | |
| σ / ς | `\sigma` / `\varsigma` | | | |
| τ | `\tau` | | | |
| υ | `\upsilon` | | | |
| φ / ϕ | `\phi` / `\varphi` | | | |
| χ | `\chi` | | | |
| ψ | `\psi` | | | |
| ω | `\omega` | | | |

**Large operators and miscellany**
| Unicode | LaTeX |
|---------|-------|
| ∑ | `\sum` |
| ∏ | `\prod` |
| ∫ | `\int` |
| ∮ | `\oint` |
| ∬ | `\iint` |
| ⋃ / ⋂ | `\bigcup` / `\bigcap` |
| ∞ | `\infty` |
| √ | `\sqrt{}` (takes an argument) |
| ∂ | `\partial` |
| ∇ | `\nabla` |
| ∠ | `\angle` |
| ⊥ | `\perp` |
| ∥ | `\parallel` |
| ° | `^{\circ}` (e.g. `$20^{\circ}$`) |
| ′ / ″ | `'` / `''` (or `\prime`) |
| ℏ | `\hbar` |
| ℓ | `\ell` |
| ℕ ℤ ℚ ℝ ℂ | `\mathbb{N}` `\mathbb{Z}` `\mathbb{Q}` `\mathbb{R}` `\mathbb{C}` (requires `amssymb`) |

For rare symbols outside these tables: consult [Detexify](https://detexify.kirelabs.org/) or the `comprehensive` symbol list (`texdoc comprehensive`). When unsure, do not invent a command — keep the original Unicode and add a `% TODO: symbol <U+xxxx>, LaTeX command to be confirmed` comment.

## 4. Package load order

A wrong order produces bizarre errors. Recommended order (top to bottom):

1. `inputenc` / `fontenc` / `lmodern` (or `fontspec` under xelatex)
2. `geometry` (page layout)
3. `microtype` (micro-typography)
4. `amsmath` `amssymb` `amsthm` `mathtools` (math)
5. `graphicx` `booktabs` `caption` `subcaption` `float` (figures and tables)
6. `listings` (code)
7. `natbib` / `biblatex` (bibliography)
8. `xurl` (immediately before or after hyperref; breaks long URLs)
9. **`hyperref` loads last** (or nearly last) — it redefines many commands, so it must be loaded late to be correct
10. (optional) `cleveref` — **after** `hyperref`

Iron rule: `hyperref` must be last (or almost last). `xurl` only extends URL line-breaking rules correctly when loaded after `hyperref`.

## 5. Document class selection

| Scenario | Document class | Notes |
|------|--------|------|
| Generic / preprint / arXiv | `\documentclass[11pt,a4paper]{article}` | Default; compiles with pdflatex |
| IEEE conference / journal | `\documentclass[conference]{IEEEtran}` | Two-column; requires `IEEEtran.cls` |
| ACM | `\documentclass[acmsmall]{acmart}` | Requires `acmart.cls`; CCS concept codes |
| NeurIPS | Official `neurips_202X.sty` + `article` | Requires the official sty |
| ICML | Official `icml_202X.sty` + `article` | Requires the official sty |
| Springer LNCS | `\documentclass{llncs}` | Requires `llncs.cls` |
| APA (social sciences) | `\documentclass[man,12pt]{apa7}` | `man` mode defaults to raggedright; needs `\justifying` |
| Thesis | The university template (`uthesis` / `thuthesis` etc.) | Follow the university rules |

The fixed steps for switching document classes are in `assets/templates/README.md`. **When the official `.cls`/`.sty` is not available, do not force an IEEE/ACM/NeurIPS class** — the compile will certainly fail; fall back to `article` and tell the user.

## 6. Engine selection

| Content | Engine | Compile command |
|------|------|----------|
| Pure English / Latin characters | pdflatex | `latexmk -pdf main.tex` |
| Contains Chinese / CJK / complex Unicode | xelatex | `latexmk -xelatex main.tex` |
| Contains heavy scripts / special fonts | lualatex | `latexmk -lualatex main.tex` |

Chinese LaTeX essentials:
```latex
\usepackage{xeCJK}
\setCJKmainfont{Noto Serif CJK SC}      % or any Chinese font available on the system
\setCJKsansfont{Noto Sans CJK SC}
\setCJKmonofont{Noto Sans Mono CJK SC}
```
Compile with xelatex. This skill's default output is English (Chinese manuscripts are translated first), so the default engine is pdflatex; use xelatex + xeCJK only when the user explicitly wants Chinese LaTeX.

## 7. Compile sequence (with a bibliography)

The BibTeX workflow needs four passes:
```bash
pdflatex main.tex      # 1. generate .aux
bibtex main            # 2. process the bibliography
pdflatex main.tex      # 3. resolve citations
pdflatex main.tex      # 4. fix page numbers
```
Or let `latexmk` handle it automatically (recommended):
```bash
latexmk -pdf main.tex        # English
latexmk -xelatex main.tex    # Chinese
latexmk -c main.tex          # clean auxiliary files
```

## 8. Common compile errors and fixes

| Error message | Cause | Fix |
|----------|------|------|
| `Undefined control sequence` | Misspelled command / missing package | Check the spelling; confirm the package is loaded with `\usepackage` |
| `! Misplaced &` | Unescaped `&` in body text / table `&` inside a math environment | Use `\&` in body text; do not escape `&` in tables |
| `! Missing $ inserted` | `_` `^` or similar math characters used in body text outside math | Escape as `\_` `\textasciicircum{}`, or wrap in `$...$` |
| `! Undefined references` / `[?]` | Citations not resolved | Run another pass / run `bibtex`; confirm the key exists in the `.bib` |
| `! LaTeX Error: File 'xxx.cls' not found` | Official template file missing | Fall back to `article` and tell the user to fetch the official `.cls` |
| Chinese renders as boxes / disappears | Chinese compiled with pdflatex | Switch to xelatex + xeCJK + a Chinese font |
| `! Too many }'s` | `{}` not paired | Check the grouping braces one by one |
| `! Float too large` | Figure or table overflows the page | Adjust the `width` ratio, add `[htbp]`, or use `\clearpage` |
| Strange hyperref-related errors | hyperref not loaded last | Move `hyperref` to the end of the `\usepackage` list |
| Table overflows the margin | `p{0.3\linewidth}` ignores `tabcolsep` | Use the `p{(\linewidth - N\tabcolsep)*\real{ratio}}` formula |

## 9. Compile self-check commands

```bash
# Detect whether LaTeX is available locally
which latexmk pdflatex xelatex 2>/dev/null

# With latexmk: compile for real
latexmk -pdf main.tex 2>&1 | tee build.log
# Check that main.pdf is produced and scan the .log for Warning / Error lines

# Without LaTeX: static checks
# Unescaped & % _ in body text (excluding math / command lines)
grep -nE '(^|[^\\])[&%_]' main.tex
# Unpaired \begin/\end
grep -nE '\\(begin|end)\{' main.tex
# Placeholder residue
grep -nE '\[\[' main.tex
# Undefined references (the .log after compiling is more accurate; statically you can only check whether \ref/\cite have plausible keys)
grep -nE '\\(ref|cite|citep|citet|eqref)\{[^}]*\}' main.tex
```

Either way, **report the compile status honestly to the user**: compiled OK / static checks only (local re-verification recommended) / what is still broken.

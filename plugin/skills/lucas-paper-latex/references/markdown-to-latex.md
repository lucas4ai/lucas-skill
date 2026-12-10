# Markdown → LaTeX structure mapping

Consult this table when doing structure mapping. Principle: **stay faithful to the source structure** — as many heading levels, parallel items, and tables as the source has, that many levels, items, and tables the LaTeX gets; never merge / split / promote / demote on your own. Mapping swaps only the "syntax container", never the content.

## Heading levels

| Markdown | LaTeX | Notes |
|----------|-------|------|
| `# Title` (document top level, exactly one per document) | `\title{...}` + `\maketitle` | H1 is the document title and belongs in the preamble; do not write it as `\section` |
| `## Level one section` | `\section{...}\label{sec:...}` | Major section heading |
| `### Level two` | `\subsection{...}` | |
| `#### Level three` | `\subsubsection{...}` | |
| `##### Level four` | `\paragraph{...}` | Run-in heading, unnumbered |
| `###### Level five` | `\subparagraph{...}` | Rarely used |

Notes:
- The `article` class numbers `\section` by default; conference templates (IEEE/ACM/NeurIPS) have their own numbering rules — follow the template default and never hand-write `1.` `2.`.
- Give every `\section` a `\label{sec:short-name}` so body text can cross-reference it with `\ref{sec:short-name}`; labels use stable short names, never numbers.
- Markdown emphasis inside source headings (`**`) → `\section{\textbf{...}}` is usually unnecessary in LaTeX since headings are already bold; just drop the emphasis markers.

## Paragraphs and emphasis

| Markdown | LaTeX |
|----------|-------|
| Blank line separates paragraphs | Blank line separates paragraphs (LaTeX ignores single newlines, same as Markdown) |
| `**bold**` `__bold__` | `\textbf{...}` |
| `*italic*` `_italic_` | `\textit{...}` (use `\emph{...}` for emphasis) |
| `***bold italic***` | `\textbf{\textit{...}}` |
| `` `inline code` `` | `\texttt{...}`; use `\verb|...|` when it contains special characters (`#` `_` `%` etc.) |
| `~~strikethrough~~` | `\sout{...}` (requires `\usepackage[normalem]{ulem}`) |
| Two trailing spaces = forced line break | `\\` or `\newline` (use sparingly; academic prose usually relies on paragraphing) |

## Lists

| Markdown | LaTeX |
|----------|-------|
| `- ` / `* ` unordered list | `\begin{itemize}\item ...\end{itemize}` |
| `1.` ordered list | `\begin{enumerate}\item ...\end{enumerate}` |
| Nested list | Nest `itemize`/`enumerate`; indentation is enough |
| Task list `- [ ]` | With `\usepackage{hyperref}`, use `\item[\textcolor{...}{$\square$}]`, or the `easylist` package |

Notes:
- Write each `\item` on its own line (per "no hard line breaks inside paragraphs").
- A list should be introduced by a normal paragraph or heading, never left orphaned.
- Do not put blank lines between list items (unless you mean to start a new paragraph); tune spacing with `\itemsep`, though academic manuscripts usually keep the default.

## Tables

Markdown tables → `tabular` + `booktabs` three-line tables (`\toprule` `\midrule` `\bottomrule`), not `\hline` (`booktabs` is more professional and its rule weights are convention-compliant).

```markdown
| Method | Acc | F1 |
|--------|-----|----|
| Base   | 0.72 | 0.70 |
| Ours   | **0.89** | **0.87** |
```
→
```latex
\begin{table}[H]
  \centering
  \caption{Results on the benchmark.}
  \label{tab:results}
  \begin{tabular}{lcc}
    \toprule
    Method & Acc & F1 \\
    \midrule
    Base & 0.72 & 0.70 \\
    Ours & \textbf{0.89} & \textbf{0.87} \\
    \bottomrule
  \end{tabular}
\end{table}
```

Key points:
- Choose the alignment specifiers `l`/`c`/`r` by column content; long text columns use `p{width}` or `>{\raggedright\arraybackslash}p{width}`.
- `\caption` goes **above** `\tabular` (the `table` float convention: table captions above the table, figure captions below the figure).
- `\label` immediately follows `\caption`; reference with `Table~\ref{tab:results}` (the `~` prevents a line break).
- Long tables spanning pages use `\usepackage{longtable}`.
- Escape `%` `_` `&` inside table cells (` \% ` `\_ ` `\&`); the separator `&` and the row break `\\` are syntax and are not escaped.

## Figures

| Markdown | LaTeX |
|----------|-------|
| `![architecture diagram](figures/arch.png)` | `\begin{figure}...\includegraphics...\caption...\label...\end{figure}` |

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.8\linewidth]{figures/arch}
  \caption{Overview of the architecture. The encoder maps raw input to a latent representation before the decoder reconstructs it.}
  \label{fig:arch}
\end{figure}
```

Key points:
- Do **not** write the file extension in `\includegraphics` (write `figures/arch`, not `figures/arch.png`) — LaTeX picks `.pdf`/`.png`/`.jpg` automatically, so vector `.pdf` and bitmaps stay interchangeable.
- Use relative widths like `width=0.8\linewidth`; never hard-code absolute sizes.
- `\caption` goes **below** `\includegraphics` (figure captions below the figure).
- `\label` immediately follows `\caption`; reference with `Figure~\ref{fig:arch}`.
- The alt text (`![alt](...)`) is a starting point for the caption, but expand it into a full declarative sentence (capitalized, ending in a period); do not copy the terse alt text.
- Subfigures use `\usepackage{subcaption}` with `\subfigure` or `\begin{subfigure}`.
- `[htbp]` (here/top/bottom/page) is enough for float placement; `[H]` (forced) needs `\usepackage{float}` and should be used only when absolutely necessary.

## Code blocks

| Markdown | LaTeX |
|----------|-------|
| ` ```python ... ``` ` | `\begin{lstlisting}[language=Python]...\end{lstlisting}` |
| ` ``` ... ``` ` (no language) | `\begin{verbatim}...\end{verbatim}` |

`lstlisting` (the `listings` package) supports syntax highlighting and line numbers, and is recommended:

```latex
\usepackage{listings}
\lstset{basicstyle=\ttfamily\small, breaklines=true, frame=single, language=Python}
\begin{lstlisting}[language=Python, caption={Training loop.}, label={lst:train}]
for epoch in range(E):
    for batch in loader:
        loss = model(batch)
        loss.backward()
\end{lstlisting}
```

Key points:
- Code blocks are **protected as a whole** (pulled into placeholders in the workflow's "protect sensitive fragments" step); body escaping never touches code interiors — `_` `#` `$` inside code are code characters, not LaTeX syntax.
- Code inside displayed math (`$$...$$`) is a different case; ordinary code blocks are preserved verbatim with `lstlisting`/`verbatim`.
- Long listings belong in an appendix rather than the body.

## Block quotes and footnotes

| Markdown | LaTeX |
|----------|-------|
| `> quoted text` | `\begin{quote}...\end{quote}` (short) or `quotation` (multiple paragraphs) |
| `[^1]` footnote | `\footnote{...}` |

Academic prose rarely uses block quotes (they are someone else's words); when quoting another author's exact words, use `quote` together with `\cite`.

## Links

| Markdown | LaTeX |
|----------|-------|
| `[text](url)` | `\href{url}{text}` (requires `hyperref`) |
| Bare URL `https://...` | `\url{https://...}` (requires `url` or `hyperref`) |

Key points:
- Do not escape the URL inside `\href` (`hyperref` handles it); add `\usepackage{xurl}` so long URLs break automatically.
- Email: `\href{mailto:a@b.com}{a@b.com}`.

## Formulas

| Markdown | LaTeX |
|--------|-------|
| `$inline$` | `$inline$` (preserved verbatim, not escaped) |
| `$$display$$` | `\begin{equation}...\end{equation}` (numbered) or `\[...\]` (unnumbered) |
| Multi-line alignment | `\begin{align}...\end{align}` |

**Formulas are protected as a whole** — pulled into placeholders in workflow step 3 and restored in step 8. Inside a formula, `_` `^` `\frac` `\sum` and so on are math syntax; they are neither escaped nor translated.

Reference formulas with `Equation~\eqref{eq:loss}` (`\eqref` adds the parentheses). Give every displayed formula its own `\label{eq:short-name}`.

## Horizontal rules and oddities

| Markdown | LaTeX |
|----------|-------|
| `---` horizontal rule | Normally unused in academic prose; if a visual break is truly needed use `\hrulefill` or `\par\noindent\rule{\linewidth}{0.4pt}` |
| Repeated "decorative" `#` headings | Drop the decoration and use a normal `\section` |

## When the source is already LaTeX

When the source is a `.tex` draft, structure mapping is essentially "preserve as-is + hygiene repair":
- Keep all `\section`/`\begin{...}`/`\cite`/`\ref`/math environments exactly as they are.
- Fill in a missing preamble (document class, packages, `\title`/`\author`/`\begin{document}`).
- Fix obvious hygiene issues (unescaped `&%_` in body text, `hyperref` not loaded last, missing `\bibliographystyle`).
- **Do not rewrite LaTeX that is already correct** — copy the draft's `\textbf`, custom macros, and package-specific idioms as they are.

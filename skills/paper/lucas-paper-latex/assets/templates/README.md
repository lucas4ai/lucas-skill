# Template index — which one to use when

`article.tex` is the default skeleton (generic English article, compiles with plain pdflatex). When the user **explicitly specifies** a conference / journal, switch to the corresponding document class and the packages it needs; `article.tex` in this directory is a typesetting starting point, **not** a substitute for the official template — the official `.cls` / `.sty` still has to be downloaded from the venue site and placed in the compile directory.

## Document class quick reference

| Scenario | Document class | Key points and pitfalls |
|------|--------|-----------|
| Generic preprint / unknown journal / arXiv | `\documentclass[11pt,a4paper]{article}` | Default; compiles with pdflatex; start from `article.tex` |
| IEEE conference / journal | `\documentclass[conference]{IEEEtran}` | Two-column; authors use `\IEEEauthorblockN` / `\IEEEauthorblockA`; `\bibliographystyle{IEEEtran}`; keywords in `\begin{IEEEkeywords}` |
| ACM | `\documentclass[acmsmall]{acmart}` | Requires `acmart.cls`; `\bibliographystyle{ACM-Reference-Format}`; CCS concept codes via `\ccsdesc`; copyright statement via `\setcopyright{...}` |
| NeurIPS | Official `neurips_202X.sty` + the `article` class | Requires the official sty; fixed width and height; drop `\neuripsfinal` during anonymous submission |
| ICML | Official `icml_202X.sty` + the `article` class | Requires the official sty; authors go in `\icmlauthor` |
| Springer LNCS | `\documentclass{llncs}` | Requires `llncs.cls`; `\bibliographystyle{splink}`; strict section-numbering depth limits |
| APA (social sciences) | `\documentclass[man,12pt,natbib]{apa7}` | Requires `apa7.cls`; `man` mode **defaults to raggedright**, so add `\usepackage{ragged2e}` + `\justifying` to restore justified text; set the running head with `\shorttitle` |
| Thesis | The university template (`uthesis` / `thuthesis` / `sjtuthesis` etc.) | Follow the university rules; Chinese theses use xelatex |

## Fixed steps when switching document classes

1. Replace the document class line with the matching `\documentclass{...}` (with the arguments the venue requires: `[conference]` / `[acmsmall]` / `[man,12pt]`).
2. Replace the author / title block with the commands that class requires:
   - IEEE: `\IEEEauthorblockN{Name}` + `\IEEEauthorblockA{Affiliation\\Email}`
   - ACM: `\author{...}` + `\affiliation{...}` + `\email{...}` + CCS concept codes
   - apa7: `\shorttitle{...}` + `\author{...}` + `\affiliation{...}` + `\authornote{...}`
   - NeurIPS / ICML: the official sty's `\author{...}` or `\icmlauthor{...}`
3. Replace `\bibliographystyle{...}` with the style the venue requires (IEEEtran / ACM-Reference-Format / splink / plainnat / unsrtnat).
4. Switch the keywords environment: IEEE uses `IEEEkeywords`; ACM / article use `\noindent\textbf{Keywords:}` or a `keywords` environment.
5. **Do not** force an IEEE / ACM / NeurIPS / LNCS class when the official `.cls` / `.sty` is missing — compilation will fail on the missing class file; in that case fall back to `article`, tell the user explicitly at delivery that "the official template from the venue site must be fetched and the document class replaced", and add a comment at the top of the `.tex` naming the target template.
6. For Chinese or content containing Chinese fragments, switch the engine from pdflatex to xelatex and enable `\usepackage{xeCJK}` + `\setCJKmainfont{...}` (see the comment block in `article.tex`).

## Engine selection

| Content | Engine | Command |
|------|------|------|
| Pure English / Latin characters | pdflatex | `latexmk -pdf main.tex` |
| Contains Chinese / CJK / complex Unicode | xelatex | `latexmk -xelatex main.tex` |
| Contains heavy scripts / special fonts | lualatex | `latexmk -lualatex main.tex` |

This skill's default output is English (Chinese manuscripts are translated first), so the default is pdflatex + `article`; use xelatex + xeCJK only when the user explicitly wants Chinese LaTeX.

## Iron rule for package load order

Whatever the document class, the package order must hold (details in `references/latex-hygiene.md`):

1. Encoding / fonts (inputenc / fontenc / lmodern, or fontspec + xeCJK under xelatex)
2. Page layout (geometry)
3. Math (amsmath / amssymb / mathtools)
4. Figures and tables (graphicx / booktabs / caption / float)
5. Code (listings)
6. Bibliography (natbib / biblatex)
7. **`hyperref` loads last** (`xurl` after it)

A wrong order (especially hyperref not last) produces all kinds of bizarre errors.

## Selection flow

```
Did the user specify a conference / journal?
├─ Yes → the matching document class (needs the official cls/sty)
│       ├─ Official class files available locally → use them; adjust per the "fixed steps" above
│       └─ Not available locally → fall back to article; tell the user to fetch the official template
└─ No → article.tex (default), compile with pdflatex
```

Whichever you pick, the source content (sections, formulas, figures and tables, citations) is moved in as-is; only the document class and preamble change.

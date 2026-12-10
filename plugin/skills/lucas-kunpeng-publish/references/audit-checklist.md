# audit-checklist — Audit Checklist

The first five dimensions map to the five Kunpeng publishing requirements (each judgeable as compliant / non-compliant); the sixth is the ecosystem red line (takedown risk). Locate every issue to a **line number or section**, and grade its severity (high = non-compliant / takedown risk, medium = quality risk, low = suggestion).

## 1. External links in the body (requirement 1)

- Scan scope = **the body** (everything after the frontmatter, including the references section at the end and image captions); frontmatter is not published, so URLs in its `sources` field do not count as violations — they are kept as the verification ledger
- Scan for URLs and markdown links across the body, the references section, and captions — **any hit is high severity**
- Fix: convert citations to text attributions (document name · version/section); in the body's references section keep the entries but drop the URLs (if frontmatter already carries the corresponding url, delete outright); replace hyperlinks in the body with phrases like "see Chapter X of [document]"
- Watch for variants: footnote links, image hotlinks, and bare `<https://...>` URLs all count

## 2. Images (requirement 2)

- Scan for `![...](...)` and HTML `<img>`: **any hit is high severity**, delete it (also clear the frontmatter `cover` field)
- Alternative expression for architecture / flow content: hierarchical text description + table; **mermaid is not recommended** (the platform editor does not guarantee rendering)
- After deleting an image, check the surrounding references to it ("as shown in the figure below" → point to the text description or table instead)

## 3. Professionally rigorous wording (requirement 3)

- Colloquialisms / metaphors / jokes / rhetorical questions ("let's", "a piece of cake", "isn't that simple?") → medium severity, rewrite each occurrence as a declarative statement
- Absolute and marketing-style claims ("guaranteed", "completely solves", "revolutionary") → medium severity
- Conclusions without a source: convert to a text attribution or downgrade to "per [document]"; mark unverified claims `(uncertain)`
- Terminology: on first occurrence add a brief plain-language gloss (balancing rigor and readability); keep one consistent spelling per term throughout

## 4. Hands-on completeness (requirement 4)

- Every article must have all three: **code block + executable command + step-by-step operations**; any missing piece is high severity (a purely conceptual article is non-compliant)
- Code: runnable, dependencies and versions explicit, expected output stated; on finding errors → fix technically and report one by one
- Commands: copy-paste executable, with the run environment noted (directory, permissions, prerequisites)
- Steps: numbered, each step with a verifiable result (command output, file created, state confirmed)
- Technical credibility folds into this dimension: version wording consistent with the official one; unverified content listed as a hands-on verification todo

## 5. Real application (requirement 5)

- The tutorial's closing must present a real application scenario: production configuration, performance tuning, troubleshooting, business migration, etc.; ending with only a toy example → medium severity
- The application section must be concrete: which scenario, which parameters, what effect (quantified or sourced); give readers an entry point for transferring it to their own business
- When missing, how to add it: extend one step further from the article's existing hands-on content (e.g. use the benchmark script for real-workload parameter tuning); when the extension goes beyond what has been verified, mark `(uncertain)` and add a hands-on todo

## 6. AI traces and originality (ecosystem red line, explicit Huawei Cloud text)

Scan the whole article against the signals; record the location and an example sentence for each hit:

| Signal | Presentation |
|--------|--------------|
| Template-style phrasing | "This section will introduce", "let's", "it is worth noting", "in summary" appearing at high density |
| Empty closings | every section ending with an information-free summary paragraph |
| Unsourced numbers | performance figures / comparison conclusions with no source, no test environment, no reproduction command |
| Parallelism and stacking | three-part parallel structures, recursive stacking like "not only … but also … moreover …" |
| Uniform structure | every section the same length, headings phrased identically |
| Code apparently never run | syntax / API errors, output mismatched with the code, vague versions |
| Unverified claims | absolute statements + baseline-free good/bad conclusions |
| Originality problems | plagiarism / unauthorized reposting / unattributed translation, large blocks overlapping a single source |

**Trace-density grading**: low (1–2 signal types, AI can fix) / medium (3–5 types, or code apparently never run: AI can fix + key passages rewritten by a human) / high (6+ types, or the article is wholly AI-generated: hands-on verification by a human + rewriting in the author's own words are **mandatory**; AI revision does not remove the takedown risk — state this honestly in the report).

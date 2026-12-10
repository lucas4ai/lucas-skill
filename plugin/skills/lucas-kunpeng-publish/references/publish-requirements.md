# publish-requirements — Kunpeng Community Publishing Requirements Summary

## 1. Kunpeng publishing requirements (authoritative wording, provided by the user, 2026-09)

The audit treats these five requirements as the primary basis, each individually judgeable as compliant / non-compliant:

1. **No external links in the body**: scope = the body text pasted into the editor at publish time (including the references section at the end); frontmatter is local metadata that is not published with the article, so URLs in its `sources` field are **kept** as the verification ledger behind the in-text citations; in-text citations become **text attributions** (document name · version/section, e.g. "Kunpeng Hardenous Boot Tuning Guide, Chapter 2")
2. **No images**: zero images, including cover images and diagrams; mermaid code blocks are not guaranteed to render in the platform editor (they may show as raw source) — express architecture and flows with **text hierarchy + tables**
3. **Professionally rigorous wording**: predominantly declarative sentences; no colloquialisms, metaphors, jokes, rhetorical questions, or absolute claims; conclusions must be traceable (as text attributions), unverified ones marked `(uncertain)`; terminology accurate, with a brief plain-language gloss on first occurrence
4. **Include hands-on operations**: every article must contain executable content — code blocks, command lines, and step-by-step operations are all required; a purely conceptual article is non-compliant and needs a hands-on section added or a genre re-positioning
5. **Tutorials must show real application**: a tutorial goes beyond a minimal example — the closing must land on a real application scenario (production configuration, performance tuning, troubleshooting, etc.) so readers can transfer it to their own business

## 2. Huawei computing content ecosystem baseline (explicit text, Huawei Cloud community guidelines 2022-09)

Serves as the second layer of basis, with the focus on the takedown red lines:

- **AI-trace content gets taken down**: obvious AI traces, incoherent sentences, wrong code → takedown
- **GEO content gets taken down**: obviously machine-written for feeding large models, content written as corpus for LLMs; unverified claims, meaningless comparisons → takedown
- Not welcome: plagiarism / unauthorized reposting / unattributed translations, filler posts (no topic, no opening or closing), messy layout, advertising and marketing, unfair attacks on competitors' products, political and policy content
- Advisory recommendations (when they conflict with §1, §1 prevails): abstract ≤200 chars, numbered heading hierarchy, tables for comparisons and enumerations

## 3. Official-page verification reminder

- The Kunpeng community Content Publishing Guidelines page is JS-rendered and AI cannot fetch its body text; before each audit, remind the user to manually verify the latest wording: the `hikunpeng.com` developer blog column carries that guidelines document
- "AI-generated content ratio ≤30%" is an earlier research claim that could not be re-verified against the official text, so treat it as `(uncertain)`; in practice apply the conservative standard "obvious AI traces already carry takedown risk"

## 4. Case-submission channel (case zone, not the blog)

- Process: write per the template (Word / Markdown) → send to `usecase@huawei.com` → operations / marketing / brand / legal review → multi-channel publication
- Six-part template: case name, customer profile, project background, solution description, project value, other reference material
- Characteristics: all value claims quantified (e.g. development time 30→20 person-days, write bandwidth +17%); the five requirements in §1 apply equally (the case write-up has no external links and no images, and all data comes from the real project)

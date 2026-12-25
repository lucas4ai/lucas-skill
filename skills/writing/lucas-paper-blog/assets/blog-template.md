# Blog post template — lucas-paper-blog

<!-- Copy and use: fill in section by section against this template when generating a blog. Frontmatter is mandatory; each section carries length and writing guidance. -->
<!-- Principles: plain language (keep technical terms + attach plain-language explanations + give metrics a reading direction so readers learn the terms; formulas: purpose only), progressive (why→how→what), industry resonance (the intro hits a domain pain point), -->
<!-- interactive tone (self-Q&A + light humor, seasoning only, no jokes in serious places), author present (offer interpretation/judgment/gentle doubt, not a paraphrase), structure (one-sentence summary at the top as TL;DR; parallel points in lists, not stuffed into one paragraph; intro and closing sentences around lists; paragraph-to-paragraph handoffs), visuals (one external mood image at the top with no caption; keep the external link + local backup; do not reuse the same image on the same day (slug differentiates) + embed the paper's figures as needed with plain-language captions; emoji as light accents — resource-block platforms + H2 semantics + list keywords, none on numbers/caveats), length 3500-6500 characters, each paragraph ≤4-5 lines, -->
<!-- Title uses the paper keyword/acronym + a developer-facing hook. Never fabricate anything the paper does not state. -->
<!-- Subheadings (H2) stay clean and direct, without instructional parentheticals such as "(skip the details)" or "(short caveat section)" — those notes are writing hints here, not finished headings. -->
<!-- No hard line breaks inside paragraphs: body text and list items on one line, blank line between paragraphs (per CLAUDE.md). -->

---
title: "<lively title: paper keyword/acronym + a single developer-facing hook; do not cram in the full paper title>"
subtitle: "<optional: one-sentence subtitle stating the reader's payoff>"
paper: "<full original paper title>"
authors: ["..."]
arxiv: "<arXiv ID or empty>"
blog_date: "<YYYY-MM-DD>"
read_minutes: <8-12>
slug: "<kebab-case slug>"
category: "<single primary category (broad technical area), e.g. Artificial Intelligence / LLM / Machine Learning / NLP / Computer Vision / Multimodal / Reinforcement Learning / RAG / Agent / Intelligent Documents — see 'Output and storage' in SKILL.md for the recommended list>"
tags: [<2-4 generalized technical tags, e.g. LLM / AIGC / Artificial Intelligence / Intelligent Documents / RAG / Agent / Multimodal — use generalized tags, never paper-specific narrow labels; see SKILL.md for the recommended list>]
abstract: "<≤200-character post abstract — what the paper is about, the core contribution, what it means for readers; used for platform description/SEO/list preview, complementary to the body TL;DR>"
cover: "<external mood-image URL at the top — must be an image direct link starting with http(s):// (the remote address the body actually loads); ❌ do not write a text description like 'Bing daily image · ...', text descriptions go in cover_source>"
cover_backup: "<local backup path imgs/cover.<ext> — fallback when the external link dies>"
cover_source: "<optional: image source description, e.g. Bing daily image · <copyright> or picsum · seed=<slug>, for provenance/copyright attribution>"
---

<!-- The body starts with the intro; metadata lives only in frontmatter, never repeated in the body -->

<!-- ============================================================ -->
<!-- Title paradigms (pick one before writing: paper keyword/acronym + a single developer-facing hook; don't stack, don't cram in the full paper title)-->
<!-- ============================================================ -->
<!-- 1. Value style: <paper keyword>: state the complex value in one plain sentence -->
<!--    e.g. "ExtractBench: teaching AI to read any table like an accountant" -->
<!-- 2. Pain-point question style: why does <domain pain point> give <audience> headaches? -->
<!--    e.g. "Why does an LLM start making things up halfway through a 5,000-page financial report?" -->
<!-- 3. Number-contrast style: the <paper keyword> behind <most striking number/contrast> -->
<!--    e.g. "From 88% down to 28%: one paper measured every LLM's reading patience" -->
<!-- 4. Suspense style: <counterintuitive finding>: what <paper keyword> reveals -->
<!--    e.g. "Your LLM may be quietly dropping half your data: the truth ExtractBench measured" -->
<!-- 5. Benefit style: the <paper keyword> <audience> should read: what you get out of it -->
<!--    e.g. "If you build RAG, read ExtractBench: your document parsing may be dropping half your data" -->
<!-- When picking a title: use the keyword/acronym (ExtractBench, Mamba, CRISPR-Kids), not the full verbose title; pick exactly one hook, and make it hit "this might concern me" -->

<!-- Opening mood image: place after the H1, one only, no caption below; run scripts/fetch_cover.py to get it (slug + timestamp seed, different every time), manual picking forbidden -->
<!-- Script JSON: url → body external link + frontmatter cover; backup → cover_backup; source → cover_source -->
![mood image](<the external URL returned by the script>)

<!-- 💡 One-sentence summary (TL;DR): after the mood image, before the intro, a blockquote with the core conclusion so readers can judge at a glance whether to keep reading; not repeated at the end -->
> 💡 **TL;DR**: <1-2 sentences of core conclusion — which method solves which problem, who it is useful to, whether it is worth the read>

## Intro: pull your peers in with a domain pain point

<!-- 2-3 short paragraphs, about 300-500 characters. You may open with a question or a half-joking complaint ("let me start with a question that may hit close to home ..."), staging the target reader's domain pain point as their own experience, then leading naturally into the paper. -->
<!-- Avoid opening with the paper title and a pile of terminology. e.g. the ice-breaking pattern "that document-extraction pipeline of yours is running fine — are you sure it read the whole document?" — hits the pain point and asks a question at once. -->

<!-- Project resource block: after the intro, before the body, a blockquote with paper/code/dataset/project-page links, led by a prompt like "want to try it yourself?" (e.g. 想自己翻原文，资源放这). -->
<!-- One line each, markdown links [display text](URL), display text is the platform/resource name (e.g. GitHub · org/repo) — don't cram onto one line, don't paste long bare URLs. Omit when absent; never invent. -->
<!-- The paper line MUST include the full original paper title (verbatim, matching frontmatter `paper`), so readers can search the original paper later. -->
<!-- e.g.: -->
<!-- > **Want to try it yourself?** -->
<!-- > - 📄 Paper: [arXiv <id>](<url>) — <full original paper title> -->
<!-- > - 💻 Code: [GitHub · org/repo](<url>) -->
<!-- > - 📊 Dataset: [HuggingFace · <name>](<url>) -->

## What problem is this paper actually trying to solve?

<!-- About 500-800 characters. Explain the "pain point" in plain words — what is broken now, why it is broken, who is suffering. Use one analogy so non-specialists get it instantly. State the paper's research question in one sentence. -->
<!-- This is where the full paper name + authors + venue link first appear naturally, without a metadata dump. -->

## What is its approach?

<!-- About 800-1200 characters. Cover "how the authors thought about it", not implementation details. Use analogies for key mechanisms; for formulas say only "its job is X" — give at most one core formula and explain its purpose in words. -->
<!-- Attach a plain-language parenthetical to each technical term on first appearance. You may advance with self-Q&A such as "why does this happen? because ...". If there is an architecture diagram, embed it with a plain-language caption. -->

![architecture diagram](imgs/figX_xxx.png)
*Caption: one plain-language sentence telling readers what this figure is meant to show*

## How well does it actually work?

<!-- About 600-1000 characters. Pick 1-3 of the most striking numbers/comparisons and say "how much better/worse" in everyday terms. Do not reproduce the whole table; choose what makes the point. Pair with a result figure + plain-language caption. -->
<!-- Be honest: also mention in one line where it falls short (naturally, without killing the mood). -->

![key results](imgs/figY_yyy.png)
*Caption: plain-language read of the figure's trend/comparison*

## Why should you care?

<!-- About 400-700 characters. Practical meaning for developers/technical practitioners: which of your problems it solves, how you would use it, how it relates to your stack/direction. Tie in current trends (an AI product, a framework, an industry move). Give 2-3 "what this means for you" points — concrete enough to act on. -->
<!-- This is what separates a blog from a paper abstract — say the so-what, and land it on the reader's work. -->

## A sober look

<!-- About 200-400 characters, 1-2 short paragraphs. Honestly name the limitations/controversies (conflicts of interest, scale, unverified assumptions) without turning it into a critique. The tone is a friend's reminder, not a reviewer's. -->
<!-- This is a serious stretch: stay restrained, no humor. -->

## One-sentence summary

<!-- Already moved to the top as the TL;DR (see after the mood image); not repeated at the end, avoiding head-tail redundancy. -->

<!-- Note: the ending carries no repo/skill-internal information (the three lines of author/version/source) — the attribution block is abolished repo-wide, and the published piece stays self-contained. -->

<!-- Note: the ending also carries no disclaimer/special note such as "(data and conclusions all come from the original paper; the interpretation is the author's opinion, discussion welcome)" — follow CLAUDE.md's professional standard: the boundary between fact and interpretation lives in the prose, and the ending closes cleanly. -->

<!-- ============================================================ -->
<!-- Self-check list (go through it before saving) -->
<!-- ============================================================ -->
<!-- [ ] Title uses the paper keyword/acronym (not the full title) + a single developer-facing hook -->
<!-- [ ] Subheadings are clean, with no instructional parentheticals like "(skip the details)" or "(short caveat section)" -->
<!-- [ ] The intro enters via a domain pain point / tech-community event, with a question or humorous ice-breaker, not a pile of terminology -->
<!-- [ ] Interactive tone present (self-Q&A / light humor as accents), never slick, no jokes in serious places -->
<!-- [ ] The author's own thinking is present (interpretation/judgment/gentle doubt, labelled as conjecture rather than paper conclusion), not a paraphrase -->
<!-- [ ] Every technical term gets a plain-language parenthetical on first appearance -->
<!-- [ ] Technical terms are kept (not dodged), and metrics get a "what it is / higher is better?" reading so readers learn the terms -->
<!-- [ ] Formulas (if any) give purpose only, no derivation -->
<!-- [ ] Each paragraph ≤ 4-5 lines, long ones split -->
<!-- [ ] Parallel points (≥3) are split into markdown lists, not stuffed into one paragraph -->
<!-- [ ] Paragraphs hand off to each other, lists have introducing/closing sentences, the whole piece is one line rather than scattered dots -->
<!-- [ ] The one-sentence takeaway sits at the top (after the mood image) as the TL;DR, not repeated at the end -->
<!-- [ ] The results section has 1-3 concrete numbers + an everyday comparison -->
<!-- [ ] There is a "why should you care" section (so-what lands on the reader's work), not just a paraphrase -->
<!-- [ ] The resonance line is industry pain points (everyday analogies only explain concepts, never the main line) -->
<!-- [ ] Resource block's paper line carries the full original paper title (verbatim, matching frontmatter `paper`) -->
<!-- [ ] Emoji as light accents (resource-block platforms + H2 semantics + list keywords), none on numbers/caveats, not piled up -->
<!-- [ ] Caveats are honest but not mood-killing -->
<!-- [ ] Length 3500-6500 characters -->
<!-- [ ] One opening mood image (fetched by running scripts/fetch_cover.py with a slug + timestamp seed, manual picking forbidden), no caption; the body uses the external URL the script returned and the backup is already downloaded to imgs/, with frontmatter cover (**must be an http(s):// image direct link, not a text description**) / cover_backup / cover_source all present -->
<!-- [ ] frontmatter complete (including a single primary `category` + 2-4 generalized `tags`, no paper-specific narrow labels) -->
<!-- [ ] No repo/skill-internal information anywhere: the ending has no three-line attribution block (author/version/source) -->
<!-- [ ] No disclaimer/special-note tail at the end ("interpretation is the author's opinion, discussion welcome", "for reference only", etc.), closes cleanly -->
<!-- [ ] Paper facts are faithful to the original, nothing invented; anything uncertain marked (uncertain) -->

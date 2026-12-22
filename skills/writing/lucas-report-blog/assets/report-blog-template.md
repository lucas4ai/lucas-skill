---
title: "<Lively title: report keyword / event name / product name + a single hook; don't cram in the long full title>"
subtitle: "<Optional: one-line subtitle naming what the reader gets out of it>"
source_report: "<Original report title, so the provenance can be traced (no local path or file name)>"
blog_date: "<YYYY-MM-DD>"
read_minutes: <5-10>
slug: "<kebab-case slug>"
tags: [<2-4 broad technical tags, e.g. artificial intelligence / large language models / multimodal / AIGC / intelligent documents / RAG / Agent — do not invent report-specific narrow tags>]
abstract: "<≤200-character post summary — what the report is about, the picture after explaining it, what it means for the reader; used for platform description / SEO / list preview, complementary to the body TL;DR>"
cover: "<External URL of the opening image — must be a direct http(s):// image link; prefer a real screenshot from the report / process, then Bing image of the day, then picsum.photos; ❌ no text descriptions here, put them in cover_source>"
cover_backup: "<Local backup path imgs/cover.<ext> — the fallback when the external link dies>"
cover_source: "<Optional: image source description, e.g. report screenshot · <source> / Bing image of the day · <copyright> / picsum · seed=<slug>, for provenance / copyright labelling>"
---

<!-- Report to blog: everything serves the reader's knowledge value; meant for publication. -->
<!-- Value-driven: present high-value, reader-relevant content (not a mechanical transcription of every module); every paragraph adds knowledge; organize around what the reader wants to know; -->
<!--   the author's value comes from selection + organization + clarity + a grounded personal take on the event (the reader "saves time, catches the point, understands it, and knows where someone who looked closely stands"), not from empty editorializing. -->
<!-- Guiding principle: curate, explain, and offer a grounded personal read. Clarifications (sources agree/conflict here, what this number means, this is not verified yet) are woven inline, and the author states a recognizable view on the event in a conversational, partly colloquial voice, clearly separated from the facts. -->
<!-- Style lineage shared with lucas-paper-blog (accessible / explains the deep plainly / industry resonance / interactive tone); the content object is a "report". The fact layer stays faithful to the report; carry (uncertain) through. -->
<!-- Personal-IP practices: real-screenshot cover / everyday entry point / writer went and did it / chat-like delivery (NO "first / second / in summary" report-speak, colloquial phrasing welcome in personal-reaction passages) / real community feedback as evidence / a stated personal read. These shape the blog layer only. -->
<!-- Two bans (hard rules): no "timeline" section (fold into a sentence of prose or drop it), no detached labels like "cool down / things to note". A short personal-read section/passage near the end is encouraged. -->
<!-- Structure: how sections split serves "explaining it clearly + landing the read" — a continuous narrative, or by viewpoint (official/media/community), or by content theme; pick whichever explains best. When one side has several naturally parallel points, use a bulleted list (author's voice, no source-label prefix). -->
<!-- Author clarifications go inline at key points, plus one short personal-read passage near the end stating your own view in a human, partly colloquial voice; the closure opens with a transition that carries the previous text forward / calls back to the hook. -->
<!-- Output decoupling (hard constraint): the post is self-contained and does not depend on the local report — no full report text embedded; resource blocks carry external links only, never local report paths; no local files except imgs/; frontmatter source_report holds only the report title. -->
<!-- End with "References" (for verification), not "Key sources" (argument evidence). -->
<!-- No hard line breaks inside paragraphs: body text and list items go on one line each, paragraphs separated by blank lines (per CLAUDE.md). -->

![Cover image](imgs/cover.jpg)

<!-- 💡 One-sentence summary (TL;DR): after the mood image and before the intro, a blockquote giving "the picture after explaining it" so the reader can decide at a glance whether to keep reading; do not repeat it in the ending -->
> 💡 **In one sentence**: <1-2 sentences — what the report is about, and the picture once it is explained (what holds up / what is disputed / what it means for the reader)>

## Intro: pull the reader in

<!-- 2-3 short paragraphs, roughly 200-400 characters. Open with a question of your own / a half-joking gripe / a pain point that hits a concern, so the target reader's current headache is "played out" as a lived experience, then lead naturally into the report's core. -->
<!-- Avoid opening with a pile of report titles and jargon. Break the ice with a relevant concern + a question to yourself. Keep the voice chat-like (a friend showing you what they found); no "first / second / in summary" report-speak. -->
<!-- If the report supports it, sketch the "what I did → what I saw" hands-on spine here and carry it through the body; never invent a hands-on process the report lacks. -->

<!-- Resource block: after the intro and before the body, a blockquote with links to the key first-hand sources — external links only, no local report paths (see §Output decoupling). -->
<!-- One per line, markdown links [display text](URL), with the source name as display text. If the report has no public URL, list only the external sources; don't pad it and don't leave a "to be added" stub. -->
<!-- e.g.: -->
<!-- > **Want to try it yourself?** -->
<!-- > - 🌐 Official: <source name>(<url>) -->
<!-- > - 📰 Authoritative media: <source name>(<url>) -->

<!-- ============================================================ -->
<!-- Body: select first — pick the high-value, reader-relevant parts of the report (the report may be long with many modules; there is no need to carry them all over); -->
<!-- organize around what the reader wants/needs to know, not around the report's original structure. After each paragraph ask "what did the reader get from this?"; if nothing, delete or rewrite. -->
<!-- How sections split serves "explaining clearly" — continuous narrative, by viewpoint, by content theme; the three can be mixed, pick whichever explains best. -->
<!-- Every section is "curation + judgment in the author's voice": explain this block — what this side said, whether it was corroborated, whether it agrees or conflicts with the others, what it means, what is not verified, and then add 1-3 sentences of your own take right after the key description / number / official line / reaction (what you buy, what feels off, what it reminds you of), grounded in facts; do not save all opinions for the end. -->
<!-- When one side has several naturally parallel, enumerable points (a media outlet's three reservations, a handful of key findings), present them one bullet per item — list items in the author's voice, with no "Official: …" source-label prefix; attribute the source once. -->
<!-- Several sections are fine, and merging related material into one section is fine too — judge by density, don't split for the sake of splitting. -->
<!-- ============================================================ -->

<!-- Ways to organize sections (pick or mix by report type and content): -->
<!-- · Continuous narrative: fuse the sides into one or a few connected passages in the author's voice (the first choice when the information is fragmented) -->
<!-- · By viewpoint: ### Official / ### Media / ### Community — helps the reader see "what each side says"; that is curation and "explaining", and is allowed; state whether there is corroboration and whether the sides agree or conflict, then give your grounded read, without a reflexive right/wrong verdict -->
<!-- · By content theme: ## What happened / ## Where it is strong / ## Where it is hollow / ## What it means for you -->

## <Body section: explain this block in the author's own words>

<!-- Roughly 400-800 characters per section. The report's core facts — topic / background / key numbers / what happened. Attach one everyday analogy at the complex parts. -->
<!-- The first occurrence of a report-specific term gets a plain-language gloss. Time and numbers stay faithful to the report. If the event developed over time, fold the key milestones into one sentence of the narrative ("from X to Y"); no standalone "timeline" section. -->
<!-- Offer a clarification where it fits: "the most notable thing about this number is…", "sources agree/conflict on this point", "a more reasonable reading is…, because…" — and right after this description, a short grounded take of your own (conversational, partly colloquial). -->

![Key data chart](imgs/figX_xxx.png)
*Caption: one plain-language sentence telling the reader what this chart shows and what to look at (the report's data charts are copied into the post's imgs; they are the fact layer, so embed them where they help)*

<!-- Community reaction evidence: if the report preserved a comment screenshot / post screenshot, place it beside the quoted comment below (blur avatars/IDs if needed); if upstream did not preserve it, keep the comment as text and flag the missing image in delivery — never fabricate a screenshot. -->
![Community reaction](imgs/figX_reaction.png)
*Caption: <plain-language caption + source, e.g. "Figure: the most-replied comment under X's post, source: [link]">*

## <Closing / personal-read section: put it plainly — a transition that carries the previous text forward / calls back to the hook; a topic phrase or question as heading, no labels like "cool down">

<!-- Roughly 200-450 characters. This is the natural landing point of "explaining the matter + saying where I stand": synthesize what holds up, what is disputed, what is still unverified, and state your own bottom-line view on the event in a conversational, partly colloquial voice (e.g. "说白了…", "我反正是有点没看懂…", "这波我更倾向于…"), grounded in specific facts/quotes/screenshots from the report; mark any forward-looking guess as (speculation), and leave the final call to the reader. -->
<!-- Keep the transition connected: call back to the intro hook (if the intro threw out "someone cancelled their subscription", pick it up here with "before you sign up / cancel…" or "to put it plainly…"), or use "then again". -->
<!-- Do not conclude on the reader's behalf: state your bottom-line read plainly (conversational / partly colloquial), mark speculation as (speculation), and leave the final call to the reader; do not prescribe what they should do. Caveats belong in the relevant passages of the body wherever possible. -->

---

<!-- References (not "Key sources"): pick the 3-8 most critical entries from the report's source index that carry public external links, label their type/credibility, and let the reader verify the provenance — this echoes the "curation" positioning rather than serving as argument evidence -->
**References**

- <Source name> (<type, e.g. first-hand / authoritative media / community>) — <url>
- <Source name> (<type>) — <url>

---


<!-- ============================================================ -->
<!-- Title paradigms (pick one before writing: report keyword / event name / product name + a single hook; don't pile them up, don't cram in the long full title) -->
<!-- ============================================================ -->
<!-- 1. Concern-as-question: why does <report topic / pain point> give <audience> a headache? -->
<!--    e.g. "Qwen3.8-Max is open source now: should you switch off Claude?" -->
<!-- 2. Numeric contrast: the <keyword> behind <the brightest number / contrast in the report> -->
<!--    e.g. "2.4 trillion parameters open-sourced for the first time: where Qwen3.8-Max is strong and where it is hollow" -->
<!-- 3. Suspense: <a counter-intuitive finding>: what <report keyword> reveals -->
<!--    e.g. "Someone cancelled Anthropic: the real story inside a Qwen3.8-Max report" -->
<!-- 4. Benefit-led: the <keyword> <audience> should read: what you get out of it -->
<!--    e.g. "If you keep Claude Code running all day, read this Qwen3.8-Max report" -->
<!-- 5. Verdict-style: <keyword>: <one sentence that puts the matter plainly> -->
<!--    e.g. "Qwen3.8-Max: the first open Max-class model, but don't look only at the benchmark scores" -->
<!-- When picking a title: use easily recognized keywords, don't cram in the long full title; choose a single hook -->

<!-- ============================================================ -->
<!-- Self-check list (run through it before saving) -->
<!-- ============================================================ -->
<!-- [ ] The input is a "report" (not a paper) — papers go to lucas-paper-blog -->
<!-- Handoff check: if evidence.json / imgs/manifest.json exist, consume verbatim_comments (1-3), sources[].original_url, key_claims + type:evidence screenshots beside the claim, source grades, uncertain_items, swept/not-swept platforms, cover.external_url + is_scene_photo, and only publishable (+ anonymized for reaction) images; report any gap once, never fabricate -->
<!-- [ ] Value-driven: the content is high-value and reader-relevant (filler / repetition / what the reader does not care about is cut); every paragraph adds knowledge; organized around what the reader wants to know -->
<!-- [ ] Guiding principle held: curate + explain + a grounded personal read; short takes appear inline after key descriptions throughout the body (not only at the end), plus a bottom-line view in a conversational, partly colloquial voice, clearly separated from reported facts and without telling readers what to do -->
<!-- [ ] No standalone "timeline" section, no detached appendix labels like "cool down / things to note"; one short bottom-line personal-read passage/section near the end states the author's final view -->
<!-- [ ] The ending is "References" (for verification), not "Key sources" (argument evidence); nothing like a disclaimer / special note follows the references ("opinions are the author's own, feedback welcome" etc.) -->
<!-- [ ] The fact layer stays faithful to the report — nothing fabricated or exaggerated; the report's (uncertain) is carried through; fact and clarification sit in the same narrative, not split into a "fact section + evaluation section" -->
<!-- [ ] Section organization serves "explaining clearly + landing the read" (continuous narrative / by viewpoint / by theme can be mixed); if sections split by viewpoint, they state corroboration and agreement/conflict and give a grounded read rather than a reflexive verdict -->
<!-- [ ] If a list enumerates the sides' views: list items are in the author's voice, with no "Official: …" source-label prefix -->
<!-- [ ] The closing section uses a transition that carries the previous text forward / calls back to the hook ("to put it plainly", "before you X"…), gives the author's bottom-line view in a human, partly colloquial voice, and does not prescribe what the reader should do -->
<!-- [ ] Output decoupling: no full report text embedded; the resource block has external links only and no local report paths; no local files referenced except imgs/; frontmatter source_report holds only the report title -->
<!-- [ ] The report's images have been copied into the post's own imgs/, with no references to the original paths inside the report directory -->
<!-- [ ] The title uses a report keyword + a single hook and does not cram in the long full title; subheads avoid stiff "analysis" and "timeline" style -->
<!-- [ ] The intro enters through a domain concern / pain point, with a question or a bit of humour as an icebreaker; interactive in tone but restrained at serious points -->
<!-- [ ] Anti-manual voice: no "first / second / in summary / to summarize" report-speak; chat-like transitions and colloquial phrasing in personal-reaction passages; hands-on spine where the report supports it; real community feedback kept as evidence rather than sanitized consensus -->
<!-- [ ] Cover follows the priority: real report/process screenshot > Bing > picsum; frontmatter cover is a direct http(s) URL (from evidence.json cover.external_url when present), cover_backup and cover_source set; is_scene_photo=false labeled as a placeholder, never captioned as on-site; community reaction images embedded only when actually preserved upstream AND anonymized=true + publishable=true -->
<!-- [ ] Every technical term gets a plain-language gloss at first occurrence; metrics come with a reading direction -->
<!-- [ ] Every paragraph is ≤ 4-5 lines and long ones have been split; enumerations of ≥3 are list-ified; paragraphs are connected by transitions -->
<!-- [ ] The one-sentence summary is up front (after the mood image) as the TL;DR, and is not repeated in the ending -->
<!-- [ ] Emoji used in moderation, none on numbers/caveats, never piled up -->
<!-- [ ] Length 2,000-4,500 characters; frontmatter complete (with abstract ≤200 characters + cover as a direct http(s):// image link + cover_source); paragraphs are one line each -->

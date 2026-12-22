---
name: lucas-report-blog
description: >-
  Converts a structured, fact-dense report (event, survey, research or industry report) into a
  lay-reader- or peer-friendly blog post. Everything serves reader knowledge value: pick the
  high-value, reader-relevant content (not a mechanical transcription of every module); the author's
  value is selection + organization + clarity + a grounded personal take on the event, not
  argumentative grandstanding. The guiding principle is curating, explaining, and offering an
  independent read: clarifications (sources agree/conflict, what a number means, what is unverified)
  are woven inline, a grounded personal take supplements key descriptions throughout the post and
  lands as a bottom-line view in a conversational, partly colloquial voice, the timeline is folded into
  the prose when needed, the closure is a transition carrying the reader forward. Written as a real person who went and looked themselves —
  a chat log, not a manual: cover with a real screenshot, everyday entry points, the writer's own
  hands-on process, and actual community reactions as evidence. The post is
  self-contained, decoupled from the source report: no full report text embedded, resource blocks
  link externally only, no local paths except imgs/, and it ends with "References" (for verification),
  not "Key sources". Never fabricates; marks uncertain items. Use when the user mentions report to
  blog, blog this report, turn this report into a post, or report explainer.
metadata:
  version: "3.1.0"
  author: lucas
  user-invocable: "true"
  command_hint: "[report.md / report directory / pasted text]"
allowed-tools: Read Write Bash WebFetch
---

# lucas-report-blog — turning reports into blog posts

**Core idea: everything in the post serves the reader's knowledge value — surface the information in the report that is valuable and that the reader actually cares about, explain it so the reader finishes feeling "that saved me time, I caught the point, now I understand this", and give a grounded, personal read on what the event actually means. The author's value comes from selection + organization + clarity + an independent point of view, not from argumentative grandstanding.**

Input is a report (`lucas-news-report`'s event reports, survey reports, research reports, industry analyses, …). Close the distance with **domain concerns** and **industry resonance**; keep the tone approachable with **self-questioning and light humour** (everyday analogies only to explain a specific concept). Deliver an accessible, publishable post whose paragraphs are short without losing substance. Stand on the **reader-value perspective**: the goal is for the reader to want to open it, finish it, carry away knowledge value and understand the matter — not to retell the report or to grade it academically.

**Style standard — a real person's chat log, not a technical manual (personal-IP practices)**: the reference is not a particular author's voice but the transferable practices behind his 751 originals — ① **real-screenshot cover** (a screenshot from the actual process / result beats a designed marketing cover: it proves a person did the work); ② **everyday entry point** (a concrete pain point or a hot event, not a topic that only peers care about); ③ **writer went and did it** (buy / test / fall into the pit first, then share what was interesting or absurd — the writer's own hands-on process is the spine); ④ **chat-like delivery** (no "first / second / in summary" report voice; mixed long and short sentences, plain talk and light grumbles, like a friend showing you things one by one; **colloquial phrasing is welcome in personal-reaction passages**, while numbers, evidence and caveats stay precise); ⑤ **lived social feedback** (real community comments and personal observations are often what spread most — keep them as evidence, not decoration); ⑥ **a grounded personal read** (say what you actually make of the event, where you buy or reject the official line, what feels overhyped or underrated — an opinion earned from the report's facts, not a neutral digest). Apply these to the blog layer only; the fact layer stays faithful to the report.

## Division of labour with other skills in this ecosystem

| Scenario | Skill |
|------|----------|
| **Turning a report (event / survey / research / industry analysis) into an accessible blog post (for the public or for peers)** | **this skill (lucas-report-blog)** |
| Turning an academic paper into an accessible science blog | `lucas-paper-blog` |
| Deep dive on a news / hot event → full event report | `lucas-news-report` |
| Paper search / close reading / polishing | `lucas-paper-search` / `lucas-paper-read` / `lucas-paper-polish` |
| Retro on problems the skill exposed in this session | `lucas` |

**Relation to `lucas-paper-blog` (important)**: the two **share a style lineage** (accessible, explains the deep in plain terms, industry resonance, interactive tone, TL;DR up front, list-ification, mood image) but **differ in content object** — paper-blog takes papers, report-blog takes reports. **Paper input goes to paper-blog; report input goes to this skill.**

**Relation to `lucas-news-report`**: the news skill produces **only** the full event report + `evidence.json` + `imgs/manifest.json` (shared schema in `skills/research/lucas-news-report/assets/evidence.schema.json`). It does not write a blog version of its own; this skill is the **sole blog conversion path** for event reports, as well as the generic **any report → blog post** converter, and is where the author's own read on the event is expressed.

---

## Trigger conditions

- Explicit requests: turn this report into a blog post, make this report accessible, explain this report, event report to a publishable post, tell this report as a story, report explainer, walk me through this report
- English: report to blog, blog this report, turn this report into a blog post, explain this report, report explainer
- Slash command: `/lucas-report-blog`
- The user supplies a report `.md`, a report directory, or pasted text and wants an accessible, publishable blog post out of it

**Do not trigger**:
- The input is an **academic paper** and they want a blog post (→ `lucas-paper-blog`)
- They want a news event **researched** from scratch (→ `lucas-news-report`)
- They only want the report **summarized** in a paragraph (just summarize it directly)
- Paper search / close reading / polishing (→ the matching skill)

---

## Input

Identify the report source from `$ARGUMENTS` and the context:

- **Report markdown** (default): one report with frontmatter + modular body — typically `outputs/lucas-news-report/{slug}/*.md`, plus survey / research / industry analysis reports. `Read` the whole thing (**as blog input only**, see §Output decoupling — the output does not depend on it)
- **Report directory**: a directory holding the report `.md` files and an `imgs/` folder — **copy** the images into the post's own `imgs/`. When `evidence.json` and `imgs/manifest.json` are present (from `lucas-news-report@2.0.0+`), consume them as the authoritative evidence pack (verbatim comments, source grades, uncertain items, swept platforms, cover `external_url`, `anonymized` / `publishable` / `is_scene_photo` flags) and run the §Handoff check before drafting
- **Pasted text**: the user drops the report body into the conversation — read it directly

**Default** to treating the input as report markdown. **Ask once, at most**: if you cannot find the report at all, ask where it is and then continue.

---

## Main workflow

```
locate → read → select → outline → write → polish → save
```

1. **Locate the report + handoff check**: parse `$ARGUMENTS`, `Read` the full report; if `evidence.json` / `imgs/manifest.json` exist, validate the handoff (see §Handoff check) and report any gap once in delivery
2. **Read it through + select**: extract six things — topic/background, core facts, key data/charts, the positions or reactions of each side, the report's own analysis/conclusions, caveats/uncertainties; **then select what is high-value and reader-relevant** — the report may be long with many modules, so the post presents only the parts the reader needs to know and actually cares about; there is no need to carry every module over. Build an image inventory and **copy** the images into the post's own `{slug}/imgs/`
3. **Build the skeleton**: `Read` `assets/report-blog-template.md` and plan the sections against it. **Take "explain it + deliver value + give my read throughout" as the organizing axis**: organize around **what the reader wants/needs to know** (not around the report's structure); how sections split is subordinate to explaining the matter (a continuous narrative or a viewpoint-based organization both work); plan a short **inline take after key descriptions / facts / reactions** (not only at the end), plus one short bottom-line personal-read passage near the end, keeping the "timeline" folded into prose and the ending as "References" (see §Guiding principle). Choose an **everyday entry point** and, where the report supports it, a **hands-on spine** (§Writer went and did it). Pick a lively title (report keyword + hook)
4. **Write the post**: write section by section, paragraph by paragraph, following §Core guidelines — value-driven, accessible, explains the deep in plain terms, industry resonance, interactive and partly colloquial tone, hands-on spine + real social feedback where supported, **a grounded personal read in your own voice**, length, paragraph control
5. **Polish the tone**: read the whole draft — cut officialese and filler paragraphs (every paragraph should add knowledge), **hunt down "first / second / in summary" report-speak and replace it with chat-like transitions**, add self-questioning, light humour and a few colloquial, spoken-style lines in the personal-read passages (a garnish, not too dense), split long paragraphs, confirm every paragraph is ≤4-5 lines, confirm there is no standalone "timeline" section, confirm there are no local report paths, confirm the ending is "References"
6. **Save**: write to `./outputs/lucas-report-blog/{slug}/{YYYYMMDDHHmmss}_{slug}.md` and **copy** the images to `{slug}/imgs/`; include frontmatter
7. **Deliver**: path + title + one-line positioning; append the next-step handoff; **do not re-print the whole post inline**

---

## Core guidelines (style shared with lucas-paper-blog, adapted to reports)

### Value-driven: present high-value, reader-relevant content (the reason the post exists)

Everything in the post serves **the reader's knowledge value**. That is the goal; every guideline below is a means to it:

- **Present what is high-value and truly matters to the reader**: the report may be long with many modules — the post is not a mechanical transcription but a **selection** of what the reader needs to know and actually cares about (core facts, key turning points, signals in what each side says, what it means for the reader). While reading, keep asking: "Would the reader want to know this? Is this useful to them?" — what is useless, repetitive or filler gets cut
- **Every paragraph must add knowledge**: a fact / background / significance / what it means for you — at least one of them; after writing a paragraph ask "what did the reader get from this?", and if the answer is nothing, delete or rewrite it
- **Organize around what the reader wants/needs to know**, not around the report's own structure; readers open a post with questions in mind ("is this model actually strong?", "what does this have to do with me?"), and the post answers those questions
- **The author's value = selection + organization + clarity + a grounded read**: what was selected out (curation), whether the connections are clear (synthesis), whether "why it matters / what it means for you" is spelled out (significance), and whether the author states a recognizable, well-grounded view on the event (independent judgment) — a reader who finishes feeling "that saved me time, I caught the point, I understand it now, and I know where someone who looked closely stands" has felt the author's value. **It does not come from empty editorializing or picking a fight** (which would violate the fact-boundary rule below)

### Guiding principle: curate, explain, and offer a grounded personal read

Value is delivered by **curating and explaining**, plus **saying what you actually think about the event**. The post is not a neutral digest and not an argumentative essay: it presents verified facts first, then gives the author's own read in plain, sometimes colloquial language, clearly separated from the facts so the reader can agree or disagree.

- **What the author weaves in is "clarification + a grounded take"**: offer "what this means", "sources agree / conflict on this point", "the most notable thing about this number is…", "this is not verified yet" — and right after key descriptions, your own judgment: "my read is…", "to be honest, this part feels…", "I'm not buying the official framing here, because…". **Keep the take tethered to report facts and mark speculation as speculation**; never fabricate facts, never present an opinion as a verified fact, never tell the reader what they must do
- **Structure serves "explaining it clearly + landing the read"**: how you split sections depends on which telling is clearer — a continuous narrative, an organization by official/media/community viewpoint, or one by content theme are all fine; pick whichever helps the reader see it. **Short takes appear inline after key descriptions throughout the body**, with one bottom-line personal-read passage or H2 section near the end (e.g. a topic phrase or a question as the heading, not a stiff "Analysis" label)
- **Two things are banned**: ① a **"timeline" section** — a mechanical report component; if it matters, fold it into the prose and do not give it a section; ② a **"key sources" label** — an argument-evidence list; what the end carries is **"References"** (for verification)
- **Do not conclude on the reader's behalf**: state plainly what holds up, what is disputed, what is unverified, and where you stand; the reader still judges for themselves

### Plain language: "translate" the report into human words (keep the domain terms so the reader learns)

- **Keep the domain term + attach a plain gloss**: the first occurrence of a term uses "term (plain explanation)", e.g. "MoE (mixture of experts: a large total parameter count, but only a small part is active on each token)"
- **Give metrics a reading direction**: numbers come with "what quantity this is, whether higher or lower is better"
- **Never fabricate**: do not add what the report does not say; carry over what the report marks `(uncertain)`; stay faithful to the original report

### Progressive depth: background → core → impact

First say **why the report is worth reading**, then the **core content**, and finally the **impact / what it has to do with you**; attach one everyday analogy at the complex parts; proceed step by step.

### Industry resonance: hit the reader's domain concerns

Open the intro with a domain pain point or a recent event related to the report's topic; everyday analogies are only for explaining concepts and never carry the resonance line; keep pain points specific to a direction / scenario / role.

**Everyday entry point (don't have topic snobbery)**: the hook should be something a non-specialist actually meets — a concrete annoyance, a "what should I do about X" question, a recent event everyone has seen. A reportedly "basic" question that helps most readers beats a deep source-code analysis only peers applaud. The report's depth is still delivered in the body; only the *door* is easy to walk through.

### Writer went and did it: the hands-on spine

Where the report contains first-hand tests, measurements, screenshots, or the writer's own trials, make that the narrative spine: **what I did → what I saw → what was funny / absurd / unexpected → what it means**. Even when the report is second-hand, keep the writer visible as the person who went through the material ("I pulled the full thread and compared the numbers: …"). Never fabricate a hands-on process the report does not support — if the report has none, say "the report records …" and let the selection/clarification carry the author's presence instead.

### Lived social feedback: keep real reactions, not sanitized consensus

Community comments, personal emoticons and real-life observations are often the most-shared part of such posts. When the report carries community reactions, select 1–3 representative comments or reactions **verbatim or near-verbatim** (with source attribution and the report's credibility marking) and place them where they land hardest — a concrete complaint, a funny reply, a personal observation beats a paraphrased "users are divided". Keep the positive / neutral / negative distribution honest; do not cherry-pick only the extreme or the flattering. If the report has no community-reaction module, do not invent one.

### Tone: self-questioning + light humour, written like a chat log

Advance with "why is that? Because…"; use light humour at transitions to close the distance; boundary: stay restrained at serious points (numbers, unverified points, clarifications) — no jokes there.

**Anti-manual voice (hard style rule)**: never write "first / second / in conclusion / to summarize" report-speak, and never present the post as a spec sheet. Write like a friend who went and tried something and is sending you voice messages: short sentences mixed with long ones, plain talk, an occasional grumble or self-deprecating aside, and colloquial turns of phrase where you react to the event ("说白了", "这波属实有点", "我反正是有点没看懂"). Section headings are topic phrases or questions, not "analysis / outlook / summary". The author's presence comes from *what I actually did and saw* (see §Writer went and did it), inline clarifications, and a stated personal read (see below) — not from a stiff "analysis" section.

### Stating the personal read: opinion with a spine, in a human voice

The author should have something to say about the event **as the story unfolds**, not only in a closing paragraph:

- **Attach a short take right after key descriptions**: after a core fact, a key number, an official statement, a turning point, or a representative community reaction, add 1–3 sentences of your own reading — what this actually says, whether you buy it, what it reminds you of, what feels odd or worth watching. Use a conversational, partly colloquial register; **do not save all the opinions for the end**
- **State a clear bottom-line view too**: 1–3 paragraphs of real judgment near the end — which reading you find convincing, where the official framing feels thin, what is genuinely impressive or overhyped, what you would watch next
- **Ground every judgment in the fact layer**: point back to a specific number, quote, screenshot, or source conflict from the report; mark any forward-looking guess as `(speculation)`
- **Separate opinion from fact**: signals like "my read", "to be honest", "I'm not buying X, because…", "if the numbers hold up…" make it clear what is the author's take vs. what the report established
- **No prescriptions**: you may interpret and evaluate, but do not tell readers what they should buy / believe / do; leave the final call to them

### Author presence through clarification and judgment

- Give clarifying readings at key points: "the most notable thing about this number is…", "sources agree / conflict on this point", "a more reasonable reading is…, because…"
- Mark what holds up / is disputed / is unverified: which parts several parties confirm, which appear in only one place, which are official self-reports
- **Weave short takes inline after descriptions throughout the body** (especially after facts, numbers, official lines, and community reactions), and close with one bottom-line personal-read passage; the voice stays personal but the post is not an opinion column
- Boundary: grounded in report facts; do not add what the report lacks; opinion is allowed, fabrication is not

### Length and rhythm

Target **2,000–4,500 characters**; every paragraph ≤4-5 lines; use subheads and lists liberally while keeping the narrative connected.

### Structure: TL;DR up front, organized to explain, transitions between paragraphs

- **Put a one-sentence summary up front as the TL;DR** (the picture after explaining: what holds up / is disputed / what it means for the reader); do not repeat it in the ending
- **How sections split serves "explaining it clearly + landing the read"**: a continuous narrative, by viewpoint (official/media/community), by content theme — pick whichever explains best, and mixing is allowed; in viewpoint-organized sections state clearly "what each side says, whether there is corroboration, whether they agree or conflict", then give your own read without turning it into a right/wrong verdict
- **Two bans** (hard rules): no "timeline" section (fold into a sentence or drop it), no detached appendix labels such as "cool down / things to note"
- If there is a closure, open it with a **transition that carries the previous text forward / calls back to the intro hook** ("to put it plainly", "before you X", "then again"), state your bottom-line read in a human, sometimes colloquial voice, and let the reader decide
- Enumerate parallel points (≥3) as markdown lists; keep transitions between paragraphs

### Title: lively + report keyword + hook

Use easily recognized keywords (event name / product name / topic) and do not cram in the long full title; add a single hook; keep subheads (H2) clean and direct (a direct question or a topic phrase), **never "timeline" style**, and no instructional parenthetical notes.

### Images and visuals: real screenshots first, decked-out stock art last

Mainstream practice has shown that a **real screenshot from the process / result** (a product UI, a chat screenshot, a captured output) works better than a designed marketing cover: it signals a real person did the work, not a content mill. Rule: **cover priority = a genuine screenshot available in the report → a real screenshot from the writer's own process → Bing image of the day → picsum.photos**.

- **Cover (at the top)**: at the very start of the body after the H1, no caption; **embed it in the body directly via the external URL** (also download a copy to `imgs/cover.<ext>` as a backup), with frontmatter `cover` holding the **external URL**, `cover_backup` the local backup, and `cover_source` a source description (`report screenshot · <source>` / `Bing image of the day · <copyright>` / `picsum · seed=<slug>`). A real screenshot needs a factual source note, not an invented one
- **Copy the report's own images into the post's imgs and embed them where they help**: the report's data charts / key screenshots / community reaction screenshots are the fact layer — **copy them into the post's own `imgs/`** (use `imgs/xxx.png`) and embed them in the body with a plain-language caption. Never write a bare text path, and never reference the original path inside the report directory (see §Output decoupling)
- **Social-reaction images are evidence, not decoration**: when the report's community module preserved a high-upvote comment screenshot / post screenshot, embed it beside the corresponding quoted comment (blur avatars / IDs if the report has not already done so). If upstream did not preserve such images, write the comment as text and flag the missing image once in delivery — do not fabricate a screenshot
- **Emoji in moderation**: semantic emoji on H2s, relevant emoji on list keywords; none at serious points (numbers, caveats)

### Resource block: give References (external links) up front

- After the intro and before the body, place a resource block: the **external public sources** involved in the report (official site / media coverage / community posts / public demos), as a blockquote, one per line, markdown links
- **External links only, no local report paths** (see §Output decoupling); include the report's own URL only if it has a public one
- Lead in with the post's voice ("want to try it yourself?" / "the references are down here")

---

## Report-specific guidelines (how the domain differs from paper blogs)

### Handoff check (reports from `lucas-news-report@2.0.0+`)

The evidence pack is the single source of truth for facts and images; the report markdown is the readable rendering. Before drafting:

- **Required files**: `evidence.json` and `imgs/manifest.json` exist in the report folder. If either is missing (older report), say so once in delivery, fall back to reading the report, and never invent the missing evidence.
- **Original provenance & evidence screenshots**: carry `sources[].original_url` and `key_claims` into the blog's fact layer and References where relevant; embed `type: "evidence"` screenshots (`imgs/evidence-*.png`) beside the corresponding claim with their factual caption and exact quote from `imgs/manifest.json` — never paraphrase away the proof or retouch the quoted line.
- **Verbatim comments**: carry 1–3 entries from `evidence.verbatim_comments` (quote, platform, engagement, source URL) exactly as recorded; if the report's reactions module and `evidence.json` disagree, flag the conflict instead of picking silently.
- **Image privacy & cover**: copy only images with `publishable: true` from `imgs/manifest.json`; reaction screenshots additionally require `anonymized: true`. If `publishable: false`, keep the text quote and report the missing image once. Use `cover.external_url` as the frontmatter `cover` (must start with `http(s)://`) and mirror `imgs/cover.jpg` into the post's `imgs/` as `cover_backup`; carry `cover_source` and `is_scene_photo` (`false` = placeholder mood image, never caption as an on-site photo).
- **Fact boundary**: carry `uncertain_items`, source grades and swept/not-swept platforms; do not upgrade an uncertain item or an official self-report into a verified fact.
- **Gap reporting**: one concise sentence in delivery for any missing comment, screenshot, or cover URL; no fabrication.

## Output decoupling: the post is self-contained and does not depend on the local report file (hard constraint)

The post is an independent artifact meant for publication, so it must be **self-contained and decoupled from the source report** — a reader with only this post (plus the images in its own `imgs/`) should understand everything:

- **Do not embed the full report content**: after reading it through, retell it in your own words instead of reproducing long passages
- **The resource block carries external links only, never local report paths**: external public sources are fine; **do not link relative paths to the local report file** (they break once published). Include the report only if it is hosted at a public URL
- **Use no local files except imgs/**: images from the report are **copied into the post's own `imgs/`**; beyond that, reference no local file content
- **frontmatter `source_report` holds the report title only** (attribution without a local file name or path); the slug is enough to trace it back

> Why decouple: once the post leaves this workspace (a publisher or blog platform), every local path is a dead link and "see section X of the report" lands nowhere. Only a self-contained post can travel on its own.

### Explain, deliver value, and land a grounded read (applied to the report domain)

This is the guiding principle made concrete for reports — reports naturally come with "assessment/analysis" modules, and the blog layer is where the author turns those facts into a readable, opinionated-but-grounded take without sliding into a baseless verdict:

- **Organizing content by viewpoint is allowed**: the report's "reactions from all sides" module can be organized by official / media / community to help the reader see what each side says — that is itself curation and value delivery and does not violate the guiding principle
- **But the organization serves "explain + value + my read", not a scoreboard**: viewpoint subsections state what this side said, whether it was corroborated, whether it agrees or conflicts with the others, and what it means for the reader, then state where you find the argument convincing or thin — grounded in the evidence rather than a reflexive right/wrong verdict
- **Synthesizing into the author's own words is still the default**: when splitting by viewpoint would fragment the information, fusing the sides into a continuous narrative in the author's voice is clearer; when one side has several naturally parallel, enumerable points, list them one per item (list items in the author's voice, with no "Official: …" source-label prefix). In one sentence: **splitting "sections" by source is fine only if it serves clarity; listing "items" by content point always is**
- **Author clarifications and judgments inline + one dedicated personal-read passage**: fact and clarification/judgment fuse into the same narrative, with one short passage near the end making the author's bottom-line view explicit (conversational, partly colloquial), never a stiff "analysis" label

### Timeline: fold it into the prose, do not give it a section

Only when the report has a time development **and that development is necessary for explaining clearly** should you carry the key milestones in a sentence or a short passage inside the narrative; **do not create a "timeline" section**. If a long, twisty event genuinely needs visualization, embed a mermaid diagram or a trimmed list **at the relevant passage of the narrative** rather than giving it a section.

### Closure: a clarifying, opinionated close, no detached labels

If the post closes, the close is the natural landing point of "explaining the matter + saying where I stand" — synthesize what holds up, what is disputed, what is unverified, and give your bottom-line read in a human, sometimes colloquial voice, opening with a transition that carries the previous text forward / calls back to the hook ("to put it plainly", "before you X", "then again"). **Do not use detached appendix labels such as "cool down / things to note"**. Caveats belong in the relevant passages of the body wherever possible.

### References: for verification, not argument evidence

- End with **"References"** (not "Key sources"): pick the 3–8 most critical entries from the report's source index that **carry public external links**, label their type/credibility, and **let the reader verify the provenance** — this echoes the curation positioning rather than serving as argument evidence
- List only sources with public URLs, never purely local citations; if the report labels something "official self-report / showcase", carry that framing through in the post

### Data and charts

**Copy** the report's key data charts/tables **into imgs**, embed them, and add a plain-language caption; surface the key numbers that support the conclusions (tables already in the report may be transcribed in trimmed form).

---

## Output and storage

- **Directory layout** (images **copied** into the post's own `imgs/`):
  ```
  outputs/lucas-report-blog/{slug}/
    ├── {YYYYMMDDHHmmss}_{slug}.md   # the post (self-contained, does not depend on the local report)
    └── imgs/                         # mood image + images copied from the report
  ```
- **slug**: taken from the report topic or event name (kebab-case); it may match the upstream slug so the two line up
- **frontmatter**: `title` (lively version) / `subtitle` (optional) / `source_report` (the original report **title**, no local path) / `blog_date` / `read_minutes` / `slug` / `tags` / `abstract` (≤200-character post summary) / `cover` (external URL of the mood image) / `cover_backup` (local backup path) / `cover_source` (optional, source description)
- **`abstract` is the post summary in frontmatter** (≤200 characters): used for platform description / SEO / list preview, covering "what the report is about, the picture after explaining it, what it means for the reader"; it complements the body TL;DR (one-sentence hook) — abstract is a full paragraph, TL;DR is one sentence
- **`cover` must be a direct image URL starting with http(s)://** — a remote image address the body can actually load; ❌ never put text descriptions such as `Bing image of the day · <copyright>` or `picsum · seed: …` there (the text source description goes in `cover_source`); before saving, verify that `cover` starts with `http`
- **No disclaimer / special note at the end**: per CLAUDE.md — the closing "References" section is the end; do not append tails like "(compiled from the public reports above; opinions are the author's own; feedback welcome.)"; the boundary between fact and clarification lives in the prose
- **No hard line breaks inside paragraphs**: write body paragraphs and list items on a single line each, separating paragraphs with blank lines
- **Lean delivery**: after saving, return only the path + title + one-line positioning; **do not re-print the whole post inline**

---

## Next steps

Once the post is saved — ordered by how often they apply:

- **`/lucas-paper-poster`**: the post + `imgs/` can become a conference-size poster pptx (the skeleton is reusable)
- **`/lucas`**: retro on the problems this report-to-blog run exposed in the skill (value selection, the line between explaining and arguing, viewpoint organization, author presence through clarification, output decoupling, length)
- If the report came from `lucas-news-report`: the post is the publishable endpoint of that event report

> Sample phrasing: after the path + title, add one line — "if you want a single-image poster for sharing, `/lucas-paper-poster` can build one; if this report-to-blog run fell short somewhere, `/lucas` can retro it."

---

## Reference file index

| File | When to Read |
|------|-----------|
| `assets/report-blog-template.md` | Must read before saving: post skeleton + 5 title paradigms + frontmatter + per-section writing guidance + self-check list |

---

## Versioning

**Current version**: see the frontmatter `version` and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**: bump `version`, update `CHANGELOG.md`, tell the user, and run `./scripts/link-project.sh` when the source directory gained, lost or renamed entries.

Version rules: MAJOR (breaking process/output convention) / MINOR (new section, new paradigm, new reference) / PATCH (wording, typo).

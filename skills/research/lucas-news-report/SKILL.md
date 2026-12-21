---
name: lucas-news-report
description: >-
  Runs deep multi-platform research on a news story or hot event and produces a complete event
  report: first verify the event actually exists (confirm with the user when there is no coverage,
  the reference is ambiguous, or it smells like a rumor), then gather platform reactions (official
  statements and replies, authoritative media coverage, social platforms and user comments) —
  preserving verbatim community comments and their screenshots as evidence — and integrate them
  into a full report with a timeline and modular analysis; optionally append a lay blog version.
  Never fabricates unverified content, separates facts from assessment, grades sources, marks
  uncertain items. Use when the user mentions news dive, event report, news research, what happened
  with X, dig into this news story.
metadata:
  version: "1.3.0"
  author: lucas
  user-invocable: true
  command_hint: "[news event / topic / keyword / link]"
allowed-tools: Read Write Bash WebSearch WebFetch
---

# lucas-news-report — Deep research and full report on a news event

**Core idea: the value of researching an event lies in laying out the whole story, who stands where, and the credible evidence — but only if the event is real and you picked the right one. Wrapping vague information in a detailed report is worse than not writing one.**

Take the event / topic / keyword / link the user describes, **verify the news actually exists and disambiguate it** (stop and confirm with the user when it cannot be located or is untrue), then **collect reactions across platforms** (official statements and replies, authoritative media, social platforms and user comments) and integrate them into a full event report with a **timeline + modular analysis**. The full report reads official, so for publishing you can **append a lay blog version**. Stay in the **reader's shoes**: someone who never followed the story should finish it knowing "what happened, how each side sees it, how reliable this is" — not a pile of links or a side taken.

## Division of labor with other skills in this workspace

| Scenario | Skill |
|------|----------|
| **Deep research on a news story / hot event, multi-platform reaction roundup, complete event report** | **this skill (lucas-news-report)** |
| Academic paper search | `lucas-paper-search` |
| Close reading / critical appraisal of a paper | `lucas-paper-read` |
| Turning a paper into a lay science blog post | `lucas-paper-blog` |
| Retrospecting skill problems surfaced in this session | `lucas` |

**Boundary with `lucas-paper-blog`**: `lucas-paper-blog` turns an "academic paper" into a blog post; this skill's blog version popularizes a "news story / event" — different content objects, neither replaces the other.

---

## Trigger conditions

- Explicit mentions: follow up on a news story, dig into the whole story of this event, news research, hot-event retrospective, round up the coverage on this, how the platforms are reacting, news roundup, piece together the event, dig this story out for me, what is actually going on with X
- English: research this news, event report, news dive, what happened with X, roundup of coverage on X
- Slash command: `/lucas-news-report`
- An event / topic / keyword / link is supplied and the intent is to learn the real story of that event and how each side reacted

**Do not trigger**:
- The user only wants a known fact or the details of a single article (WebFetch / WebSearch directly is enough; no full research pipeline)
- Searching academic papers (→ `lucas-paper-search`)
- Turning a paper into a blog post (→ `lucas-paper-blog`)
- Retrospecting skills of the current session (→ `lucas`)

---

## Input

Parse the event description from `$ARGUMENTS` and the context (event name / subject / keyword / link / time cues). **This skill has two confirmation gates** (see §Verification guardrails) — this is the key difference from literature-search skills, and it is **not verbosity**: academic papers have stable identifiers (arXiv ID / DOI), whereas news events are fuzzy, time-sensitive, and full of same-name entities. Discovering only after a detailed report that you "researched the wrong event" or "chased a rumor" wastes an entire round of multi-platform collection and misleads readers. So when information is insufficient or the event cannot be located, **stop and ask one question** — that is more responsible than plowing ahead.

---

## Main flow

```
intake → verify (confirmation gates) → multi-platform collection → integrate & analyze → full report → (optional) blog version → save
```

1. **intake**: parse the event description and derive search keywords (Chinese and English, subject names, time window). Ask once when there is no information at all (the only follow-up that is not a confirmation gate)
2. **verify (confirmation gates, see §Verification guardrails)**: use WebSearch to confirm the news actually exists, pin down which event it is, and check its debunking status
3. **multi-platform collection**: `Read` `references/platforms.md` and search across the five channel classes "official / authoritative media / social platforms / user reviews / vertical and professional", collecting messaging, user reactions, and official replies
4. **integrate & analyze**: fix the narrative spine first (how to tell this event clearly overall — see §Coherence), then gather material module by module (background / facts / timeline / reactions / impact / controversy / information gaps)
5. **full report**: `Read` `assets/report-template.md` and write against the template structure — the modules are a retrieval skeleton, so weave the prose into a coherent narrative per §Coherence, then write it to disk
6. **(optional) blog version**: when the user asks for "a blog version / WeChat post version / lay version", `Read` `assets/blog-post-template.md` and rewrite the full report into a popular, publishable blog post
7. **save**: write the report to `./outputs/lucas-news-report/{slug}/{YYYYMMDDHHmmss}_{slug}.md` (the blog version goes in the same folder with a `_blog` suffix); deliver the path + one or two key points + follow-up handoffs; **never paste the full report inline again**

---

## Verification guardrails (core)

News research goes wrong most easily at the source: researching something that never happened, researching the wrong one of two same-name events, or treating marketing-account hype as real news and digging deeper. Hence two confirmation gates — **insufficient information means stop, ambiguity means ask, suspected rumor means flag**.

**Gate 1 · Really exists + locatable**: after the first WebSearch round, if **no authoritative / first-hand coverage** hits (only self-media copying each other, no original source, no time or place), **stop** and tell the user "no reliable coverage of this event was found", asking them to fill in the gaps (time / people / source link / keywords). Do not build a report on thin air.

**Gate 2 · Disambiguation**: if **multiple candidate events** match (same name, same subject at different times, same topic but different events), **stop** and list the candidates (one line each: event + time + one-line distinction), and ask the user to confirm which one before continuing.

**Suspected-rumor flag**: if the event appears only in marketing accounts / anonymous messages, or has already been authoritatively debunked, **do not dig into it as established fact** — mark clearly "this claim is currently unverified / has been debunked" and confirm with the user whether to continue on an "unverified" basis or abort.

> Once past both gates, **do not ask question-by-question afterwards**; a conflict between individual sources is simply listed side by side in the report with its credibility marked.

---

## Multi-platform collection (core)

**Why every platform**: a single source gives only one slice. Officials say only what they want to say, media each hold their own line, and user reactions hide in the comments. Only by sweeping all five channel classes does the reader see the whole event rather than one side's talking points. Details in `references/platforms.md` (query construction per channel class, typical entry points, caveats + source credibility grading table).

| Channel | What to collect | Typical entry points |
|------|---------|---------|
| Official | Messaging, official line, statements, apologies, replies | Official site / notices, official Weibo / WeChat Official Account, X/Twitter, launch event transcripts |
| Authoritative media | Fact-level verification, key timestamps, figures | Mainstream news outlets |
| Social platforms / communities | Public sentiment, user reactions, controversy focal points | Weibo, Zhihu, Reddit, X, Bilibili, Xiaohongshu, Douyin, V2EX, HN |
| User reviews | Feedback from real users, complaints, ratings | App stores, Black Cat Complaint, e-commerce reviews |
| Vertical and professional | Industry view, KOL / analyst judgment | Trade media, professional reviews, domain KOLs |

Collection rules:

- **Official messaging vs. facts**: record them separately. What the official side "says" is its line; "what actually happened" follows first-hand / authoritative sources — when they conflict, list both in the report with credibility marks
- **User reactions need a distribution**: do not just pick the most praised / most damning; give the positive / neutral / negative split plus representative views, avoiding over-generalization
- **Preserve verbatim community comments (hard rule — the downstream blog needs them)**: in the reactions module, record **1–3 representative comments verbatim** (or near-verbatim with quotes marked) with platform, engagement rough level and source link. This is not decoration: these lived, personal reactions are often what readers care about most, and `lucas-report-blog` uses them as the "lived social feedback" layer. Do not flatten them into "users are divided"
- **Official replies need provenance**: cite official statements with a clickable source where possible (notice link / Weibo link / screenshot caption), so the reader can trace them
- **Trim platform coverage to the event**: technical events lean on HN / Reddit / V2EX / Zhihu; consumer events on Xiaohongshu / e-commerce / app stores; policy events on authoritative media / official channels — you need not sweep every platform, but state in the report "which were swept, which were not, and why"

### Image collection (parallel to text, so the report "shows the evidence")

A text-only report reads dry, and official screenshots / data charts are themselves evidence. While collecting across platforms, **collect key images at the same time**:

- **Image types to prioritize**:
  - 📋 **Official screenshots**: notices, statements, apology letters, launch-event slides (proof that "the official side really said this")
  - 📊 **Data charts**: rating distributions, performance comparisons, sentiment trends (make numbers visual)
  - 🖼️ **Event / product photos**: the scene, the product UI, launch-event photos (let the reader "see" the event)
  - 💬 **High-upvote social reactions**: screenshots of top comments / posts (as evidence of a slice of opinion; **blur avatars/IDs to protect privacy**). **Treat these as required, not optional**: text-only reaction summaries leave the downstream blog with no image material — if the platform allows a screenshot, save it to `imgs/` alongside its verbatim quote. Record a one-line reason in the report when a platform could not be screenshotted ( login wall / no accessible image URL ) so the gap is explainable rather than silent
- **How to get them**: watch for image URLs in WebFetch output; to extract every image on a page, scan addresses with `curl -sL "<url>" | grep -oiP '<img[^>]+src="\K[^"]+"'`, then download the relevant ones to `imgs/` with `curl -L -o imgs/<descriptive-name>.<ext> "<img-url>"`
- **Embedding rules**: give every image a **factual caption** ("Figure: screenshot of X's official notice, source: [link] / [#]"), cross-referenced with the source index; **only download image URLs that really exist on the page, never invent an image address**; if a section has no usable image, leave the text alone rather than forcing one
- **Cover image**: place one mood image after the report title (at the start of the blog body) — prefer the most representative photo / screenshot from collection; when none fits, use picsum.photos (`seed=<slug>-<timestamp>`, different every time): `curl -L -o imgs/cover.jpg "https://picsum.photos/seed/<slug>-<timestamp>/1200/600"`

---

## Full report (core standards)

### Rigor: never fabricate at the fact level, separate facts from assessment

- **Based on verified sources**: point every key fact at a first-hand or authoritative source where possible; mark anything unclear or unverified as `(uncertain)` or "unverified", never fill the gap
- **Separate facts from assessment**: sections 1–4 (verification / background / timeline / reactions) are objective statements; analytical judgments carry an "Assessment:" prefix or clearly distinct tone, never mixed into factual statements
- **Grade source credibility**: the "Source index" grades every source as first-hand (official / the party involved / authoritative bulletin) > mainstream authoritative media > vertical trade media > social influencers / KOLs > ordinary user comments > marketing accounts / anonymous messages, so the reader can weigh them
- **Debunking / marketing-account detection**: content seen only in marketing accounts, or already authoritatively debunked, is not written up as established fact; suspected rumors are flagged separately

### Coherence: professional-editor standard, no mechanical layering

The report is organized by module (per `assets/report-template.md`): background and core facts, timeline, reactions (official / media / users / KOLs in separate subsections), impact and audience, controversy and risks, information gaps — but **the modules are the reader's retrieval skeleton, not the writing order**, and certainly not a fill-in-the-blank form.

- **Fix the narrative spine before writing**: answer "how is this event told as a whole" — who did what, what it triggered, how the sides maneuvered, where it stands now; then draw material across modules and organize along that spine, so the reader need not assemble the puzzle alone
- **Write background as narrative, not a 5W1H table**: weave the 5W1H into 2-4 coherent paragraphs of background and core facts, like a professional reporter's lede and body — not a Who: … / What: … questionnaire
- **Write reactions as contrast and tension**: open each subsection with one sentence on that side's position, then weave representative views into a narrative with comparisons and conflicts (e.g. "the official side says X [1], but media verification puts it at Y [2], while hands-on user tests land closer to Z [3]") — not one bullet per source
- **Expand each fact once**: develop a piece of information in the section where it does the most work, mention it in one clause elsewhere and cross-reference ("see §3 Timeline"), never repeat across sections
- **Sections connect**: open each section with a sentence that carries the thread forward, so the report reads as one line, not seven isolated drawers
- **Every module must analyze, not enumerate**: say what the module shows, how reliable it is, and whether information is missing

### Timeline: nodes carry meaning, interpretation follows logic

- **Node = time + event + meaning / impact**: do not just write "X happened", write what X changed (official response / shift in position / turn in sentiment / escalation / debunking correction); mark turning points explicitly
- **Key nodes carry sources**: tag nodes with source numbers (`[#]`), linked to the source index
- **Pick the form as needed**: table by default (time | event | meaning / impact | source); when the causal chain is clear and phases are distinct, use a mermaid `timeline` / `flowchart TD` (node text likewise carries meaning, no letter IDs)
- **Interpretation explains the logic of events, not boilerplate**: the reading under the table / chart answers how the sides' moves triggered each other, why the key turn happened, which phase the event is in (fermenting / responding / being characterized / wrapping up), and what to watch next; "starting point → turning point → current state" empty summaries are forbidden
- **For one-off events with no timeline, omit it and say so**

### Paragraphs and structure

Follow CLAUDE.md "Document output conventions": body paragraphs and list items are **written on a single source line** (never folded mid-sentence at column width), separated by blank lines; three or more parallel points go in a markdown list rather than being stuffed into one paragraph; mermaid node IDs stay semantic and interpretation uses content rather than letter IDs (per the `lucas-paper-read` convention).

---

## Blog version (optional)

The full report reads official and dense, suited to archiving and decisions; to **publish for a general audience** (WeChat Official Account / blog / community) append a blog version: retell the event from the full report's fact layer in a popular, relatable, interactive voice — not an abridged report, but a story an ordinary reader wants to open, finish, and take something away from.

- **Trigger**: write it only when the user asks for "a blog version / WeChat post version / lay version / something I can publish"; by default deliver only the full report
- **Keep the fact layer, change the expression layer**: the blog version's facts must match the full report (popularity is no license to fabricate or exaggerate); only the voice and structure change; keep `(uncertain)` marks
- **Follow `assets/blog-post-template.md`**: mood image + one-line takeaway + relatable lede + the event in plain words + how each side sees it (lightweight) + simplified timeline + my read + a cool-down; for tone, borrow `lucas-paper-blog`'s popular / interactive / author-present style (the content object is an event, not a paper)
- **Carry the community material into the blog version**: paste the verbatim comments recorded in the report and embed the saved reaction screenshots (blurred) beside them. Never throw away the reactions at the blog stage — the point of preserving them during collection is that the publishable version can show real people reacting, not just a summarized consensus. If a report predates this rule and lacks such material, say so once in delivery instead of inventing comments or screenshots

---

## Output and storage

- **Directory layout** (one folder per event):
  ```
  outputs/lucas-news-report/{slug}/
    ├── {YYYYMMDDHHmmss}_{slug}.md          # full event report
    ├── {YYYYMMDDHHmmss}_{slug}_blog.md     # blog version (optional)
    └── imgs/                                # key screenshots (official notices / data charts / social reactions / cover)
  ```
- **slug**: from the event's short name (kebab-case)
- **frontmatter**: `title` / `event` (full event name) / `subject` (topic tags) / `time_range` / `platforms` (channels actually swept) / `generated_at` / `generator` (this skill's name and version) / `uncertain_count` (number of uncertain items) / `cover` (optional, cover image URL)
- **No disclaimer / special-note tail**: follow CLAUDE.md — neither the report nor the blog version ends with a disclaimer such as "(The information above comes from public sources; the views are for reference only; feedback welcome.)"; the source boundary is carried by the "source index + credibility grading", and the body closes clean.
- **Lean delivery**: after writing to disk, return only the path + one or two key points (where the event landed + the most important finding / uncertainty); **do not paste the full report inline again** — the content is already on disk, re-pasting it is redundant noise

---

## Follow-up handoffs

After the full report is written — ordered by how often they apply:

- **(if not yet produced) blog version**: when the report reads too official and needs to go out to a general audience, append a popular blog version based on it (publishable on WeChat Official Account / blog); for the blog's writing layer, hand off to `lucas-report-blog` (personal-IP practices: real-screenshot cover, everyday entry point, hands-on spine, chat-like delivery, real community feedback as evidence)
- **`/lucas`**: retrospect the problems this research surfaced in the skill (verification judgment, platform coverage, source grading, quality of module analysis, whether community comments and screenshots were preserved)
- **`/lucas-paper-search`**: if the event involves academic / technical papers, search related papers for corroboration along the way (e.g. the technical report of an AI product)

> Example wording: after the path + key points, add "if you want this on a WeChat Official Account, I can turn this report into a popular blog version; and if anything in this research fell short, `/lucas` can retrospect it."

---

## Reference file index

| File | When to Read |
|------|-----------|
| `references/platforms.md` | during multi-platform collection — query construction, typical entry points, caveats for the five channel classes + the source credibility grading table |
| `assets/report-template.md` | when writing the full report — copy it as this report's skeleton (frontmatter + modules + timeline + source index + self-check list) |
| `assets/blog-post-template.md` | when appending a blog version — copy it as the blog skeleton (popular voice, publish-oriented) |

---

## Version management

**Current version**: see frontmatter `version` and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**:

1. Bump the `SKILL.md` frontmatter `version`
2. Write to `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. Tell the user the version number and the gist of the change
4. When this skill's source directory or frontmatter gains / removes / renames anything, run `./scripts/link-project.sh` per the workspace convention to sync the discovery layer

Version rules: MAJOR (flow / output-convention breaking) / MINOR (new channel, new module, new reference) / PATCH (wording, typos).

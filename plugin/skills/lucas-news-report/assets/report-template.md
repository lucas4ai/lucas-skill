---
title: "Event report: <event short name>"
event: "<full / canonical event name>"
subject: [<topic tags>]
time_range: "<event start-end time, or N/A>"
platforms: [official, authoritative media, social platforms, user reviews, vertical and professional]   # channels actually swept
generated_at: "<YYYY-MM-DD HH:MM:SS>"
generator: "lucas-news-report@1.2.1"
uncertain_count: <N>
---

# Event report: <event short name>

![Event image](imgs/cover.jpg)
<!-- Cover: prefer the most representative photo / screenshot from collection; when none fits, picsum.photos (seed=slug-timestamp) -->

> One-line overview: <1-2 sentences — what happened, current state, the single most important uncertainty / controversy>

---

## 1. Event verification

> Whether it really exists, when and where it first appeared, and its debunking status. This section is the premise of "whether this report can stand at all".

- **Really exists**: <yes / no / partially; which authoritative or first-hand sources confirm it>
- **First appearance**: <first-appearance time, first source / platform>
- **Disambiguation**: <if several same-name events exist, say which one was confirmed; write n/a when unambiguous>
- **Debunking status**: <not debunked / authoritatively debunked (source) / seen only in unverified sources — suspected rumor>

---

## 2. Background and core facts

State objectively what happened, with each fact pointing at a source; mark anything unclear as `(uncertain)`.
<!-- If on-scene / product screenshots or data charts exist, embed them here for visual immediacy; give each a factual caption + source; do not force an image where none fits -->

**Write 2-4 coherent paragraphs** (professional-reporter lede + body), weaving the 5W1H naturally into the narrative — not a Who:/What:/When: questionnaire; key facts carry source numbers (citing the source index `[#]`), and speculative content carries an "Assessment:" prefix.

<Paragraph 1 · lede: one sentence on the single most important thing — who, did what, current state>

<Paragraph 2 · course of events: how it happened, how it was discovered / set off, key figures and detail>

<Paragraph 3 · (if needed) background: who the parties are, earlier groundwork / prior history, why it drew attention now>

---

## 3. Timeline

Use the table below when the event has a course of development; for one-off events write n/a and explain. **Node = time + event + meaning / impact** — do not just write "what happened", write "what it changed"; mark key turning points with 🔑, and give key nodes source numbers.

| Time | Event | Meaning / impact | Source |
|------|------|------------|------|
| 2026-0X-0X | <what happened> | <what it changed: official response / shift in position / turn in sentiment / escalation / debunking correction; mark turning points 🔑> | [1] |
| 2026-0X-0X | <what happened> | <what it changed> | [2] |

When the causal chain is clear and the phases are distinct, switch to a mermaid `timeline` / `flowchart TD` (node text likewise carries meaning, no letter IDs).

Below the table / chart, add a **reading of the logic of events** (3-5 sentences): how the sides' moves triggered each other, why the key turn happened, which phase the event is in (fermenting / responding / being characterized / wrapping up), and what to watch next — "starting point → turning point → current state" empty summaries are forbidden.

---

## 4. Reactions from each side (modular analysis)

Open each subsection with one sentence on that side's position / leaning, then weave representative views into a narrative with comparisons and tension (with attribution and credibility) — e.g. "the official side says X [1], media verification puts it at Y [2], and hands-on user tests land closer to Z [3]"; use a list only for genuinely parallel points (controversy focal points, clustered complaints), not one bullet per source.

### 4.1 Official (messaging + replies)
<!-- If official notice / statement / launch-event slide screenshots exist, embed them here (with factual caption + source) -->
- Messaging: <how it was packaged, which talking points were fronted, which channels it was pushed through>
- Official replies: <statements / apologies / remediation commitments, with links>
- Shifts in the official line: <whether statements stayed consistent over time>

### 4.2 Authoritative media
- Key points of verificatory reporting: <verified facts, key figures>
- Original source: <trace to the first-hand story>

### 4.3 Social platforms / communities (user reactions)
- Sentiment distribution: <rough positive/neutral/negative proportions and a sense of sample size>
- Controversy focal points: <what people are arguing about>
- Representative views: <1-2 high-upvote quotes per side, with attribution>

### 4.4 User reviews (real users)
- Rating / feedback distribution: <ratings, typical praise / complaints>
- Complaint clusters: <clustered problems> (depending on event type; n/a if none)

### 4.5 Vertical and professional / KOLs
- Industry view: <how insiders / analysts see it>
- Conflict-of-interest flags: <suspected paid promotion / endorsement>

---

## 5. Modular analysis

### 5.1 Impact and audience
<Who is affected, how wide, at what scale. Analytical, prefixed with "Assessment:".>

### 5.2 Controversy and risks
<Core points of controversy, disagreements between sides, potential risks (legal / commercial / trust).>

### 5.3 Comparison and lineage
<Comparison with similar events / products / history, to help the reader place it. n/a if none.>

---

## 6. Information gaps and uncertainties

Honestly list what was unclear, unverified, or in conflict between sources — a roundup of uncertain items, so the reader knows the report's boundaries.

- <gap / uncertainty 1>
- <gap / uncertainty 2>

---

## 7. Source index (with credibility grading)

Grade per the table in `references/platforms.md`. Numbers serve the `[#]` citations in the body.

| # | Source | Type / grade | Link | One-line content |
|---|------|----------|------|-----------|
| 1 | <source name> | First-hand / official | <url> | <> |
| 2 | <source name> | Authoritative media | <url> | <> |
| 3 | <source name> | Community / KOL | <url> | <> |

---


<!-- ============================================================ -->
<!-- Self-check list (run through before writing to disk) -->
<!-- ============================================================ -->
<!-- [ ] Event verification done: really exists confirmed, disambiguation confirmed, debunking status checked (suspected rumors flagged) -->
<!-- [ ] Core facts all point at sources, nothing fabricated; unclear items marked (uncertain) -->
<!-- [ ] Facts (sections 1-4) separated from assessment (section 5, "Assessment:" prefix) -->
<!-- [ ] Multi-platform collection trimmed by event type, with the swept / not-swept channels stated -->
<!-- [ ] Official messaging recorded separately from facts, conflicts listed side by side with credibility marks -->
<!-- [ ] User reactions given as a distribution rather than cherry-picked extremes -->
<!-- [ ] Background is a coherent narrative (5W1H woven into paragraphs), no Who:/What: questionnaire -->
<!-- [ ] Reactions have a position summary + contrast between views (compared against each other), not a source-by-source enumeration; no fact expanded in two sections -->
<!-- [ ] Timeline nodes carry meaning / impact and sources, turning points marked explicitly; the reading explains the logic of events (triggers / phases / what to watch next), not empty summary -->
<!-- [ ] Information gaps and uncertain items rounded up -->
<!-- [ ] Source index carries credibility grading -->
<!-- [ ] Key images collected and embedded (official screenshots / data charts / event photos) with factual captions; no forced images in image-less sections; cover image in place -->
<!-- [ ] One paragraph per line (no mid-sentence folding); three or more parallel points turned into lists -->
<!-- [ ] frontmatter complete -->
<!-- [ ] No disclaimer / special-note tail at the end ("views are for reference only, feedback welcome" etc.); the source boundary is carried by the source index -->

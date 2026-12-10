# blog-template — article skeleton and save format

Read this once before outlining and once before saving. Tone rules match `lucas-paper-blog` (self-questioning rhythm, a light touch of humour, short paragraphs); only the essentials are repeated here. This template focuses on the **beginner narrative line** and the **save format for a multi-source article**.

All specimens below are written in English; when the article itself is written in another language, translate the specimen wording but keep the structure, counts, and rules exactly as specified here.

## 1. Title patterns

Topic keyword + a beginner hook, pick one, do not pile them up:

1. **Explain it in one article**: `Understand X in one article: from the concept to your first working example`
2. **Getting-started promise**: `X for beginners: from zero to running it in five minutes`
3. **Poke the pain point**: `What exactly is X? Why is everyone talking about it`
4. **Complete tutorial**: `A hands-on guide to X: principles + quick start + common pitfalls`
5. **Scattered-material digest**: `All that scattered material about X, strung together in one article`

Section headings (H2) are clean and direct and may be questions ("What problem does X actually solve?"), **without** instructional parentheticals.

## 2. Section skeleton (beginner narrative line)

Choose per topic; 5–8 H2 sections is the sweet spot; "module quick starts" is only for modular topics (see `references/code-and-quickstart.md`).

| Section | Content | Length (characters, excluding code) |
|----|------|------|
| H1 + cover image | Image from fetch_cover.py, no caption | — |
| TL;DR | A 1–2 sentence blockquote: what this is, what the reader walks away with | 60–120 |
| Lead-in | **Hit the pain point within two or three sentences** (docs are scattered / tutorials are stale / you do not know where to start) and introduce the topic immediately; no scene-setting, no repeating what the reader already knows | 100–180 |
| Resource block | A blockquote, one line each: official docs / repository / demo, in `[name](URL)` form | 3–6 items |
| What X is | Concept + one everyday analogy + plain-language explanation at a term's first appearance; no pile of textbook definitions | 300–500 |
| What it is for / why it is worth learning | Real scenarios that hit the target reader's concrete pain points | 250–400 |
| How it works / core mechanism | Explain the idea, not the derivation; pair it with an architecture or flow figure: one image | 400–800 |
| Running it in five minutes | Install → minimal example → success marker | 300–500 + code |
| Quick start per module | Each module: what it does + minimal code + how to verify it runs (+ first pitfall) | 150–300 per module + code |
| Comparison / selection (optional) | Contrast with comparable tools and give the "pick it when..." judgement | 250–400 |
| Common pitfalls and FAQ | As a list, each item: the pitfall + a one-line fix | 300–500 |
| Advanced and expansion (recommended) | Tuning parameters / ecosystem tools / combined usage / limits and boundaries; writing pattern in §5 | 300–600 |
| Closing | No "Summary" label; hand off from the preceding text + point to where to go deeper | 100–200 |
| References | Every core source plus supplementary ones, see §4 | — |

Total 3500–6500 characters (8–12 minutes of reading); each paragraph ≤4–5 lines; use a list rather than a paragraph for three or more parallel items. **Space squeezed out of redundancy goes to substance and expansion, not to more warm-up.**

## 3. frontmatter

```yaml
---
title: blog title (the lively version)
subtitle: optional secondary title
topic: the user's topic, verbatim
slug: kebab-case-slug
category: a single primary category (broad technical area, e.g. AI / backend / frontend / databases / DevTools)
tags: [2-4 general technical tags]
abstract: ≤200-character summary for list previews on the platform
read_minutes: 9
blog_date: YYYY-MM-DD
cover: https://...        # the url returned by fetch_cover.py; must start with http
cover_backup: imgs/cover.jpg
cover_source: Bing daily image · ...   # a textual description of the source goes here
sources:                  # all core sources, identical to the references section
  - title: official docs title
    url: https://...
generator: lucas-tech-writing v1.0.0
generated_at: YYYY-MM-DD HH:mm
---
```

Self-check: `cover` starts with `http`; `sources` has ≥3 entries; `abstract` is ≤200 characters.

## 4. Caption and references format

Captions (mandatory for every image; writing only a path is strictly forbidden):

```markdown
![XX architecture overview](imgs/01-arch.png)

> Figure: the overall architecture of XX; data flows top-down through three modules (source: [official docs · Architecture](URL))
```

References (at the end — the legitimate outlet for a body that carries zero source noise):

```markdown
## References

- [Official docs · Getting Started](https://...) — the main source for the concept definition and install steps
- [Blog · Field notes on X](https://...) — source for module usage examples and the pitfall list
```

Give each entry one line on **what it contributed**, so the reader can go deeper where needed; supplementary references (contributing only isolated facts) come after the core ones.

## 5. Substance density and expansion (run this over every section when done)

Beginner-oriented is not the same as wordy. It is the opposite: what a newcomer lacks is **concrete things to take away**, not surround-sound narration. Space squeezed out of redundancy goes to substance and expansion.

### Anti-redundancy, anti-course-tone

- **No course filler**: "in this section we will learn...", "next, let us take a look at...", "first, congratulations on finishing the install" — never write these, go straight into the content. The ban applies in whatever language the article is written, to that language's equivalents of these phrases
- **No outline recitation**: do not open with "this article is divided into X parts" — the TL;DR and the headings already do the navigating
- **No empty transitions**: sentences like "speaking of which, let us also look at..." carry no information, so delete them; bridge between paragraphs with half a sentence ("So what about the hands-on part?"), not a full courtesy line
- **One piece of information per sentence**: reread each section when done; any sentence whose removal would not hurt comprehension should be deleted — and if removal does not hurt, it should not have been written
- **Replace empty evaluations with facts**: "very powerful / extremely convenient / excellent performance" → "the official benchmark puts it 30% ahead of Y in scenario X (version v2.1, see reference [2])"; no evaluation without a number behind it

### Substance rewrite, side by side

**Bad example (empty words)**: Docker's networking is very powerful; it supports many network modes and can meet the needs of all kinds of scenarios.

**Good example (substance)**: Docker uses bridge mode by default: containers NAT out through the docker0 bridge, and external access needs a `-p 8080:80` port mapping. Containers reach each other by container name (this needs a user-defined network; the default bridge has no DNS). Only cross-host traffic calls for overlay — do not reach for it on a single machine.

### Expansion dimensions (cover at least 2–3)

Once the basics are explained, add one advanced layer in the "advanced and expansion" section or at the end of a related section; pick any dimensions:

- **Tuning**: the key trade-offs around parameters and their defaults ("what production sets X to, and why")
- **Ecosystem**: surrounding tools / plugins / alternative implementations, one line of positioning each
- **Combined usage**: how it connects to the stack the reader already runs ("teams already on K8s add the operator")
- **Boundaries and limits**: what it is bad at and when to switch approach — this saves the reader more time than the list of strengths
- **Paths deeper**: what to read next (source modules / RFCs / the official advanced docs)

Expansion material comes from the "advanced expansion" block of the knowledge map built during research (add the search angles `X best practices` / `X advanced tips` / `X performance tuning`); it is subject to the same anti-pastiche rule and must also be digested into one narrative. Expansion is not padding: every item must be concrete and take-away-able (a parameter name, a tool name, a boundary judgement); a list of keywords is not expansion.

## 6. Tone and format checklist (against lucas-paper-blog; list only)

- Advance by asking and answering ("Why does that happen? Because..."); a light joke here and there, not densely
- At a term's first appearance: "term (plain-language explanation)"; back each mechanism with one everyday analogy
- Bridges between paragraphs: "So...", "Down to practice", "But that is not enough yet"
- Emoji: one semantic emoji per H2, optional on list keywords; none next to numbers or serious caveats
- **One paragraph per line**: paragraphs and list items are written on a single source line, with a blank line between paragraphs, never hard-wrapped mid-sentence
- No closing provenance block (author / version / generation info goes only into the frontmatter `generator`)

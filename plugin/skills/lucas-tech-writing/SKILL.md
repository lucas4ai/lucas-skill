---
name: lucas-tech-writing
description: >-
  Given a technical topic, researches multiple web docs (official docs, blogs, tutorials; at
  least three core sources) and digests those scattered fragments into one
  beginner-readable, complete, self-contained technical blog with images and code, so the
  reader never opens a source doc. Modular topics get a per-module quick start; when sources
  lack code it proactively checks official docs and GitHub and verifies the APIs exist;
  images come from the source docs with a per-image watermark check (use when clean and
  credit it, replace when possible, keep and flag prominently when scarce and necessary,
  never crop or scrub). Anti-pastiche: one narrative line digests all sources; sources appear
  only in the final references. Delivery is substance-first, anti-redundant, anti-course-tone,
  and every topic gets an expansion (tuning, ecosystem, limits) once the basics are covered.
  Use when the user mentions write a tutorial about X, tech writing, topic to blog, turning
  scattered docs into one tutorial, or a post about X.
metadata:
  version: "1.1.2"
  author: lucas
  user-invocable: true
  command_hint: "[technical topic, optionally scoped by version / language / platform]"
allowed-tools: Read Write Bash WebSearch WebFetch
---

# lucas-tech-writing — multi-document research into a finished technical post

**Core idea: digest the fragments scattered across several documents into one complete blog post that a newcomer can understand, act on, and follow with images and code — the reader never has to open a single source document. This is not stitching documents together; it reads like an author who knows the field did the research and then wrote the piece independently.**

Given a technical topic, search multiple web technical documents (official docs / authoritative technical blogs / tutorials, **at least three core sources**) as research material. Each one usually covers a single fragment: one explains the concept but not the practice, one has steps but no rationale, one is missing code or is on an outdated version. This skill digests them one by one into a **knowledge map** (which blocks are covered, which are gaps), fills the gaps, then rewrites everything into a single narrative that follows **the topic's own logic**.

## Path conventions

- **`${SKILL_DIR}`**: the root directory of this skill (the folder containing this `SKILL.md`). When loaded through the symlink discovery layer it resolves to `skills/lucas-tech-writing/`.
- Below, `$IMGFETCH` stands for `${SKILL_DIR}/scripts/fetch_images.py`. **Always invoke it by absolute path**.
- Cover image and orphan-image checks **reuse sibling-skill scripts** (cross-skill reuse is an established convention here):
  - Cover: `python3 skills/lucas-paper-blog/scripts/fetch_cover.py <slug> <YYYYMMDDHHmmss> outputs/lucas-tech-writing/<slug>/` (repo-root-relative path; picking a cover by hand is forbidden)
  - Self-check: `python3 skills/lucas-paper-read/scripts/check_imgs.py outputs/lucas-tech-writing/<slug>/`
- Output lands in `./outputs/lucas-tech-writing/{slug}/` by default (follow the user's path when one is given).

## Division of labour with other skills in the suite

| Scenario | Skill to use |
|------|----------|
| **Technical topic → multi-document research → complete getting-started blog** | **this skill (lucas-tech-writing)** |
| Single paper → accessible explainer blog | `lucas-paper-blog` |
| Existing report / incident report → accessible blog post | `lucas-report-blog` |
| Academic literature search (paper track) | `lucas-paper-search` |
| News / current-event research report | `lucas-news-report` |
| Retrospective on problems this session exposed in the skill | `lucas` |

**Boundary with `lucas-paper-blog`**: both are blog genre with the same tone rules, but the inputs differ — paper-blog takes **a single paper** (parse output / close-reading notes / paper URL), while this skill takes **a topic** and must search multiple sources itself before digesting and integrating them.

---

## Trigger conditions

- Explicit mentions: write a blog post / tutorial / getting-started article about X, research X and write it up, turn these scattered notes into a complete tutorial, help me write an intro to X, turn this topic into a post, organize this into one complete piece
- English: tech writing, topic to blog, write a blog/tutorial about X, research and write an article on X
- Slash commands: `/lucas-tech-writing`, `/tech-writing`
- A technical topic is given (framework / tool / protocol / concept / field) and the expected output is **an article**

**Do not trigger**:
- Single-paper explanation / popular science (→ `lucas-paper-blog`)
- An existing report that needs converting into a blog post (→ `lucas-report-blog`)
- The background and trajectory of a news event (→ `lucas-news-report`)
- Literature search without writing (→ `lucas-paper-search`)

---

## Inputs (infer automatically — never ask for confirmation)

Derive from `$ARGUMENTS` and start on the first turn:

- **Topic**: a technology / framework / library / protocol / concept / field. Any scope the user gives (version, language, platform, scenario) is preserved verbatim, and both the search and the writing stay inside it
- **Level**: beginner-oriented by default (see Core principles); raise the assumed reader level only when the user explicitly says "advanced" / "for experienced practitioners"
- **Language**: write in Chinese by default; search in both Chinese and English (English primary sources are usually more complete)

**The only permitted pause**: if core sources are still <3 after two rounds of multi-angle follow-up search → stop and report honestly (what was found, whether the topic is too narrow / too new / ambiguous), and continue only after confirming with the user. **Never pad the list with irrelevant documents.**

---

## Main flow

```
parse-topic → search-docs → digest → fill-gaps → outline-and-write → images → save-and-check → deliver
```

1. **Parse the topic**: infer the topic and any scope from `$ARGUMENTS`
2. **Multi-source search** (→ `references/research-workflow.md`): WebSearch from multiple angles (what it is / how to get started / how it works / comparisons / pitfalls / advanced tuning, in Chinese and English), and shortlist **at least three core sources** (official docs first)
3. **Digest document by document** (→ `references/research-workflow.md`): read each one in full, fill the knowledge map (coverage of concept / mechanism / install / minimal example / module usage / comparison / pitfalls / advanced expansion) plus freshness notes, code gaps, and an image candidate list (the knowledge map is built in-session; **no intermediate files on disk**)
4. **Fill the gaps** (→ `references/code-and-quickstart.md`): close knowledge gaps from official docs / the GitHub repository; **missing code must be filled in**, and any code you add must have its APIs verified by fetching that they really exist and run
5. **Outline and write**: `Read` `assets/blog-template.md`, outline along the beginner narrative line before writing; the anti-pastiche rules are in `references/anti-patchwork.md` — one narrative line digests every source, with no source traces in the body
6. **Image handling** (→ `references/image-workflow.md`): image candidate list → `python3 "$IMGFETCH" --manifest ... --output-dir ...` to download → `Read` each image (content match + **watermark grading**) → embed where the narrative needs them; run fetch_cover.py for the cover
7. **Save and self-check**: write to `./outputs/lucas-tech-writing/{slug}/{YYYYMMDDHHmmss}_{slug}.md`; run check_imgs.py for orphan images; check the frontmatter (`cover` starts with http, `sources` lists every core source)
8. **Deliver**: path + title + one or two lines of highlights (how many documents were digested, how many images, how watermarks were handled); **do not re-paste the full text inline**; append the follow-up handoff (see §Follow-up handoff)

---

## Core principles

- **Beginner-readable**: assume the reader has just met the topic — explain each term in plain language the first time it appears, give the why before the how, back each mechanism with an everyday analogy, and move step by step instead of piling on jargon; after reading, the reader should have a complete picture and be able to run it
- **Substance density**: every paragraph must carry information — commands, parameters, numbers, versions, conclusions. Cut course tone ("in this section we will learn…"), courtesy filler, and repeated explanations; replace empty evaluations with concrete facts ("very fast" → "the official benchmark puts it 30% ahead of Y in scenario X")
- **Expansion required**: once the basics are explained, always add one advanced layer — tuning parameters, ecosystem tools, combined usage, boundaries and limitations — so the article does not stop at the beginner level; the expansion must be just as concrete and take-away-able, not a list of keywords (see `assets/blog-template.md` §5 for the writing pattern)
- **Complete and self-contained**: the reader must be able to understand the topic fully without opening any source document; gaps in the sources (an unexplained mechanism, missing code, outdated steps) must be filled rather than inherited
- **Anti-pastiche**: organize sections by the topic's own logic, never by source; digest every fact into one consistent voice, and keep traces like "according to the official docs" or "one blog says" out of the body; sources appear only in the closing references and image credits
- **Modular topics get a quick start**: when the topic is a multi-module framework / library, the article must include "run the minimal example in 5 minutes + one quick start per core module (what it does + minimal code + how to verify it runs)"
- **Real code**: runnable, APIs verified, dependencies and versions stated; inventing APIs or faking it with pseudocode is forbidden; anything you cannot verify does not go in
- **Watermark grading**: no visible watermark → use it as is + credit it in the caption; watermark present and a replacement exists → drop it and swap the image; watermark present but the image is scarce and necessary → keep it as is + label the source prominently; **never crop, scrub, or cover a watermark**; stock-photo watermarks are never used
- **Never fabricate**: facts stay faithful to the sources, conflicts are resolved by version / scenario, and anything unresolved is marked uncertain; errors are reported honestly
- **Genre conventions**: TL;DR, resource block, self-questioning rhythm, paragraphs ≤4–5 lines, one paragraph per line (no hard wrapping) — same tone as `lucas-paper-blog`, details in `assets/blog-template.md`

---

## Output and location

```
outputs/lucas-tech-writing/{slug}/
  ├── {YYYYMMDDHHmmss}_{slug}.md   # the blog post
  └── imgs/                         # images taken from the source docs + cover backup
```

- **slug**: kebab-case version of the topic (e.g. `mcp-quickstart`, `vector-db-intro`)
- **frontmatter**: `title` / `topic` / `slug` / `category` / `tags` / `abstract` / `read_minutes` / `blog_date` / `cover` / `cover_backup` / `cover_source` / `sources` / `generator` / `generated_at` — full field list and article skeleton in `assets/blog-template.md`
- **No closing provenance block and no disclaimer / special-note tail** (the provenance block has been retired repo-wide; the disclaimer tail follows the CLAUDE.md rule of delivering to professional standards — do not write closers like "for reference only" or "feedback welcome"); the references section is article content and stays

---

## Follow-up handoff

After the blog is saved, append one line with the most relevant next step:

- **`/lucas`**: retrospective on this writing run (search quality, knowledge-map completeness, anti-pastiche and beginner-readability, watermark handling)
- **`/lucas-paper-search`**: when the topic has an academic side worth digging into (mechanisms / paper track), continue with literature search
- If a fact in this blog needs checking against the original, the references section already lists every document URL for direct lookup

> Phrasing example: after the path and highlights, add "run `/lucas` to review this run, or `/lucas-paper-search` to dig into the academic side".

---

## Reference file index

| File | When to Read |
|------|-----------|
| `references/research-workflow.md` | Before searching: multi-angle search, source grading, per-document digestion and how to fill the knowledge map |
| `references/code-and-quickstart.md` | Before writing: where to fill code gaps, API verification, the runnable bar, how to write the quick-start modules |
| `references/image-workflow.md` | When handling images: candidate list, download, per-image inspection, watermark grading, credit format |
| `references/anti-patchwork.md` | Before drafting and when reading through for self-check: narrative organization, source digestion, conflict resolution — with good and bad examples |
| `assets/blog-template.md` | When outlining and saving: title patterns, section skeleton, frontmatter, substance and expansion patterns, caption and reference formats |
| `scripts/fetch_images.py` | **Must run** when downloading source-doc images: format sniffing, size validation, hash de-duplication |

---

## Version management

**Current version**: see the frontmatter `version` and the newest entry in `CHANGELOG.md`.

Every change to this skill **must**:
1. Bump `version` in the `SKILL.md` frontmatter
2. Add an entry to `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. Tell the user the version number and the key changes
4. Run `./scripts/link-project.sh` to sync the discovery layer whenever this skill's source directory has additions, deletions, or renames

Versioning rules: MAJOR (breaking changes to flow / output conventions) / MINOR (new reference, new script capability, new principle) / PATCH (wording, typos).

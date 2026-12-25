---
name: lucas-paper-blog
description: >-
  Turns one academic paper into a lay developer/tech-community blog post: plain-English, progressive, pain-point-resonant, with self-Q&A and light humor, 8-12 minute read, lively title (paper keyword/acronym + developer hook). Three input modes: lucas-pdf-parse result (default), lucas-paper-read notes, or a direct paper address (arXiv ID/URL/PDF/text). Never fabricates content the paper does not state; formulas are explained, not derived. Use when the user mentions paper to blog, explain this paper, paper explainer, turn this paper into a blog post.
metadata:
  version: "1.8.0"
  author: lucas
  user-invocable: true
  command_hint: "[parse result / reading notes / paper address / arXiv ID / URL / PDF / pasted text]"
allowed-tools: Read Write Bash WebFetch
---

# lucas-paper-blog — Turn a paper into a blog post

**Core idea: "translate" one paper into a blog post that developers and technical practitioners want to open, can understand, and finish thinking "this is relevant to my field" — not an abridged paper, but a story that hits an industry pain point, with some self-Q&A and light humor.**

Given a paper's `lucas-pdf-parse` result (default), a `lucas-paper-read` reading note, or the paper address itself, follow the narrative line "problem → approach → results → what this means for you", close the distance with **domain pain points** and **tech-community resonance**, then let **self-Q&A and light humor** make it read like someone talking with the reader (everyday analogies are used only to explain concrete technical concepts). Produce an 8-12 minute read with a lively title, short paragraphs, and plain language that still keeps the key points. Stand on the **dissemination side**: the goal is for readers to open it, finish it, remember one takeaway and feel "this solves my problem" — not to reproduce the paper or to run an academic assessment.

## Division of labor with the other skills in this system

| Scenario | Skill |
|----------|-------|
| Search for papers | `lucas-paper-search` |
| Parse a PDF into structured Markdown (faithful text + image extraction) | `lucas-pdf-parse` |
| Close reading / critical reading notes (for yourself) | `lucas-paper-read` |
| **Turn a paper into a lay explainer blog post (for peers)** | **this skill (lucas-paper-blog)** |
| Polish a paper (existing academic draft) | `lucas-paper-polish` |
| Build a conference poster from reading notes | `lucas-paper-poster` |

**Where it sits in the main chain**: this skill consumes the `lucas-pdf-parse` result (default), the `lucas-paper-read` notes, or reads the paper address directly. parse restores the original text, read gets you through it, blog tells it well — pick whichever input you have.

---

## Trigger conditions

- Explicit mention: write a blog post explaining this paper, paper explainer, explain this paper in plain language, blog-ify the analysis, tech-community write-up of a paper, tell peers about this paper, turn this paper into a story, walk me through this paper
- English: paper to blog, explain this paper, paper explainer, write a blog post about this paper, make this paper accessible
- Slash command: `/lucas-paper-blog`, `/paper-blog`
- A parse result / reading note / paper address / arXiv ID / URL is provided and a lay explainer is wanted

**Do not trigger**:
- Structured close-reading notes for yourself (→ `lucas-paper-read`)
- An existing academic draft that needs polishing (→ `lucas-paper-polish`)
- A conference poster (→ `lucas-paper-poster`)
- Only parsing a PDF into Markdown (→ `lucas-pdf-parse`)
- Only searching for related papers (→ `lucas-paper-search`)

---

## Input

Blogging accepts three input sources, recognized automatically from `$ARGUMENTS` and the context:

- **`lucas-pdf-parse` result (default)**: `outputs/lucas-pdf-parse/{slug}/parsed/*.md` plus the `images/` directory next to it. Faithful Markdown restored from the layout (two-column reflow, tables transcribed, formulas preserved, figures already extracted locally) — the preferred source for the blog's factual layer: methods, formulas, figures, result numbers are all there verbatim. Reuse figures from `parsed/images/`
- **`lucas-paper-read` notes**: `outputs/lucas-paper-read/{slug}/*.md` plus `imgs/`. Research question, contributions, method points, key results and caveats are already distilled, saving a re-read; but **the blog's factual layer follows the paper itself** (notes contain the reader's subjective assessment) — the notes' critical points may feed the caveat section. Reuse figures from `imgs/`
- **Paper address (arXiv ID / URL / PDF path / pasted text)**: given a paper link directly, the skill uses `WebFetch` to fetch the full text (prefer `arxiv.org/html/<id>` for arXiv; if there is no HTML version, download the PDF and read it in chunks with `Read`) and then writes the blog. Take this route when no parse/read output exists; for complex layouts (dense two-column text / formulas / tables) running `/lucas-pdf-parse` first is more accurate, but handing over an address works fine — it is a first-class input alongside parse/read

**Default**: when nothing is specified, treat it as a parse result. **Ask only once**: if no source can be found at all, ask one question about where it is and then continue (this is the only allowed follow-up question).

---

## Main flow

```
locate-source → read-or-reuse → outline-blog → write-blog → polish-tone → save
```

1. **Locate the source**: parse `$ARGUMENTS` — by default it is a parse result; if it is clearly a read note, reuse the note; if it is a paper address (arXiv/URL/PDF/text), read the full text with `WebFetch` or `Read`
2. **Read / reuse**: pull six things out of the source — the research question (domain pain point), core contribution, method points (approach and purpose only), key results (1-3 brightest numbers), main caveats, usable figures. **Build a figure inventory**: for each figure note "content → which section it belongs to"; copy figures from parse/read straight into `{slug}/imgs/`
3. **Draft the skeleton**: `Read` `assets/blog-template.md` and plan the sections against the blog structure template; pick a lively title from the template's **title paradigms** (paper keyword/acronym + developer-facing hook)
4. **Write the blog**: fill in section by section per the template, following the "Core rules" below — plain language, progressive structure, industry resonance, interactive tone, length, paragraph control
5. **Polish the tone**: read it end to end — strip academic register, add self-Q&A and light humor (as seasoning, not densely), split long paragraphs, check titles and subheadings are clean, confirm no paragraph runs past 4-5 lines
6. **Save**: write to `./outputs/lucas-paper-blog/{slug}/{YYYYMMDDHHmmss}_{slug}.md`, figures into `{slug}/imgs/`; include YAML frontmatter (see the template); no source-attribution block at the end (abolished repo-wide). After saving, run `python3 skills/lucas-paper-read/scripts/check_imgs.py outputs/lucas-paper-blog/{slug}/` to self-check for orphan images
7. **Deliver**: path + title + one-line positioning; add follow-up suggestions (see §Next steps); **do not re-print the whole blog inline** — it is already on disk, and pasting it again is redundant noise

---

## Core rules

### Plain language: "translate" the paper into human speech (but keep the technical terms so readers learn them)

Plain language does not mean "replace every term with everyday words" — **keep the technical terms**, so readers both understand the paper and pick up a few domain terms; just attach one plain-language clause the first time each appears:

- **Keep the term + attach plain language**: on first appearance use the pattern "term (plain-language explanation)", e.g. "GRPO (Group Relative Policy Optimization, a reinforcement learning algorithm)", "TEDS (table-reconstruction accuracy, the closer to 100 the better)"; the explanation must say what it is and how to read the number
- **Evaluation metrics need a reading direction**: every quoted number comes with what quantity it is and whether higher or lower is better — do not leave readers facing a string of unfamiliar acronyms with no way to judge
- **Formulas: explain the purpose, not the derivation**: write "this formula's job is to compute an importance score for every word", not the derivation steps; give at most one core formula from the paper, and explain only in words what it does
- **Never fabricate**: do not add what the paper does not say; analogies may be creative, but paper facts (numbers, methods, conclusions) must stay faithful to the original; mark anything unclear as `(uncertain)`

### Progressive: why → how → what

- First explain **why the problem matters** (the reader's pain / scenario), then **how the authors thought about it** (the idea, not implementation details), and finally **how well it works** (one comparison the reader will remember)
- Pair a complex mechanism with **one everyday analogy**: e.g. treat "long-document extraction truncation" as "asking you to copy an entire phone book in one sitting — your hand gives out halfway and you improvise the second half from memory"
- **Go step by step**: state each concept in one sentence first, then expand; do not open with a pile of terminology

### Industry resonance: hit developers' domain pain points

Readers are **developers and technical practitioners** — they clicked in to judge "is this relevant to my work, does it solve my problem". The resonance line is **domain pain points and tech-community consensus**, not everyday life:

- **Open the intro with a domain pain point or a recent tech-community event**: pick something the target reader is probably wrestling with or just went through ("anyone building RAG has been burned by a PDF table parser losing data", "the model that just shipped flopped on long documents"), stage the paper's problem as their own experience, then bring in the paper
- **Tie in recent tech news / product launches / framework updates**: if the paper's topic connects to a current hot spot (a model release, a benchmark being topped, a trend), you may `WebFetch` one item as the opening hook, but use it only as a resonance lead-in, **never to alter paper facts**
- **Everyday analogies are only for explaining concrete technical concepts** (attention as "highlighting the important lines", long-document truncation as "copying a phone book until your hand cramps"), **never the resonance line itself** — developers want "this is exactly my problem", not "what a clever metaphor"
- Pain points must be **specific to a direction / stack / scenario** ("people building RAG", "anyone who has tuned an agent", "anyone who has stepped in a document-parsing pothole"); the more specific, the better it filters for the target reader

### Tone: self-Q&A is fine, light humor is fine

A blog is not a paper, and a bit of "someone is talking to you" tone is allowed and welcome — it is the key warmth that separates a lay blog post from a paper abstract:

- **Advance with self-Q&A**: use questions like "Why does this happen? Because ..." and "So what do we do?" to carry the reader into the next point; far more gripping than flat narration, especially when presenting a counterintuitive finding or a turn
- **Light humor closes the distance**: drop one line of humor at the ice-breaker, the transition between sections, or when naming a counterintuitive result ("yes, that pothole you are thinking of", "sounds absurd, but that is what the numbers say"), giving readers a moment of recognition
- **A self-interacting opener**: you may pull readers in with a question or a half-joking complaint before getting to the point — "let me start with a question that may hit close to home ..." works far better than "this paper proposes ..."
- **Boundaries**: humor serves understanding — not slick, never overshadowing facts; keep caveats, numbers and method mechanics clear and restrained, do not crack jokes in serious places; keep the humor density low across the whole piece, seasoning only, too much turns cloying

### Point of view: have your own thinking, don't just be a repeater

The other thing that separates a blog from a paper abstract is that **the author is present** — readers want "how does someone who knows the field read this paper", not a paraphrase of the abstract:

- **Offer interpretation and judgment**: at key results, give your own reading ("the number most worth caring about here is ...", "I tend to read it as ..."), rather than only restating "the paper reports X"
- **Gentle doubt and conjecture**: you may raise doubts ("I have a suspicion here", "one possible explanation is"), but mark them as your conjecture and not the paper's conclusion; keep the safe ones in the caveat section
- **Step outside for an aside now and then**: occasionally step out of the paper's frame with one line ("seen from another angle, this also suggests ..."), helping readers see what the paper does not spell out
- **Boundaries**: your own thinking is fact-based interpretation and judgment, not invented data; never add numbers, citations or conclusions the paper does not have; label conjectures as conjectures

### Length and rhythm: 8-12 minutes, short paragraphs

- **Length**: an 8-12 minute read; Chinese runs at roughly 400-550 characters per minute → **target 3500-6500 characters** (including headings and blank lines); prefer tight over padded
- **Each paragraph ≤ 4-5 lines**: split long paragraphs into short ones or lists; readers are often on a phone, and big blocks of text get skipped
- **Use subheadings and lists generously**: lower the visual pressure, but keep the narrative continuous — don't shatter it into fragments

### Structure: list parallel points, keep paragraphs connected

Parallel content should be scannable and the whole piece should read smoothly; do two things structurally:

- **Put parallel points in markdown lists, not one paragraph**: anything enumerated as "first / second", "one is / another is", "first, next, finally", or a semicolon-style run-on of parallel items must be split into a bulleted list, one line each; only two closely connected parallel items may stay in a paragraph — three or more must become a list
- **Do not leave lists stranded**: the sentence before a list must introduce it ("three things I'd watch", "a few places worth a question mark"), and after a list there must be a sentence that closes it or transitions to the next paragraph; do not wedge a list abruptly between paragraphs
- **Connect paragraph to paragraph**: each paragraph should pick up the previous one's tail ("so ...", "in other words", "but that is not enough", "down to practice", "further out"), so the whole piece reads as one line rather than scattered dots
- **Put a one-sentence summary at the top as the TL;DR**: after the mood image and before the intro, use a blockquote for the core conclusion (which method solves which problem, useful to whom), so readers can grab the point at a glance and decide whether to keep reading; do not repeat it at the end

Better to split several mechanisms / reasons / conditions into a list than to compress them into "five points stuffed into one paragraph" — readers skim the latter, and it looks scattered.

### Title: lively + paper keyword + developer-facing hook

- **Use the paper's most recognizable keyword** — an acronym, abbreviation or core concept (e.g. ExtractBench, Mamba, CRISPR-Kids); **do not cram in the full verbose title** — the full title belongs in the frontmatter `paper` field and in a natural mention in the body
- **Add one developer-facing hook**: a question that hits a domain pain point / a numeric contrast / a technical benefit — pick exactly one, do not stack them; the hook should make people feel "this might concern me"
- **Subheadings (H2) stay clean and direct**: use plain questions like "What is its approach?" and "How well does it actually work?", **without instructional parentheticals such as "(skip the details)" or "(short caveat section)"** — those are writing hints in the template, not finished headings
- Paradigms and examples are in the "Title paradigms" section of `assets/blog-template.md` — **read it before writing a title**

### Images and visuals: one external mood image + embed the paper's own figures as needed

The two kinds of image split the work; "one" constrains only the external mood image, not the paper's figures:

- **Exactly one external mood image (at the top)**: **run `scripts/fetch_cover.py` to get it** (manual picking is forbidden — it keeps returning the same image), place it right after the H1 at the very start of the body, **with no caption below**. The script merges the Bing daily-image pool (~15 images) with the full picsum.photos pool (~300 images) into candidates, uses a persistent registry file (`~/.cache/lucas-skill/lucas-paper-blog/used_covers.json`, user-level, across projects and sessions) to record used images, and **only ever picks from unused ones** — the registry is cleared and the cycle restarts only after both pools are exhausted, guaranteeing long-term no-repeat across articles; offline, it degrades to a picsum direct link with a unique seed. Use the external URL the script returns directly in the body; the script also downloads a backup to `imgs/cover.jpg`. This is the only external image in the whole piece; do not sprinkle others
- **Embed the paper's own figures as needed (no count limit)**: result figures, architecture diagrams, pipeline diagrams — any paper figure carrying facts — get copied into `imgs/` and embedded in the body, **each with one plain-language caption** (saying what the figure shows and what the reader should look at); **never just write the text path** — this is the factual layer, a different matter from the mood image, so do not delete them because of "one image"
- **Cover-fetch script usage (must run)**:
  ```bash
  python3 skills/lucas-paper-blog/scripts/fetch_cover.py <slug> <YYYYMMDDHHmmss> outputs/lucas-paper-blog/<slug>/
  ```
  Outputs JSON `{"url": "...", "backup": "imgs/cover.jpg", "source": "..."}` → `url` goes into the body as `![mood image](url)` and into frontmatter `cover` (must start with http); `backup` → frontmatter `cover_backup`; `source` → frontmatter `cover_source`
- **Emoji as light accents, not piles**: give each resource-block line a platform emoji (📄 paper / 💻 code / 🧩 model / 📊 dataset / 🎮 demo); the body may take some too — one semantic emoji per H2 subheading (e.g. 🎯🛠️📈🤔🧊💡), relevant emoji on list keywords (e.g. 🎓 learn, 🔁 iterate, 📋 table, ➗ formula); constraints: none on numbers / benchmark results / caveats, no duplicate semantics, not on every sentence

### Project resource block: hand out the links up front so people can try it

Developers click in often asking "can I try this" — don't make them scroll to the end for a link:

- **Put a resource-link block after the intro and before the first body section**: paper (arXiv/PDF), code repo, dataset, project page/demo, in a blockquote, **one line each**, as **markdown links `[display text](URL)`**; display text uses the platform/resource name (e.g. `GitHub · org/repo`, `arXiv <id>`, `HuggingFace · <name>`) — do not cram them onto one line, do not paste long bare URLs
- **The paper line must state the full original paper title** (plus `arXiv <id>` / link), so readers can search the original paper later: e.g. `- 📄 Paper: [arXiv <id>](<url>) — <full original paper title>`. The title must match frontmatter `paper` verbatim; do not shorten it or replace it with the blog title
- Collect links from the paper's frontmatter / abstract / footnotes / appendix; **if it isn't there, don't invent it and don't leave a "to be added" placeholder** — list however many exist
- Lead with a blog-voiced prompt ("want to try it yourself?", "resources are here") — a better fit than a dry "Related links"

---

## Output and storage

- **Directory layout** (one folder per paper, images under its `imgs/`):
  ```
  outputs/lucas-paper-blog/{slug}/
    ├── {YYYYMMDDHHmmss}_{slug}.md   # the blog post
    └── imgs/                         # figures reused from parse/read or saved from the paper
  ```
- **slug**: taken from the paper title or the arXiv ID (kebab-case); if it builds on parse/read output, use the same slug as upstream so the pair can be compared
- **frontmatter**: `title` (blog title, lively version, keyword-driven rather than the full name) / `subtitle` (optional) / `paper` (full original paper title) / `authors` / `arxiv` / `blog_date` / `read_minutes` / `slug` / `category` (single primary category) / `tags` (2-4 generalized technical tags) / `abstract` (post abstract ≤200 characters) / `cover` (external mood-image URL) / `cover_backup` (local backup path) / `cover_source` (optional, source description) — see the template
- **`category` and `tags` use generalized technical labels, never paper-specific narrow tags** (e.g. ExtractBench or a model codename belongs only in the title and body, not in tags):
  - **`category` (single choice, broad technical area)**: Artificial Intelligence / LLM / Machine Learning / Deep Learning / NLP / Computer Vision / Multimodal / Reinforcement Learning / RAG / Agent / Intelligent Documents / Knowledge Graph
  - **`tags` (2-4 choices, generalized)**: LLM / AIGC / Artificial Intelligence / Machine Learning / Deep Learning / NLP / Computer Vision / Multimodal / Reinforcement Learning / RAG / Agent / Intelligent Documents / LLM Applications / AI Evaluation
- **`cover` must be an image direct link starting with http(s)://** — a remote image address that actually loads in the body; ❌ never fill in a text description such as `Bing daily image · <copyright>` (text source descriptions go in `cover_source`); self-check before saving that `cover` starts with `http`, otherwise it is non-compliant
- **`abstract` is the frontmatter post abstract** (≤200 characters): used for platform description / SEO / list preview, summarizing "what the paper is about, the core contribution, what it means for readers"; it complements the body TL;DR (one-sentence hook) — abstract is a full paragraph, the TL;DR is one sentence
- **No source-attribution block at the end**: the body **must not** end with any repo/skill-internal information (the three lines of author/version/source) — the end-of-document attribution block is abolished repo-wide; output stays self-contained and directly publishable
- **No disclaimer or special note at the end**: follow CLAUDE.md — do not write tails such as "(data and conclusions all come from the original paper; the interpretation is the author's opinion, discussion welcome)" or "for reference only"; the boundary between fact and interpretation lives in the prose (e.g. "the paper doesn't say; my read is ..."), and the ending closes cleanly like a professional piece
- **No hard line breaks inside paragraphs**: follow CLAUDE.md — body paragraphs and list items go on one line in the source, separated by blank lines; do not wrap at column width mid-sentence

---

## Next steps

After the blog is saved — ordered by how often they are wanted:

- **`/lucas-paper-poster`**: the blog + `imgs/` can be turned into a conference-size poster pptx (one-image dissemination)
- **`/lucas-paper-read`**: when this skill wrote the blog straight from the parse result or paper address, you can add a reading note afterwards as a personal archive and critical assessment — the blog is for others, the note is for yourself
- **`/lucas`**: review what the skill exposed during this blogging run (degree of plain language, length control, whether industry resonance and interactive tone landed)

> Wording example: after giving the blog path + title, add one line — "for a one-image conference poster, use `/lucas-paper-poster`; for your own critical reading note, use `/lucas-paper-read`".

---

## Reference file index

| File | When to Read / Run |
|------|-----------|
| `assets/blog-template.md` | Must read before saving: blog structure skeleton + 5 title paradigms + frontmatter + per-section length guidance |
| `scripts/fetch_cover.py` | **Must run** when getting the cover image (manual picking forbidden): picks an **unused** image from the merged Bing + picsum pool (registry-based dedup, no repeats across articles) |

---

## Versioning

**Current version**: see frontmatter `version` and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**:
1. Bump `version` in `SKILL.md` frontmatter
2. Write to `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. Tell the user the version number and the key changes
4. If skill directories were added/removed/renamed, run `./scripts/link-project.sh` to sync the discovery layer

Version rules: MAJOR (process/output-spec breaking) / MINOR (new section, new paradigm, new reference) / PATCH (wording, typo).

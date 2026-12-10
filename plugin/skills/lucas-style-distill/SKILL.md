---
name: lucas-style-distill
description: >-
  Extracts the writing-style DNA from one article (or several by the same author): decomposes
  "who does this text sound like" into six dimensions — voice & persona, syntactic fingerprints,
  lexical tics, rhetoric & imagery, rhythm & structure, stance & argumentation — every judgment
  backed by source-text evidence, producing a reusable style profile (signature list, transferable
  Do/Don'ts, counter-examples). Two built-in templates: general articles and academic/technical
  writing; supports single-article profiles and multi-article merged author DNA. Never invents
  style features the source lacks. Use when the user mentions writing style analysis, extract
  the voice, author voice, style DNA, capture this author's style.
license: CC-BY-NC-SA-4.0
metadata:
  version: "1.0.2"
  author: lucas
  user-invocable: true
  command_hint: "[article file path / pasted text / multiple article paths]"
allowed-tools: Read Write Edit Glob
---

# lucas-style-distill — Writing Style Extraction

**Core idea: extracting style turns "who does this text sound like" into a reusable, engineered profile — every judgment points back to the source text. This is not literary appreciation.**

Given one article (or several by the same author), pull its writing style out along six dimensions and produce a "style DNA" with source-text evidence: what the voice and persona, syntax, diction, rhetoric and imagery, rhythm and structure, and argumentative stance look like; which signature habits exist; and what to follow or avoid to write in this style. The output is built for **reuse** — an agent or a human holding the profile can judge "does this sound like them, and how to get closer", rather than reading a piece of impressionistic appreciation.

This skill extracts only **how it is said (style)**; it never judges whether **what is said (content)** is right. The two are orthogonal: the same article can be style-extracted first, then close-read for content.

## Division of labor with other skills in the workspace

| Scenario | Skill to use |
|------|------|
| Search for papers | `lucas-paper-search` |
| Parse PDF / images / DOCX into Markdown | `lucas-pdf-parse` |
| Close-read a paper's content / methods / contributions ("what is said") | `lucas-paper-read` |
| **Extract the style DNA of an article / an author ("how it is said")** | **this skill (lucas-style-distill)** |
| Polish an existing draft (preserve the author's own voice) | `lucas-paper-polish` |
| Rewrite a paper as an accessible blog post (fixed popular-science tone) | `lucas-paper-blog` |
| Retro on problems skills exposed in this session | `lucas` |

> This skill is orthogonal to `lucas-paper-read`: read handles "what is said", this skill handles "how it is said". The boundary with `lucas-paper-polish`: polish improves **your own** writing and **preserves your voice**; this skill **extracts someone else's** style for you to reference — it never rewrites your words for you.

---

## Trigger conditions

- Explicit mentions: writing style analysis, analyze the author's style, style profile, style DNA, capture this author's style, distill the craft, extract the style before imitating someone, who wrote this passage
- English: writing style analysis, extract the voice, author voice, what's this writer's style, distill the writing style of this article
- Slash command: `/lucas-style-distill`
- The user provides one or several articles and wants to figure out "how does this person write"

**Do not trigger**:
- Wanting to digest content / methods / contributions → `lucas-paper-read` (this skill does not evaluate content)
- Wanting to polish their own draft → `lucas-paper-polish`
- Wanting to turn a paper into a blog post → `lucas-paper-blog`
- Wanting to **imitate a style directly** → this skill only **extracts** the style profile; it does not write for you or edit your text. Draft the imitation yourself from the profile's Do/Don'ts, and polish separately if needed

---

## Input

Parse automatically from `$ARGUMENTS` and context:

- **File paths**: `./essay.md`, `./intro.tex`, `./column.txt` — read with `Read`; Markdown / LaTeX / plain text all work
- **Pasted text**: the user pastes the article into the conversation — process it directly
- **Single vs multiple**: one file / one block of text → single-article style profile; multiple files / multiple blocks by the same author → merged **author DNA** (merge method in `references/multi-article-merge.md`)
- **Genre auto-decision**: general vs academic/technical (criteria below; an explicit statement from the user wins). **Ask at most once** — if the article's location cannot be found at all, ask where it is and then continue (this is the only allowed follow-up question)

---

## Main workflow

```
locate → read-sample → genre-decide → profile → evidence-check → save
```

1. **Locate sources**: `Read` the article(s) (with multiple articles, read all of them)
2. **Sampled reading**: for very long pieces there is no need to read every word — sample representative passages (opening / middle / ending + wherever the style visibly shifts), making sure the sampling covers the whole text rather than only the opening; read short pieces in full
3. **Genre decision**: decide general vs academic/technical (see "Genre decision" below), which determines the template
4. **Extract the profile**: `Read` `references/style-dimensions.md`, extract dimension by dimension across the 6 dimensions, **each judgment immediately followed by one line of source-text evidence**; with multiple articles, also `Read` `references/multi-article-merge.md` for merging and confidence labeling
5. **Evidence self-check**: go through every judgment — does it have source evidence, is anything invented, is the genre weighting right, is the transferable list made of concrete actions
6. **Save**: write to the output directory following the matching template (`assets/general-template.md` or `assets/academic-template.md`), with frontmatter prepended

---

## Core principles

### Every judgment carries source-text evidence (no invention)

Any claim like "clipped sentences", "fond of metaphors", "restrained tone" must be immediately followed by a quoted source sentence as evidence. **Never write a style judgment that has no source support.** This is the skill's highest principle — the most damaging failure mode of style extraction is a pile of unverifiable adjectives ("vivid language", "full of tension") that leave the reader still unable to tell how the person actually writes. In a good profile, the reader can point to every single item in the source text.

Form: each judgment uses a "feature + evidence" pair — one sentence naming the feature, then one quoted source sentence. Example:

> **Sentences are predominantly short and clipped**: runs of short sentences cut by periods, with the stress landing at the end of each.
> Evidence: "He said nothing. Put the cup down. Turned and left." (first three sentences, three to four words each)

### Separate one-off style from stable DNA (multiple articles)

When merging multiple articles, only features that recur across articles are the author's stable DNA; features seen in a single article are more likely that piece's one-off style. **Label the former "recurs across N articles / high confidence", the latter "seen only in <Article> / low confidence"** — never mix the two. See `references/multi-article-merge.md`.

### The profile must be transferable and executable

Write Do / Don'ts as **concrete actions**, not unfollowable platitudes.

- ❌ "vivid language", "rich in rhythm", "full of power"
- ✅ "end every paragraph with a short verdict of ten words or fewer", "use 'in other words' / 'that is to say' as the paragraph-to-paragraph connective", "draw analogies only from cooking and sports"

The test: given a Do/Don't, can a person follow it? If not — rewrite it until they can.

### Give counter-examples

Write down what does **not** belong to this style, so the profile cannot be misused or applied to unsuitable occasions. Counter-examples must also be concrete ("why this passage doesn't sound like them — because ..."), ideally with a line like "if you see X, it has drifted".

### Style ≠ content

Extract only "how it is said"; never judge whether "what is said" is right or whether the argument holds. Content quality is `lucas-paper-read`'s job — this skill does not cross that line.

---

## Genre decision: general vs academic/technical

**Academic/technical signals** (any hit tilts toward academic/technical): IMRaD or Abstract / References / formulas / "et al." / experiment-and-results sections / dense passive voice / high terminological-stability requirements / claims paired with hedging ("suggest / may / consistent with").

**General signals**: column, popular science, essay, commentary, narrative — none of the structures above, with persona and rhetoric more exposed.

**The two templates weight things differently** — the 6 dimensions are shared, but academic/technical cares more about **tense and voice, terminology and citation discipline, claim calibration, how formulas and data are embedded in prose, paragraph topic-sentence habits**; general cares more about **voice and persona, rhetoric and imagery, rhythm, pet phrases, humor density**. Per-dimension detection signals and the academic/technical variant emphasis are in `references/style-dimensions.md`.

Write the decision into the frontmatter field `genre` (`general` or `academic`), and choose the template accordingly. When ambiguous (e.g., an academic column written with narrative strokes), classify by the **dominant style** and flag the blended ingredients in the profile.

---

## Output and storage

- **Directory layout** (one folder per subject):
  ```
  outputs/lucas-style-distill/{slug}/
    ├── style-dna.md      # single-article style profile
    └── author-dna.md     # multi-article merged author DNA (same slug)
  ```
- **slug**: for a single article, derive from the author or the title (kebab-case, **no timestamp**); for multiple articles, use the author name; repeated extractions of the same subject **accumulate into the same file** (unless the user asks for a new one)
- **frontmatter**: `target` (author / source) / `genre` (general / academic) / `source_articles` (1 for single, N for multiple) / `article_titles` (list each article when multiple) / `sample_scope` (what was sampled) / `created_at` / `last_updated` / `generator`
- **No hard line breaks inside paragraphs**: follow CLAUDE.md — body paragraphs and list items are each written on one source line, paragraphs are separated by blank lines, never wrapped mid-sentence at column width

---

## Follow-up connections

After the style profile is saved — ordered by how often they apply:

- **`/lucas-paper-read`**: this skill only extracts "how it is said". If you also want to digest "what is said" of the same article (research question / methods / contributions / caveats), follow with a close read — style and content each do their own job; the two outputs read side by side give the fullest picture
- **`/lucas`**: retro on the problems this skill exposed during the extraction (was the evidence density enough, was the genre decision accurate, were dimension boundaries crisp, was multi-article confidence labeled honestly)

> Sample phrasing: "Style DNA saved to `outputs/lucas-style-distill/{slug}/style-dna.md` — six dimensions, each with source-text evidence + transferable Do/Don'ts. To also digest the content of this article, close-read it with `/lucas-paper-read`."

---

## Key conventions

- **Every judgment carries source-text evidence**: no invention, no unverifiable adjectives; feature + evidence always appear as a pair.
- **The transferable list is concrete and executable**: Do/Don'ts are actions, not platitudes — followable as given.
- **Give counter-examples**: write what does not belong to this style, to prevent misuse.
- **Separate stable from one-off across multiple articles**: stable gets high confidence, one-off gets "seen only in one article" — never mix.
- **Style ≠ content**: handle only "how it is said"; content judgment goes to read.
- **Genre auto-decided, explicit user statement wins**: classify by dominant style; flag blends where ambiguous.
- **Never edit the source in place**: source files stay as they are; the profile is written independently to the output directory.
- **Concise delivery**: after saving, give only the path + one or two key points (genre decision, signature findings, how many low-confidence items); **never inline the full profile again**.

---

## Quality baseline

- **Check the source evidence item by item**: every judgment points back to a specific sentence in the source; delete or supply evidence for any that does not.
- **The transferable list is followable**: every Do/Don't is a concrete action, not an adjective.
- **Genre emphasis in place**: the dimensions academic/technical should weight (tense & voice / terminology & citation / claim calibration / formula embedding) are covered; the ones general should weight (persona / rhetoric / rhythm / humor) are covered.
- **Multi-article confidence is honest**: stable vs one-off separated; small samples (1–2 articles) are not inflated into "author DNA".
- **Sampling covers the full text**: long-article sampling includes beginning, middle, end, and style shifts — not just the opening.

---

## Reference file index

| File | When to Read |
|------|------|
| `references/style-dimensions.md` | While extracting the profile — detection-signal lookup for the 6 dimensions + per-dimension source-evidence requirements + academic/technical variant emphasis + common misjudgments |
| `references/multi-article-merge.md` | When the input is multiple articles — separating stable DNA from one-off style, splitting contradictory signals by mode, cross-article sampling, confidence labeling, honest wording for small samples |
| `assets/general-template.md` | When the genre decision is **general** — style DNA output skeleton + frontmatter + pre-save self-check list |
| `assets/academic-template.md` | When the genre decision is **academic/technical** — output skeleton (on the shared 6 dimensions, weighting tense & voice / terminology & citation discipline / claim calibration / formula & data embedding) + self-check list |

---

## Versioning

**Current version**: see frontmatter `metadata.version` and the latest entry in `CHANGELOG.md`.

Every change to this skill **must**:
1. Increment `metadata.version` in the `SKILL.md` frontmatter
2. Record it in `CHANGELOG.md` (Added / Changed / Fixed / Removed)
3. Tell the user the version number and the key changes
4. If this skill's source directory or frontmatter has additions / renames / deletions, run `./scripts/link-project.sh` per workspace convention to sync the discovery layer

Version scheme: MAJOR (breaking change to workflow / output spec) / MINOR (new dimension, new reference, new template emphasis) / PATCH (wording, typo).

# Multi-Article Merging: Stable Author DNA vs One-Off Style — lucas-style-distill

<!-- Read this when the input is multiple articles: how to merge several pieces by the same author into one "author DNA" without mistaking one-off style for signature. -->
<!-- Core problem: a feature seen in a single article may be that article's particular need, not the author's stable habit. The whole point of multiple articles is to tell the two apart. -->
<!-- No hard line breaks inside paragraphs (follow CLAUDE.md). -->

## Why separate the two

"Short sentences" seen in one article may be because that piece writes a tense scene; "terminology-heavy" in one article may be dictated by its topic. **Only features that recur across articles point to the author's stable DNA.** The core task of multi-article merging is not "dump every article's features together" but **to label each feature with a confidence**: which are stable, which are one-off, which contradict each other.

---

## Deciding stable vs one-off

| How the feature appears | Classification | Confidence label |
|------|------|------|
| Recurs in **≥2 articles**, not forced by the topic | Stable author DNA | "recurs across N articles / high confidence" |
| Appears in only **1 article** | One-off style | "seen only in <Article> / low confidence" |
| Recurs across articles but **explainable by topic** (e.g. both are math pieces, so both are formula-heavy) | Topic-driven, not author DNA | "possibly topic-driven / medium confidence", label honestly |
| **Contradictory** across articles (short sentences in one, long in another) | See "contradictory signals" below | Split by mode; never force a merge |

**Special rule for the signature list**: pet phrases, signature sentence patterns, source domains — **they must recur across articles to count as "signature"**. A pet phrase unique to one article can only be labeled "this article's quirk", not an author-level signature. This is the easiest place to overclaim: a word appearing 5 times in one article does not make it the author's pet phrase — it may just be that article's topic word.

---

## Contradictory signals: split by mode, never force a blend

The same author may write in different registers — rigorous papers and casual blog posts. The voice, syntax, and rhetoric of the two will **systematically differ**. Then **never** force them into one self-contradictory profile; instead **split by mode**:

- At the top of the profile, list **"the author has N writing modes"**, with a one-sentence characterization of each
- Inside the 6-dimension breakdown, write the contradictory dimensions per mode:

  > **Syntax**: two modes exist —
  > - Academic mode (papers): long flowing sentences, passive voice, strict tense — recurs across 3 papers
  > - Column mode (blog posts): short clipped sentences, first person, frequent rhetorical questions — recurs across 2 blog posts

- Never average the two modes into a vacuous "uses both long and short sentences" conclusion — that says nothing.

How to determine modes: first look at each article's **genre + audience + occasion**, group the similar ones, then find stable features within each group. The mode split itself goes into the profile, so the reader knows "this author's style switches with genre".

---

## Cross-article sampling

Multiple articles do not mean reading every word of each — that is waste:

- Sample **representative passages** from each article: opening / middle / ending + wherever that article's style is most visible (e.g. its most lyrical passage, its most technical passage)
- Each article's sampling **covers the full text** rather than taking only the opening — style often shows itself only in the middle
- With many articles (≥5), pick a **genre-diverse** subset to sample, avoiding an all-one-genre set that yields a single mode
- Write the sampling scope into the frontmatter `sample_scope`, so the reader knows which passages the profile is based on — reproducible and checkable

---

## How confidence is written into the profile

Each feature gets a parenthetical source and confidence, e.g.:

> **Analogies drawn from cooking and sports** (recurs in 3 of 4 articles / high confidence)
> Evidence: [Article A] "..." / [Article C] "..." / [Article D] "..."

> **Fond of "in other words" as connective** (seen only in <Article B> / low confidence — possibly that article's topical need)

Open the profile with a **tally**:

> Based on 4 articles ("<...>", "<...>", "<...>", "<...>"): 11 stable features (recur in ≥2 articles), 6 one-off features (seen in a single article only), split into 2 writing modes (academic / column).

Let the reader see at a glance the evidential scale behind the profile.

---

## Be honest with small samples

**1–2 articles are not enough to speak of "author DNA".** Downgrade the wording honestly:

- 1 article → call it "this article's style profile"; do not claim author-level DNA
- 2 articles → write "preliminary observation based on 2 articles, confidence limited; whether the features are stable needs more samples to verify"

Never dress a single article's style up as "the author's style" to look authoritative. Honesty is this skill's hard floor (same as `lucas-paper-polish`'s faithfulness principle) — the profile's credibility is itself key information for the reader; inflating it destroys the whole profile's reference value.

---

## Output differences: multiple vs single article

| Item | Single article (style-dna.md) | Multiple articles (author-dna.md) |
|------|------|------|
| Title | This article's style profile | Author style DNA (based on N articles) |
| Each feature | Feature + evidence directly | Feature + **article count and confidence** |
| Signature list | This article's quirks | List only **cross-article signatures**; single-article quirks listed separately |
| Opening tally | Note the genre decision | Note article count / stable vs one-off counts / number of modes |
| Contradiction handling | Usually none | **Split by mode**; never force a blend |
| Confidence note | Not needed | Small samples (1–2 articles) must downgrade the wording |

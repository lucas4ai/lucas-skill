# research-workflow — multi-source search and per-document digestion

Search and digestion are the foundation of this skill: **the ceiling on the finished article's quality is set here**. The goal is not "find a few articles" but to form a knowledge map of the topic — knowing which blocks are already explained, which are gaps, and which claims are outdated.

## 1. Multi-angle search

Use WebSearch, **3–5 angles one round each**, in both Chinese and English (English primary sources are usually fuller and fresher):

| Angle | Query pattern (substitute the topic for X) |
|------|---------------------------|
| What it is | `what is X explained` / `X overview` / the same query in Chinese |
| How to get started | `X tutorial getting started` / `X quickstart` / the same query in Chinese |
| Mechanism | `X how it works under the hood` / `X architecture internals` |
| Comparison and selection | `X vs alternatives` / `X comparison 2025` |
| Pitfalls | `X common pitfalls` / `X troubleshooting FAQ` / the same query in Chinese |
| Advanced expansion | `X best practices` / `X advanced tips` / `X performance tuning` / `X ecosystem tools` |

- When the user gave a scope (version / language / platform), **put that qualifier in every query**
- For fast-moving technologies (frameworks / models / libraries) add a year and prefer tutorials from the last 1–2 years; stable technologies (protocols / algorithmic basics) need no such limiter
- Each round, judge relevance from the top few titles + snippets, and only read the relevant ones in full

## 2. Source grading

When sources disagree on the same block of knowledge, trust them in this order:

1. **Official docs / official blog / official repository README** (highest — the baseline for facts and APIs)
2. Official release notes / changelog / in-depth reviews from authoritative technical media
3. Experienced practitioner blogs (concrete details, code, verifiable experience)
4. Community tutorials / Q&A (useful for the getting-started perspective; facts must be checked against official sources)

**Reject**: content farms (rewritten articles, no detail, ad-heavy), obviously outdated material with no freshness note, and material only tangentially related to the topic. Rejected documents **do not count as core sources**.

## 3. Deciding on "at least three core sources"

- A **core source** is a document genuinely digested into the article (it contributed at least one knowledge block or one image), not one merely listed at the end
- The hard floor is **≥3**; the sweet spot is 3–6, plus any number of supplementary references (contributing only isolated facts)
- **If still <3 after two rounds of multi-angle follow-up search**: stop and report honestly to the user — what was found, whether the topic is too narrow / too new / ambiguous, and whether to change the scope and search again — **continue only after the user confirms**. Never pad with irrelevant documents, and never pretend a single source is "good enough"

## 4. Per-document digestion

Read each shortlisted document in full with WebFetch / fetch_content and extract six things (recorded in-session, **not written to disk**):

1. **What it explains clearly**: which blocks of the knowledge map, plus the key facts / numbers / conclusions
2. **What it lacks**: the parts where it only covers a fragment — note them explicitly (they get filled later from other documents or extra lookups)
3. **Freshness**: publish / update date, the version it targets; mark outdated content as "do not use" or "historical reference only"
4. **Code**: does it include code samples? Usable as is, or needing adjustment for the current version?
5. **Image candidates**: image URL + one-line description + the knowledge block it might serve + a first-pass watermark read (present / absent / to be checked)
6. **Voice**: terminology translations, version numbers, naming — record any inconsistency across documents and unify it during writing

### Knowledge map

A coverage table (built in-session) with knowledge blocks as rows, sources as columns, and gaps marked at the end:

| Knowledge block | Official docs | Blog A | Tutorial B | Gap? |
|--------|---------|--------|--------|-------|
| Concept and background | ✓ | ✓ | partial | — |
| Mechanism | brief | ✓ | ✗ | fill |
| Install and environment | ✓ | ✗ | ✓ | — |
| Minimal example | ✓ | ✓ | ✗ | — |
| Module usage | index-level | partial | ✓ | fill |
| Common pitfalls | ✗ | ✓ | partial | fill |

Fixed knowledge-block list (choose per topic — not every topic has every block):

**Concept and background / mechanism / install and environment / minimal example / usage of each module / comparison and selection / common pitfalls and FAQ / advanced expansion (tuning / ecosystem / limits / combined usage)**

Blocks marked "fill" move to the next stage (see `code-and-quickstart.md`): look them up in the official docs / repository. **Letting gaps follow the sources is the root of the pasted-together feel** — one document lacks the mechanism, another lacks the practice, and writing them back to back leaves an obvious break; only by filling the gaps does it become one complete article.

# anti-patchwork — the anti-pastiche rules and self-check

**Patchwork** is this skill's number-one failure mode: one document contributes one section, one paragraph is excerpted from a source, and the reader sees at a glance that "this was glued together from several articles". This skill promises the opposite — **one article an author wrote independently after researching the field**. Sources are research material; only digested knowledge survives in the text.

## 1. Why patchwork happens so easily (the failure mechanism)

While writing, the originals are still spread out on the desk, and the cheapest path is "this one explains the concept, put it in section one; that one covers the practice, put it in section two" — section boundaries become source boundaries. Three symptoms:

- **Sections cut along sources**: this section is visibly a digest of document A, the next visibly a digest of document B
- **Source announcements keep breaking the spell**: "according to the official docs", "one blogger argues", "another article mentions"
- **Breaks**: A finishes the concept and jumps straight into B's practice, while the bridge (why do it this way, what knowledge is assumed) is covered by neither — because that is exactly the gap the two documents share

## 2. Writing rules

1. **Organize sections by the topic's own logic**: what it is → why it is worth learning → how it works → install and run it → module-by-module walkthrough → pitfalls (skeleton in `assets/blog-template.md`). Each knowledge block sits where logic puts it, not where its source document put it
2. **One narrative line**: the whole piece reads like "I figured this out, let me tell you"; each section picks up where the previous one ended, and transitions like "next let us see what another document says" are forbidden
3. **Resolve source differences while writing, do not list them in the text**:
   - Different versions → write the latest stable version, with a parenthetical note if needed ("v1 works differently, see the official migration guide")
   - Different scenarios → explain when each applies and merge them into one comparison
   - Cannot be decided → prefer official and latest; if it still cannot be decided, state both and mark uncertain
4. **Zero source noise in the body**: do not write "according to the official docs" or "a netizen says". When an individual load-bearing fact needs a freshness / authority caveat, use one parenthetical ("as of 2025-09, official docs wording") and do not turn it into structure
5. **Sources have exactly two legitimate outlets**: the references section at the end (a list, each with one line on what it contributed) and image credits. Nowhere else

## 3. Good and bad examples

**Bad example (patchwork voice)**:

> According to the official docs, X is a tool for Y. One technical blog points out that X performs 30% better than its peers. Another blogger shared his walkthrough, which starts with installation... (every sentence has its own source, but it reads like a literature review, not an article)

**Good example (digested voice)**:

> X solves Y — before it appeared, everyone could only Z (the clumsy way). It is roughly 30% faster than comparable tools (official benchmark, with caveats on the scenario; see the references). Getting started takes three steps...

The difference: in the good version the knowledge is already organized by the author (problem → clumsy workaround → new approach → evidence → action), the sources recede into the background, and the numbers survive — placed inside the argument and labelled with their basis and limits.

**Bad example (break)**: the concept section finishes X's definition and the next section suddenly says "run `x init && x run` in your terminal" — why init, and what happens after run, are never said.

**Good example (bridging)**: end the concept section with "now that the model is clear, let us run it — environment first"; start the practice section with "`init` generates the default configuration and `run` starts the service from it; once it works the terminal prints ...".

## 4. Pre-writing and read-through checklists

Before drafting:

- [ ] Does every section of the outline map to a **knowledge block** rather than to a document?
- [ ] Are the gaps in the knowledge map all closed (filled in, or explicitly marked uncertain)?

After reading through:

- [ ] Cover the references at the end — does the article stand on its own, with no multi-source traces?
- [ ] Do any two adjacent sections show an obvious "source switch" (a jump in voice, wording, or depth)?
- [ ] Is terminology consistent throughout (the same concept never renamed)?
- [ ] Can every number / key fact be traced to one of the references?
- [ ] Remove any single source: is the article still complete? (Yes → genuinely digested; no → that source is still being "pasted")

# code-and-quickstart — filling in code and the quick-start modules

A newcomer reads a technical article in order to **do something**. Code blocks are the handle for that: missing code, code that will not run, or invented APIs drops the article's value to zero. This spec has two main lines: **fill in missing code, and what you fill in must be real**.

## 1. Where the code comes from (priority order)

1. **Code that ships with the source docs**: digest and adopt it first. Two cautions —
   - Align it with the version the article targets: if the source code is written against an older version, adjust it per the official changelog / latest docs before using it
   - Adjusted code must be self-consistent: imports, initialization, and the call chain line up inside the article
2. **The official repository's README / examples / quickstart**: when the source docs lack code, fetch the official repository to fill in
3. **Code snippets from the official docs**: API usage follows the official docs
4. **Write it yourself**: when the sources above only offer fragments that must be assembled into a complete runnable example, write it yourself on top of verified APIs

**Forbidden**: writing APIs from memory, passing off "illustrative pseudocode" as runnable, or eliding critical steps with `...`.

## 2. API verification (mandatory before it goes into the article)

For **every** key API call that appears in the article (function name, class name, parameters, import path):

- It maps to a specific place in the official docs / repository source (confirmed by fetching, not "I remember there is a function like this")
- Parameter names, defaults, and import paths match that version
- **An API that fails verification does not go in**: switch to a verified equivalent, or describe it in prose and mark it uncertain

State dependencies and versions alongside the code:

````markdown
```bash
pip install somepkg>=2.0
```
````

Flag version-sensitive spots with a comment inside the code block (e.g. `# v2.x API; use xxx() on v1`).

## 3. The runnable bar

Code can only enter the article if it satisfies all of these:

- Imports are complete and dependencies explicit (including install command and version)
- Syntax is whole; copy-paste from top to bottom runs the minimal path
- Output is predictable: you can say what "it ran" looks like
- Length is restrained: a single block should stay ≤25 lines; split longer ones into steps, each with a one-line "what this step does"

## 4. Quick-start modules (mandatory for modular topics)

When the topic is a **multi-module framework / library / platform** (e.g. "it ships a CLI, an SDK, and a server"), the article must have a getting-started section with a fixed structure:

1. **5-minute minimal example** (the whole thing runs): install → shortest-path code → one line naming the success marker ("`xxx` in the terminal means it worked")
2. **A quick start per module**, one section each (3–6 is the sweet spot), each with three parts:
   - **What this module solves**: one sentence, hooked into the topic's narrative line (not a dry feature list)
   - **Minimal code**: ≤15–20 lines, runnable on its own, tightly tied to this module
   - **How to verify it runs**: expected output / behaviour in one sentence; add the module's "first pitfall" if it has one

Example of the writing pattern (illustrative, not a real API):

> **Fetch module**: pulls web pages down into local text; it is the entry point of the whole pipeline.
>
> ```python
> from somepkg.fetch import Crawler
> c = Crawler(polite_delay=1.0)
> page = c.get("https://example.com")
> print(page.text[:200])
> ```
>
> Printing the opening of the page body means it works. First pitfall: without `polite_delay` the target site rate-limits you.

For non-modular topics (a single concept / protocol / algorithm) there are no per-module sections; fold the quick start into the "install and minimal example" section and state it plainly: install → run → success marker.

## 5. How code relates to anti-pastiche

- Code must be **digested** too: snippets from different sources differ in style (naming, language, version). Before adopting them, unify on one style and one version voice — **never Python up top and then, with no explanation of the context, a different language below**
- Code filled in during gap-filling **merges** with the source-doc code: the reader cannot tell which paragraph came from which document — the references section thanks them collectively
- Annotate CLI examples with their run context (a bash block plus the cwd / preconditions they need); when Windows and macOS differ a lot, give one line for each

# Project naming guide

Sources: the Software Sustainability Institute (SSI) naming guidance and open-source naming practice. A name is a project's first branding decision — worth 30 minutes, not 30 seconds.

## What makes a good name

1. **Guessable purpose**: a newcomer seeing the name plus a one-line description can roughly tell what the project does.
2. **Short, easy to say, easy to spell**: it survives being repeated aloud without explanation; long invented abbreviations (like `XYZMGR`) are a liability.
3. **Distinctive**: search within the same software category and it does not collide with well-known projects or same-domain projects.
4. **Room to grow**: do not pin the name to current functionality (avoid naming it `todo-list` and ending up as a workflow platform).
5. **Safe across languages and cultures**: pinyin and abbreviations carry no negative meaning in other languages.

## Naming techniques (for the divergence stage)

- **Take the core action or image**: notes → `note / ink / leaf`; kanban → `board / flow / lane`; monitoring → `radar / pulse / hawk`; reports → `quill / brief / digest`
- **Attach a suffix**: `-ly` (notely), `-kit` (docskit), `-hub` (taskhub), `-flow` (mailflow), `-pilot` (readpilot)
- **Just use a word you like**: perfectly legitimate and common (e.g. `BANG`); no need to force an acronym
- **Coin a word**: most distinctive, lowest collision rate (e.g. `zustand`), but takes several rounds of searching to confirm it has no unfortunate meaning
- **Quantity requirement**: list 5-10 candidates before filtering — listing only 2 makes it easy for all of them to collide

## Naming process (used in step 1)

1. **Diverge**: list 5-10 candidates around the project's core action or image.
2. **Shortlist**: cut down to 2-3 using the five criteria above.
3. **Collision check** (run for every candidate, fill results into the checklist):
   - GitHub: `gh search repos "<name>" --limit 5` or the web page `github.com/search?q=<name>&type=repositories`; look for same-domain repositories with the same name
   - npm: `npm view <name>` (a result means it is taken) or `npmjs.com/search?q=<name>`
   - PyPI: `pip index versions <name>` or `pypi.org/search/?q=<name>`
   - Search engines: search "`<name>` software" and "`<name>` <domain keyword>", go 2-3 pages deep, and focus on whether the hits are in the same domain
   - Domain: whether `<name>.app / .dev / .io` is still registrable (lower priority now; skip if the name already collides elsewhere)
4. **Present options**: give the user 2-3 candidates as a checklist, each with meaning, length, collision results, and the reason you recommend it.

## Collision checklist (to show the user)

| Candidate | Meaning / rationale | GitHub | npm/PyPI | Search results | Domain | Verdict |
|-----------|--------------------|--------|----------|----------------|--------|---------|
| `lumen` | light, lightweight | framework with same name exists | already taken | same-name PHP framework ranks high | — | ❌ collides with a well-known project |
| `notely` | note-taking app | no same-name repository | available | results are all unrelated words | notely.app possibly available | ✅ recommended |

## Naming format conventions (when landing repo and package names)

| Location | Format | Example |
|----------|--------|---------|
| GitHub repository name | kebab-case | `mind-garden` |
| npm package name | lowercase, `-` allowed, same as the repository name | `mind-garden` |
| Python package (import name) | snake_case, hyphens removed | `mind_garden` |
| Go module | fully lowercase domain path | `github.com/user/mindgarden` |
| Page title / brand display | original casing or spaces | `Mind Garden` |

## Common traps (raise proactively)

- **Forced acronyms**: bending a word's spelling to get a nice abbreviation leaves users unable to remember or spell it.
- **Trademark collision**: a candidate sharing a name and domain with a well-known commercial product (naming a project `Notion`, say) carries legal risk — rule it out; cross-domain name reuse is lower risk, but note "not affiliated with X" in the README.
- **Repository and package names diverging**: keep them consistent to spare users confusion when installing.
- **Internal jargon leaking out**: team codenames (sci-fi references, internal system names) mean nothing to outside users — avoid them for open-source or public-facing projects.
- **Hyphen ambiguity**: concatenating words can spell something else (e.g. `Books Exchange` → `booksexchange`) — read it once before committing.

## Naming style cheat sheet

| Style | Examples | Fits |
|-------|----------|------|
| Function-descriptive | `pdf-parser`, `news-report` | libraries, internal projects |
| Metaphor or image | `phoenix`, `beacon` | public products that need brand feel |
| Coined word | `vercel`, `zustand` | a distinctive brand with the lowest collision risk |
| Person or place names | `tesla` (riding on a famous name is not advised) | generally avoid |

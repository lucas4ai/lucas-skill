# Search sources: dependencies, tokens and failure modes

This file collects the runtime dependencies, credential requirements and failure behavior of
`lucas-paper-search`'s eight API sources. The model-knowledge source (`model_knowledge`) makes no API
calls; its usage is described in `SKILL.md` § "The model_knowledge source".

## Dependency overview

| Source | Dependency | Credentials |
|:---|:---|:---|
| arXiv | standard library only (arXiv API) | none |
| DBLP | DBLP API | none |
| OpenAlex | OpenAlex API | none |
| OpenReview | `pip install openreview-py` | optional (`.env` read by `_env.py`) |
| Semantic Scholar | Semantic Scholar API | none |
| Crossref | Crossref API | none |
| DeepXiv | standard library only (Agentic Data Interface @ `data.rag.ac.cn`) | token optional (`DEEPXIV_TOKEN`) |
| Sciverse | standard library only (`api.sciverse.space/meta-search`) | required (`SCIVERSE_API_TOKEN`, `sv-...`) |

## Searched fields (title / abstract)

The fields each source's search request actually matches against (where `query` hits). Every source
except DBLP covers title + abstract (some include full text); DBLP's data source stores no abstracts,
so the search stage matches title/author/venue only.

| Source | Search mechanism | Matched fields | Includes abstract? |
|:---|:---|:---|:---|
| arXiv | `all:<query>` across all fields | title + abstract + comments + authors + … | ✅ |
| Semantic Scholar | `paper/search?query=` | title + abstract | ✅ |
| OpenAlex | `search=` | title + abstract + full text | ✅ |
| Crossref | `query=` (bibliographic) | title + authors + container + abstract (if indexed) | ✅ |
| OpenReview | pull the whole venue, then client-side token AND matching | title + abstract | ✅ |
| DeepXiv | semantic search (embedding) | title + abstract (semantic) | ✅ |
| Sciverse | `/meta-search` BM25 | title + abstract (metadata) | ✅ |
| DBLP | `q=` (bibliographic search) | **title + authors + venue** (DBLP stores no abstracts) | ❌ |

> DBLP has no abstract to search, which is why it has the **lowest priority** in cross-source dedup
> (see `SKILL.md` § "Dedup and link extraction"): on a duplicate, the version from another source that
> has an abstract is kept. After a DBLP hit, `_fetch_abstract_from_doi` back-fills the abstract via DOI,
> but that only completes fields and plays no part in search matching.

## Failure modes and degradation

- **Aggregator behavior**: `search_papers.py` queries the sources concurrently with a
  `ThreadPoolExecutor`. When one source fails, the aggregator catches the exception, prints the error to
  stderr and **continues** with the remaining sources — a single source never aborts the whole search.
  The script also **imports each source module lazily**: a missing optional dependency (e.g.
  `openreview-py` not installed) only skips that source and leaves the others untouched.
- **Never retry blindly**: when a source errors, report the stderr message to the user as-is instead of
  retrying blindly.
- **OpenReview**: without `openreview-py` the source is skipped and an import-failure notice is printed;
  once installed, `_env.py` reads `.env` (`OPENREVIEW_USERNAME` / `OPENREVIEW_PASSWORD`, etc.).
- **DeepXiv**: the token is optional. `DEEPXIV_TOKEN` unlocks all queries; without it only three free
  queries are available (`transformer`, `attention mechanism`, `large language model`) and the rest
  return 401.
- **Sciverse**: requires `SCIVERSE_API_TOKEN` (prefix `sv-...`); when missing it raises an explicit
  error. Sciverse is a pure API search — each result's `doc_id` is kept, and `url` falls back to a
  Google Scholar title search so the entry stays clickable.

## Credential configuration

Credentials are loaded uniformly by `load_env_once()` in `scripts/_env.py` before the aggregator starts
(reading `scripts/.env` or the skill-root `.env`; a no-op when neither exists). This way the aggregator
still finds credentials when invoked directly through bash without sourcing `.env` first.

Environment variables involved:

| Variable | Purpose | Required? |
|:---|:---|:---|
| `DEEPXIV_TOKEN` | DeepXiv full query access | optional (without it, three free queries) |
| `SCIVERSE_API_TOKEN` | Sciverse search | required |
| `OPENREVIEW_USERNAME` / `OPENREVIEW_PASSWORD` | OpenReview login session | optional (affects hit rate) |

## Scripts that exist but are not enabled in the aggregator by default

Two more source scripts remain under `scripts/`, but `search_papers.py`'s `_SOURCE_MODULE` does **not**
enable them by default:

- `search_papers_by_google_scholar.py`: needs `scholarly`, disabled by default (commented out in the aggregator).
- `search_papers_by_exa.py`: kept as a spare, not wired into the aggregator.

Call either script by hand when needed, or uncomment it in `_SOURCE_MODULE` to wire it in.

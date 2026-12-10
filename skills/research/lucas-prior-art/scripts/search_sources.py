#!/usr/bin/env python3
"""Search public technical asset registries for lucas-prior-art.

Covers the registry/API half of prior-art discovery: GitHub, GitLab, Hugging Face
models and datasets, arXiv, OpenAlex, Crossref, PyPI, npm.

Uses only Python's standard library. No credentials required for the public endpoints;
GITHUB_TOKEN is optional and only raises GitHub API rate limits. Products, general web,
source-code snippets, standards and community threads need the host agent's web tools.

Usage:
    python scripts/search_sources.py "<terms>" [--sources all|github,arxiv,pypi,...]
                                            [--limit 5] [--json]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from typing import Any

UA = "lucas-prior-art-skill/2.0"


def request_json(url: str, headers: dict[str, str] | None = None) -> Any:
    req_headers = {"User-Agent": UA, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=25) as response:
        return json.loads(response.read().decode("utf-8", errors="replace"))


def request_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as response:
        return response.read().decode("utf-8", errors="replace")


def enc(params: dict[str, Any]) -> str:
    return urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})


def search_github(query: str, limit: int) -> list[dict]:
    headers = {}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    url = "https://api.github.com/search/repositories?" + enc(
        {"q": query, "sort": "stars", "order": "desc", "per_page": min(limit, 100)}
    )
    data = request_json(url, headers)
    out = []
    for x in data.get("items", []):
        out.append({
            "type": "repository", "source": "GitHub",
            "name": x.get("full_name"), "description": x.get("description"),
            "url": x.get("html_url"), "stars": x.get("stargazers_count"),
            "forks": x.get("forks_count"), "language": x.get("language"),
            "license": (x.get("license") or {}).get("spdx_id"),
            "updated_at": x.get("updated_at"), "archived": x.get("archived"),
        })
    return out


def search_gitlab(query: str, limit: int) -> list[dict]:
    url = "https://gitlab.com/api/v4/projects?" + enc(
        {"search": query, "order_by": "last_activity_at", "sort": "desc",
         "per_page": min(limit, 100)}
    )
    data = request_json(url)
    return [{
        "type": "repository", "source": "GitLab",
        "name": x.get("path_with_namespace"), "description": x.get("description"),
        "url": x.get("web_url"), "stars": x.get("star_count"),
        "last_activity_at": x.get("last_activity_at"),
        "license": (x.get("license") or {}).get("key"),
    } for x in data]


def search_huggingface(query: str, limit: int, kind: str) -> list[dict]:
    endpoint = "datasets" if kind == "datasets" else "models"
    url = f"https://huggingface.co/api/{endpoint}?" + enc(
        {"search": query, "limit": min(limit, 100), "sort": "downloads", "direction": "-1"}
    )
    data = request_json(url)
    out = []
    for x in data:
        model_id = x.get("id") or x.get("modelId")
        out.append({
            "type": kind[:-1] if kind.endswith("s") else kind,
            "source": "Hugging Face", "name": model_id,
            "url": f"https://huggingface.co/{endpoint}/{model_id}" if model_id else None,
            "downloads": x.get("downloads"), "likes": x.get("likes"),
            "pipeline_tag": x.get("pipeline_tag"), "library_name": x.get("library_name"),
            "last_modified": x.get("lastModified"),
        })
    return out


def search_arxiv(query: str, limit: int) -> list[dict]:
    q = urllib.parse.quote(f"all:{query}")
    url = ("https://export.arxiv.org/api/query?"
           f"search_query={q}&start=0&max_results={min(limit, 50)}"
           "&sortBy=relevance&sortOrder=descending")
    xml_text = request_text(url)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(xml_text)
    out = []
    for e in root.findall("a:entry", ns):
        authors = [a.findtext("a:name", default="", namespaces=ns)
                   for a in e.findall("a:author", ns)]
        out.append({
            "type": "paper", "source": "arXiv",
            "title": (e.findtext("a:title", default="", namespaces=ns) or "").strip(),
            "summary": (e.findtext("a:summary", default="", namespaces=ns) or "").strip(),
            "url": e.findtext("a:id", default="", namespaces=ns),
            "published": e.findtext("a:published", default="", namespaces=ns),
            "authors": authors[:8],
        })
    return out


def search_openalex(query: str, limit: int) -> list[dict]:
    url = "https://api.openalex.org/works?" + enc(
        {"search": query, "per-page": min(limit, 100),
         "sort": "relevance_score:desc"}
    )
    data = request_json(url)
    out = []
    for x in data.get("results", []):
        out.append({
            "type": "paper", "source": "OpenAlex",
            "title": x.get("title"), "url": x.get("doi") or x.get("id"),
            "year": x.get("publication_year"),
            "citations": x.get("cited_by_count"),
            "doi": x.get("doi"),
            "open_access": (x.get("open_access") or {}).get("is_oa"),
            "venue": ((x.get("primary_location") or {}).get("source") or {}).get("display_name"),
        })
    return out


def search_crossref(query: str, limit: int) -> list[dict]:
    url = "https://api.crossref.org/works?" + enc(
        {"query": query, "rows": min(limit, 100), "select": "title,author,DOI,published,URL,type"}
    )
    data = request_json(url).get("message", {}).get("items", [])
    out = []
    for x in data:
        title = (x.get("title") or [""])[0]
        date_parts = (x.get("published") or {}).get("date-parts") or [[]]
        out.append({
            "type": "paper", "source": "Crossref", "title": title,
            "url": x.get("URL"), "doi": x.get("DOI"),
            "year": date_parts[0][0] if date_parts and date_parts[0] else None,
            "authors": [a.get("family", "") for a in x.get("author", [])[:8]],
            "publication_type": x.get("type"),
        })
    return out


def search_pypi(query: str, limit: int) -> list[dict]:
    # PyPI's public search endpoint is not a reliable full-text API. Search via
    # the HTML search page and return package candidates only when parseable.
    url = "https://pypi.org/search/?" + enc({"q": query})
    html = request_text(url)
    import re
    names = list(dict.fromkeys(re.findall(r'class="package-snippet__name">\s*([^<]+)', html)))
    out = []
    for name in names[:limit]:
        try:
            meta = request_json(f"https://pypi.org/pypi/{urllib.parse.quote(name)}/json")
            info = meta.get("info", {})
            out.append({
                "type": "package", "source": "PyPI", "name": info.get("name"),
                "version": info.get("version"), "summary": info.get("summary"),
                "url": info.get("project_url") or f"https://pypi.org/project/{name}/",
                "license": info.get("license"),
            })
        except Exception:
            out.append({"type": "package", "source": "PyPI", "name": name,
                        "url": f"https://pypi.org/project/{name}/"})
    return out


def search_npm(query: str, limit: int) -> list[dict]:
    url = "https://registry.npmjs.org/-/v1/search?" + enc(
        {"text": query, "size": min(limit, 250), "quality": 0.5, "popularity": 0.3, "maintenance": 0.2}
    )
    data = request_json(url)
    out = []
    for x in data.get("objects", []):
        p = x.get("package", {})
        out.append({
            "type": "package", "source": "npm", "name": p.get("name"),
            "version": p.get("version"), "description": p.get("description"),
            "url": p.get("links", {}).get("npm"),
            "repository": p.get("links", {}).get("repository"),
            "license": p.get("license"),
        })
    return out


SEARCHERS = {
    "github": lambda q, n: search_github(q, n),
    "gitlab": lambda q, n: search_gitlab(q, n),
    "hf-models": lambda q, n: search_huggingface(q, n, "models"),
    "hf-datasets": lambda q, n: search_huggingface(q, n, "datasets"),
    "arxiv": lambda q, n: search_arxiv(q, n),
    "openalex": lambda q, n: search_openalex(q, n),
    "crossref": lambda q, n: search_crossref(q, n),
    "pypi": lambda q, n: search_pypi(q, n),
    "npm": lambda q, n: search_npm(q, n),
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Search public repositories, packages, papers, models and datasets."
    )
    parser.add_argument("query", help="Search phrase; use concise technical terms.")
    parser.add_argument("--sources", default="github,gitlab,hf-models,hf-datasets,arxiv,openalex,pypi,npm",
                        help="Comma-separated source names or 'all'.")
    parser.add_argument("--limit", type=int, default=5, help="Maximum candidates per source (default: 5).")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    args = parser.parse_args()

    selected = list(SEARCHERS) if args.sources == "all" else [
        s.strip() for s in args.sources.split(",") if s.strip()
    ]
    unknown = [s for s in selected if s not in SEARCHERS]
    if unknown:
        parser.error("Unknown source(s): " + ", ".join(unknown))
    if args.limit < 1 or args.limit > 100:
        parser.error("--limit must be between 1 and 100")

    result = {
        "query": args.query,
        "searched_at": datetime.now(timezone.utc).isoformat(),
        "results": [],
        "errors": [],
        "coverage_note": (
            "Public registry/API search only. Products, general web, source-code snippets, "
            "standards and communities require the host agent's web/browser/search tools."
        ),
    }
    for source in selected:
        try:
            found = SEARCHERS[source](args.query, args.limit)
            result["results"].extend(found)
        except urllib.error.HTTPError as e:
            result["errors"].append({"source": source, "error": f"HTTP {e.code}: {e.reason}"})
        except Exception as e:
            result["errors"].append({"source": source, "error": f"{type(e).__name__}: {e}"})

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Query: {result['query']}")
        print(f"Searched at: {result['searched_at']}")
        for item in result["results"]:
            print(f"\n[{item.get('source')}] {item.get('name') or item.get('title')}")
            if item.get("description") or item.get("summary"):
                print(" ", (item.get("description") or item.get("summary") or "").replace("\n", " ")[:500])
            if item.get("url"):
                print(" ", item["url"])
        if result["errors"]:
            print("\nErrors:")
            for err in result["errors"]:
                print(f"- {err['source']}: {err['error']}")
        print("\nCoverage:", result["coverage_note"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

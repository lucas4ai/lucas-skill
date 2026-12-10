#!/usr/bin/env python3
"""Sync workspace distribution artifacts: scan skills/*/*/SKILL.md and produce
  1) site/data/skills.json (site data)
  2) site/assets/ (logo copies; Pages artifacts disallow symlinks)
  3) plugin/skills/<name>/ (Claude Code plugin marketplace distribution copy, real directories)

Usage:
    python scripts/build-site-data.py            # sync all artifacts
    python scripts/build-site-data.py --check    # only verify the plugin copy matches the skills/ single source (CI gate)

CI (.github/workflows/deploy.yml) runs --check before deploying; locally run this once after editing a skill.
"""

from __future__ import annotations

import argparse
import filecmp
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"
SITE = REPO / "site"
DATA_FILE = SITE / "data" / "skills.json"
PLUGIN_DIR = REPO / "plugin"

try:
    import yaml  # noqa: F401  standard parsing when pyyaml is available
    HAVE_YAML = True
except ImportError:
    HAVE_YAML = False

# Category metadata, kept in sync with the README skill catalog
CATEGORIES = [
    {"id": "paper", "name": "Paper & Research", "emoji": "📄", "desc": "End-to-end paper productivity chain: search → parse → deep read → polish → LaTeX → poster"},
    {"id": "writing", "name": "Writing & Publishing", "emoji": "✍️", "desc": "Paper blogging, report blogging, tech tutorials, style distillation, and submission compliance review"},
    {"id": "research", "name": "Research", "emoji": "🔍", "desc": "Requirement / competitor / paper research and multi-platform news event reporting"},
    {"id": "dev", "name": "Engineering & Scaffolding", "emoji": "🛠️", "desc": "New-project scaffolding, product sites, domain checks"},
    {"id": "patent", "name": "Patent & IP", "emoji": "🧾", "desc": "Chinese invention patent full workflow: patentability screening, paper-to-patent, disclosure drafting & iteration, CNIPA novelty search, A4 export"},
    {"id": "meta", "name": "Meta", "emoji": "🪞", "desc": "Post-hoc reflection and improvement suggestions on skill usage in this workspace"},
]

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def parse_frontmatter(text: str) -> dict:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}
    if HAVE_YAML:
        data = yaml.safe_load(m.group(1))
        return data if isinstance(data, dict) else {}
    raise SystemExit("pyyaml missing: pip install pyyaml and rerun")


def clean_desc(desc) -> str:
    """The frontmatter description may be a folded >- block; collapse it to one line for card display."""
    if desc is None:
        return ""
    return re.sub(r"\s+", " ", str(desc)).strip()


def collect() -> dict:
    categories = []
    total = 0
    for meta in CATEGORIES:
        cat_dir = SKILLS_DIR / meta["id"]
        skills = []
        if cat_dir.is_dir():
            for skill_dir in sorted(p for p in cat_dir.iterdir() if p.is_dir()):
                smd = skill_dir / "SKILL.md"
                if not smd.is_file():
                    continue
                fm = parse_frontmatter(smd.read_text(encoding="utf-8"))
                name = str(fm.get("name") or skill_dir.name)
                skill_meta = fm.get("metadata") or {}
                version = str(skill_meta.get("version") or fm.get("version") or "").strip() or None
                skills.append({
                    "name": name,
                    "version": version,
                    "description": clean_desc(fm.get("description")),
                    "category": meta["id"],
                    "command": "/" + name,
                })
        total += len(skills)
        categories.append({**meta, "count": len(skills), "skills": skills})
    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "stats": {"total": total, "categories": len(categories)},
        "categories": categories,
    }


def sync_logo() -> None:
    """Copy repo-root assets/ logos into site/assets/ (real files, not symlinks)."""
    out = SITE / "assets"
    out.mkdir(parents=True, exist_ok=True)
    for fname in ("logo.svg", "logo-512.png", "logo-32.png"):
        src = REPO / "assets" / fname
        if src.is_file():
            shutil.copyfile(src, out / fname)


def skill_source_dirs():
    """Yield (name, Path) for every skill directory containing SKILL.md."""
    for meta in CATEGORIES:
        cat_dir = SKILLS_DIR / meta["id"]
        if not cat_dir.is_dir():
            continue
        for skill_dir in sorted(p for p in cat_dir.iterdir() if p.is_dir()):
            if (skill_dir / "SKILL.md").is_file():
                yield skill_dir.name, skill_dir


JUNK_IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def sync_plugin() -> int:
    """Copy skills/ into plugin/skills/<name>/ (Claude Code plugin marketplace distribution copy) and purge stale entries."""
    out = PLUGIN_DIR / "skills"
    out.mkdir(parents=True, exist_ok=True)
    valid = set()
    count = 0
    for name, src in skill_source_dirs():
        dst = out / name
        if dst.exists():
            shutil.rmtree(dst)  # clean copy: files deleted on the source side are removed from the copy
        shutil.copytree(src, dst, ignore=JUNK_IGNORE)
        # purge leftover build artifacts / system files on the copy side
        for p in sorted(dst.rglob("*"), reverse=True):
            if p.is_dir() and p.name == "__pycache__":
                shutil.rmtree(p)
            elif p.is_file() and (p.suffix == ".pyc" or p.name == ".DS_Store"):
                p.unlink()
        valid.add(name)
        count += 1
    for child in list(out.iterdir()):
        if child.name not in valid:
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    return count


def plugin_is_fresh() -> tuple[bool, str]:
    """Verify the plugin/skills/ copy matches the skills/ single source file-by-file (content compare after newline normalization, immune to autocrlf)."""
    names = {name for name, _ in skill_source_dirs()}
    out = PLUGIN_DIR / "skills"
    if not out.is_dir():
        return False, "plugin/skills/ missing; run a sync first"
    stale = sorted(n for n in names if not (out / n).is_dir())
    extra = sorted(p.name for p in out.iterdir() if p.name not in names)
    if stale or extra:
        return False, f"directory mismatch (missing: {stale}; extra: {extra})"

    def norm(p: Path) -> bytes:
        return p.read_bytes().replace(b"\r\n", b"\n")

    def rel_files(root: Path) -> dict[str, Path]:
        return {
            str(p.relative_to(root)).replace("\\", "/"): p
            for p in sorted(root.rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc" and p.name != ".DS_Store"
        }

    for name, src in skill_source_dirs():
        dst = out / name
        left, right = rel_files(src), rel_files(dst)
        only_l = sorted(set(left) - set(right))
        only_r = sorted(set(right) - set(left))
        if only_l or only_r:
            return False, f"{name} file-set mismatch (source-only {only_l}, copy-only {only_r})"
        diff = [rel for rel in left if norm(left[rel]) != norm(right[rel])]
        if diff:
            return False, f"{name} content mismatch: {diff[:5]}"
    return True, ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="only verify the plugin copy matches the single source")
    args = ap.parse_args()

    if not SKILLS_DIR.is_dir():
        print(f"error: {SKILLS_DIR} not found", file=sys.stderr)
        return 1

    data = collect()
    payload = json.dumps(data, ensure_ascii=False, indent=2) + "\n"

    if args.check:
        ok, reason = plugin_is_fresh()
        if ok:
            print("plugin copy matches the skills/ single source")
            return 0
        print(f"plugin copy stale: {reason}", file=sys.stderr)
        print("Run python scripts/build-site-data.py locally, commit, then redeploy", file=sys.stderr)
        return 1

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(payload, encoding="utf-8")
    sync_logo()
    n_plugin = sync_plugin()
    print(f"generated {DATA_FILE.relative_to(REPO)} ({data['stats']['total']} skills / {data['stats']['categories']} categories)")
    print(f"logos synced -> {SITE.relative_to(REPO)}/assets/")
    print(f"plugin distribution copy synced -> plugin/skills/ ({n_plugin} skills)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Build the Agent Skills discovery index for this repo.

Produces a spec-compliant `.well-known/agent-skills/` tree (RFC 8615 well-known
URI + the Agent Skills discovery spec v0.2.0):

    site/.well-known/agent-skills/
    ├── index.json                 # discovery index (name/type/description/url/digest)
    └── <skill-name>.tar.gz        # one archive per skill, contents at archive root

Every skill in this repo ships supporting resources (scripts/references/assets),
so each entry uses type "archive" per the spec. The archive contains the skill
directory's files at the archive root (no wrapper directory), with SKILL.md at
the root, and carries a SHA-256 digest of the archive bytes.

Usage:
    python scripts/build-well-known.py            # build into site/.well-known/
    python scripts/build-well-known.py --check    # verify the tree matches skills/
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import shutil
import sys
import tarfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"
SITE = REPO / "site"
OUT_DIR = SITE / ".well-known" / "agent-skills"

SCHEMA_URI = "https://schemas.agentskills.io/discovery/0.2.0/schema.json"
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
EXCLUDE_NAMES = {"__pycache__", ".DS_Store", ".pytest_cache"}
EXCLUDE_SUFFIX = {".pyc", ".pyo"}

try:
    import yaml
    HAVE_YAML = True
except ImportError:
    HAVE_YAML = False


def skill_dirs() -> list[Path]:
    """Every skill directory (contains SKILL.md), sorted by skill name."""
    out = []
    for cat in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        for d in sorted(p for p in cat.iterdir() if p.is_dir()):
            if (d / "SKILL.md").is_file():
                out.append(d)
    return sorted(out, key=lambda p: p.name)


def frontmatter(smd: Path) -> dict:
    text = smd.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(text)
    if not m:
        raise SystemExit(f"{smd}: no YAML frontmatter")
    if not HAVE_YAML:
        raise SystemExit("pyyaml missing: pip install pyyaml and rerun")
    data = yaml.safe_load(m.group(1))
    if not isinstance(data, dict):
        raise SystemExit(f"{smd}: frontmatter is not a mapping")
    return data


def collect_files(root: Path) -> list[Path]:
    """Skill files to publish, relative to the skill root."""
    files = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root)
        if any(part in EXCLUDE_NAMES for part in rel.parts):
            continue
        if p.suffix in EXCLUDE_SUFFIX:
            continue
        files.append(p)
    return files


def build_archive(skill_dir: Path, dest: Path) -> str:
    """Write a .tar.gz of the skill (files at archive root) and return its sha256."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz", format=tarfile.PAX_FORMAT) as tar:
        for p in collect_files(skill_dir):
            rel = p.relative_to(skill_dir)
            # Deterministic: fixed mtime/uid/gid/mode so digests are reproducible.
            info = tar.gettarinfo(str(p), arcname=str(rel).replace("\\", "/"))
            info.mtime = 0
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            info.mode = 0o755 if p.suffix == ".py" or p.name.endswith(".sh") else 0o644
            with p.open("rb") as fh:
                tar.addfile(info, fh)
    raw = buf.getvalue()
    dest.write_bytes(raw)
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def build_index(entries: list[dict]) -> dict:
    return {"$schema": SCHEMA_URI, "skills": entries}


def build() -> dict:
    entries = []
    for skill_dir in skill_dirs():
        fm = frontmatter(skill_dir / "SKILL.md")
        name = str(fm.get("name") or skill_dir.name)
        desc = " ".join(str(fm.get("description") or "").split())
        if not desc:
            raise SystemExit(f"{skill_dir}: empty description")
        archive = OUT_DIR / f"{name}.tar.gz"
        digest = build_archive(skill_dir, archive)
        entries.append({
            "name": name,
            "type": "archive",
            "description": desc,
            # Relative URL: resolved against the index.json location per RFC 3986.
            # A path-absolute "/.well-known/..." would resolve to the domain root,
            # which a GitHub project page cannot serve — and the skills CLI only
            # uses path-relative indexes when the source URL carries a path.
            "url": f"{name}.tar.gz",
            "digest": digest,
        })
    index = build_index(entries)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return index


def check() -> tuple[bool, str]:
    """Verify the published tree matches skills/ byte-for-byte."""
    if not OUT_DIR.is_dir():
        return False, "site/.well-known/agent-skills/ missing; run a build"
    idx_path = OUT_DIR / "index.json"
    if not idx_path.is_file():
        return False, "index.json missing"
    try:
        index = json.loads(idx_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return False, f"index.json is not valid JSON: {exc}"
    if index.get("$schema") != SCHEMA_URI:
        return False, f"index.json $schema is {index.get('$schema')!r}, expected {SCHEMA_URI!r}"
    listed = {e["name"]: e for e in index.get("skills", [])}

    expected = {d.name for d in skill_dirs()}
    if set(listed) != expected:
        only_idx = sorted(set(listed) - expected)
        only_src = sorted(expected - set(listed))
        return False, f"skill set mismatch (index-only: {only_idx}; source-only: {only_src})"

    for skill_dir in skill_dirs():
        fm = frontmatter(skill_dir / "SKILL.md")
        name = str(fm.get("name") or skill_dir.name)
        entry = listed[name]
        for field in ("name", "type", "description", "url", "digest"):
            if field not in entry:
                return False, f"{name}: index entry missing {field!r}"
        if entry["type"] not in ("skill-md", "archive"):
            return False, f"{name}: invalid type {entry['type']!r}"
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", entry["digest"]):
            return False, f"{name}: malformed digest {entry['digest']!r}"
        archive = OUT_DIR / f"{name}.tar.gz"
        if not archive.is_file():
            return False, f"{name}: archive missing"
        actual = "sha256:" + hashlib.sha256(archive.read_bytes()).hexdigest()
        if actual != entry["digest"]:
            return False, f"{name}: digest mismatch (index {entry['digest']}, file {actual})"
        # archive contents must match the skill directory
        with tarfile.open(archive, "r:gz") as tar:
            members = {m.name for m in tar.getmembers() if m.isfile()}
            if "SKILL.md" not in members:
                return False, f"{name}: archive has no SKILL.md at its root"
            if any(m.startswith("/") or ".." in Path(m).parts for m in members):
                return False, f"{name}: archive contains unsafe paths"
        src_files = {str(p.relative_to(skill_dir)).replace("\\", "/") for p in collect_files(skill_dir)}
        if src_files != members:
            missing = sorted(src_files - members)[:5]
            extra = sorted(members - src_files)[:5]
            return False, f"{name}: archive content mismatch (missing {missing}, extra {extra})"
    return True, ""


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="verify the published tree matches skills/ instead of building")
    args = ap.parse_args(argv)

    if args.check:
        ok, reason = check()
        if ok:
            print("well-known discovery index matches the skills/ single source")
            return 0
        print(f"well-known discovery index stale: {reason}", file=sys.stderr)
        print("Run python scripts/build-well-known.py locally, commit, then redeploy", file=sys.stderr)
        return 1

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    index = build()
    print(f"wrote {OUT_DIR.relative_to(REPO)}/index.json ({len(index['skills'])} skills)")
    for e in index["skills"]:
        print(f"  {e['name']:24s} {e['type']:8s} {e['digest'][:19]}...")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

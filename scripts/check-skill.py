#!/usr/bin/env python3
"""Validate every skills/<category>/<name>/SKILL.md against the Agent Skills open spec
(https://agentskills.io/specification) and repo conventions.

Checks:
  1. Frontmatter exists, starts at line 1, parses as YAML.
  2. Top-level keys are limited to the spec set: name, description, license,
     compatibility, metadata, allowed-tools. Anything else must live under metadata.
  3. name: 1-64 chars, [a-z0-9-], no leading/trailing/consecutive hyphens,
     equals parent directory name; not a reserved word (anthropic/claude).
  4. description: 1-1024 chars, non-empty, no XML tags, no CJK characters
     (repo-wide decision: pure-English descriptions).
  5. metadata: a mapping of string keys to scalar values (string/number/bool).
  6. allowed-tools: space-separated string (no commas), known tool names only.
  7. Whole frontmatter block contains no CJK (body may, after translation it
     should not either, but that is checked separately per skill).

Usage:
    python scripts/check-skill.py [skill_dir ...]     # no args = all skills
Exit code 0 = all pass; 1 = failures listed.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"

SPEC_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
RESERVED_NAME_WORDS = ("anthropic", "claude")
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff\u3000-\u303f\uff00-\uffef]")

# Tool names accepted in allowed-tools (Claude Code base tool pool + common
# aliases used across harnesses). Unknown names produce a warning, not error.
KNOWN_TOOLS = {
    "read", "write", "edit", "glob", "grep", "bash", "powershell",
    "websearch", "webfetch", "notebookedit", "askuserquestion", "todowrite",
    "mcp", "ls", "find", "multiedit",
}


def check_frontmatter(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    warnings: list[str] = []
    smd = skill_dir / "SKILL.md"
    if not smd.is_file():
        return [f"{skill_dir}: SKILL.md missing"]
    text = smd.read_text(encoding="utf-8")
    if not text.startswith("---"):
        errors.append("frontmatter must start at line 1 with ---")
        return errors
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        errors.append("frontmatter block not terminated (no closing ---)")
        return errors
    block = m.group(1)
    try:
        fm = yaml.safe_load(block)
    except yaml.YAMLError as exc:
        errors.append(f"frontmatter YAML parse error: {exc}")
        return errors
    if not isinstance(fm, dict):
        errors.append("frontmatter is not a YAML mapping")
        return errors

    ctx = skill_dir.relative_to(REPO).as_posix() if skill_dir.is_relative_to(REPO) else skill_dir.as_posix()
    rel = lambda msg: f"{ctx}: {msg}"  # noqa: E731

    # -- top-level field whitelist ------------------------------------------
    extra = sorted(set(fm) - SPEC_FIELDS)
    if extra:
        errors.append(rel(
            f"non-spec top-level field(s) {extra} — move them under metadata "
            f"(spec allows: {sorted(SPEC_FIELDS)})"
        ))

    # -- name ---------------------------------------------------------------
    name = fm.get("name")
    if not name:
        errors.append(rel("required field `name` missing"))
    elif not isinstance(name, str):
        errors.append(rel("`name` must be a string"))
    else:
        if not 1 <= len(name) <= 64:
            errors.append(rel(f"`name` length {len(name)} outside 1-64"))
        if not NAME_RE.match(name):
            errors.append(rel(f"`name` {name!r} must be lowercase alphanumerics/hyphens, "
                              "no leading/trailing/consecutive hyphens"))
        if any(w in name for w in RESERVED_NAME_WORDS):
            errors.append(rel(f"`name` contains reserved word (anthropic/claude)"))
        if name != skill_dir.name:
            errors.append(rel(f"`name` {name!r} != directory name {skill_dir.name!r}"))

    # -- description ---------------------------------------------------------
    desc = fm.get("description")
    if desc is None:
        errors.append(rel("required field `description` missing"))
    elif not isinstance(desc, str):
        errors.append(rel("`description` must be a string"))
    else:
        if not 1 <= len(desc) <= 1024:
            errors.append(rel(f"`description` length {len(desc)} outside 1-1024"))
        if re.search(r"<[a-zA-Z/][^>]*>", desc):
            errors.append(rel("`description` contains XML/HTML tags"))
        if CJK_RE.search(desc):
            errors.append(rel("`description` contains CJK characters (pure English required)"))

    # -- metadata ------------------------------------------------------------
    meta = fm.get("metadata")
    if meta is not None:
        if not isinstance(meta, dict):
            errors.append(rel("`metadata` must be a mapping"))
        else:
            for k, v in meta.items():
                if not isinstance(k, str):
                    errors.append(rel(f"metadata key {k!r} must be a string"))
                if isinstance(v, (dict, list)):
                    errors.append(rel(f"metadata.{k} must be scalar (string/number/bool), got {type(v).__name__}"))
                if isinstance(v, str) and CJK_RE.search(v):
                    warnings.append(rel(f"metadata.{k} contains CJK: {v!r} — consider translating"))

    # -- compatibility --------------------------------------------------------
    comp = fm.get("compatibility")
    if comp is not None:
        if not isinstance(comp, str):
            errors.append(rel("`compatibility` must be a string"))
        elif not 1 <= len(comp) <= 500:
            errors.append(rel(f"`compatibility` length {len(comp)} outside 1-500"))

    # -- allowed-tools ----------------------------------------------------------
    at = fm.get("allowed-tools")
    if at is not None:
        if isinstance(at, list):
            errors.append(rel("`allowed-tools` must be a space-separated string, not a YAML list"))
        elif not isinstance(at, str):
            errors.append(rel("`allowed-tools` must be string"))
        else:
            if "," in at:
                errors.append(rel(f"`allowed-tools` must be space-separated (found comma): {at!r}"))
            for t in at.split():
                if t.lower() not in KNOWN_TOOLS:
                    warnings.append(rel(f"allowed-tools entry {t!r} not in known-tool list (verify)"))

    # -- whole frontmatter CJK ---------------------------------------------------
    if CJK_RE.search(block):
        bad = sorted({ch for ch in block if CJK_RE.match(ch)})[:5]
        errors.append(rel(f"frontmatter contains CJK characters {bad} — translate to English"))

    # -- body sanity ---------------------------------------------------------
    body = text[m.end():]
    if CJK_RE.search(body):
        warnings.append(rel("SKILL.md body still contains CJK (must be fully translated)"))
    if len(body.splitlines()) > 500:
        warnings.append(rel(f"SKILL.md body is {len(body.splitlines())} lines (>500 recommended)"))

    for msg in warnings:
        print(f"WARN  {msg}")
    return errors


def default_skill_dirs() -> list[Path]:
    out = []
    for cat_dir in sorted(SKILLS_DIR.iterdir()):
        if not cat_dir.is_dir():
            continue
        for skill_dir in sorted(cat_dir.iterdir()):
            if (skill_dir / "SKILL.md").is_file():
                out.append(skill_dir)
    return out


def main(argv: list[str]) -> int:
    args = [Path(a).resolve() for a in argv]
    dirs = args or default_skill_dirs()
    # Tolerate repo-root-relative paths like skills/paper/x, and absolute paths
    # outside the repo (e.g. an installed copy under ~/.claude/skills).
    resolved = []
    for d in dirs:
        p = d if d.is_absolute() else (REPO / d)
        if p.is_dir():
            resolved.append(p)
    dirs = resolved
    if not dirs:
        print("no skill directories selected", file=sys.stderr)
        return 1
    failures = 0
    for d in dirs:
        errs = check_frontmatter(d)
        if errs:
            failures += 1
            for e in errs:
                print(f"FAIL  {e}")
        else:
            print(f"OK    {d.relative_to(REPO).as_posix() if d.is_relative_to(REPO) else d.as_posix()}")
    total = len(dirs)
    if failures:
        print(f"\n{failures}/{total} skill(s) failed validation")
        return 1
    print(f"\nall {total} skill(s) pass")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

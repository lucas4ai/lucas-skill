#!/usr/bin/env bash
# link-global.sh — sync into the global discovery layer
#   ~/.claude/skills/<name> -> <repo>/skills/<category>/<name>   (absolute paths)
# Recursively scans skills/ for directories containing SKILL.md (supports category subdirectories).
# Idempotent; supports --dry-run; errors out without overwriting on real-directory conflicts or links not owned by this repo;
# never removes unrelated skills in ~/.claude/skills.
# Exit code: 0 ok; 1 unresolved conflicts.
# Design basis: docs/superpowers/specs/2026-07-14-lucas-skill-workspace-design.md section 2
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"
GLOBAL_DIR="${HOME}/.claude/skills"
DRY_RUN=0
[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=1

say() { printf '%s\n' "$*"; }
err() { printf '[ERROR] %s\n' "$*" >&2; }

# Collect valid skills (recursive scan) as "name<TAB>relative-path"
valid=()
while IFS= read -r skillmd; do
  dir="$(dirname "$skillmd")"
  valid+=("$(basename "$dir")"$'\t'"${dir#"$REPO_ROOT"/}")
done < <(find "$SKILLS_DIR" -type f -name SKILL.md | sort)

mkdir -p "$GLOBAL_DIR"

# Handle only this repo's valid skills; never touch unrelated global skills
rc=0
for entry in "${valid[@]+"${valid[@]}"}"; do
  name="${entry%%$'\t'*}"
  rel="${entry#*$'\t'}"
  target="$GLOBAL_DIR/$name"
  want="$REPO_ROOT/$rel"            # absolute path
  if [[ -L "$target" && "$(readlink "$target")" == "$want" ]]; then
    say "ok     $name"
    continue
  fi
  if [[ -L "$target" ]]; then
    cur="$(readlink "$target")"
    if [[ "$cur" == "$REPO_ROOT"/skills/* ]]; then
      # points into this repo but to the wrong path (e.g. after a repo move) -> rebuild
      if (( DRY_RUN )); then say "[dry-run] fix    $name (wrong repo link -> $want)"
      else rm -f "$target"; ln -s "$want" "$target"; say "fix    $name (wrong repo link -> rebuilt)"; fi
    else
      err "skip   $name: a global symlink to $cur already exists, likely not from this repo; not overwriting"
      rc=1
    fi
    continue
  fi
  if [[ -e "$target" ]]; then
    err "skip   $name: $target is a real directory (not a symlink); not overwriting, resolve manually"
    rc=1
    continue
  fi
  if (( DRY_RUN )); then say "[dry-run] link   $name → $want"
  else ln -s "$want" "$target"; say "link   $name → $want"; fi
done

# Dangling links pointing into this repo (source deleted) -> warn only (never auto-delete, to protect the user's other global skills)
for link in "$GLOBAL_DIR"/*; do
  [[ -L "$link" ]] || continue
  cur="$(readlink "$link")"
  [[ "$cur" == "$REPO_ROOT"/skills/* ]] || continue
  [[ -e "$link" ]] && continue
  err "warn   $(basename "$link"): link into this repo is dangling (source deleted); not auto-removed, resolve manually"
done

shopt -u nullglob
exit $rc

#!/usr/bin/env bash
# link-project.sh — rebuild the project-level discovery layer
#   .claude/skills/<name> -> ../../skills/<category>/<name>   (relative paths, survive repo moves)
# Recursively scans skills/ for directories containing SKILL.md (supports the paper/writing/research/dev/patent/meta category layout).
# Idempotent; supports --dry-run; errors out without overwriting on real-directory conflicts.
# Exit code: 0 ok; 1 unresolved real-directory conflicts.
# Design basis: docs/superpowers/specs/2026-07-14-lucas-skill-workspace-design.md section 2
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"
DISCOVER_DIR="$REPO_ROOT/.claude/skills"
DRY_RUN=0
[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=1

say() { printf '%s\n' "$*"; }
err() { printf '[ERROR] %s\n' "$*" >&2; }

# Collect valid skills (recursive scan of directories containing SKILL.md) as "name<TAB>relative-path"
valid=()
while IFS= read -r skillmd; do
  dir="$(dirname "$skillmd")"
  valid+=("$(basename "$dir")"$'\t'"${dir#"$REPO_ROOT"/}")
done < <(find "$SKILLS_DIR" -type f -name SKILL.md | sort)

mkdir -p "$DISCOVER_DIR"

# 1) Prune dangling links: symlinks in the discovery layer whose source no longer exists
for link in "$DISCOVER_DIR"/*; do
  [[ -L "$link" ]] || continue
  if [[ ! -e "$link" ]]; then
    name="$(basename "$link")"
    if (( DRY_RUN )); then say "[dry-run] prune  .claude/skills/$name (source missing)"
    else rm -f "$link"; say "prune  $name (source missing)"; fi
  fi
done

# 2) Ensure the correct symlink for every valid skill
rc=0
for entry in "${valid[@]+"${valid[@]}"}"; do
  name="${entry%%$'\t'*}"
  rel="${entry#*$'\t'}"
  target="$DISCOVER_DIR/$name"
  want="../../$rel"
  if [[ -L "$target" && "$(readlink "$target")" == "$want" ]]; then
    say "ok     $name"
    continue
  fi
  if [[ -L "$target" ]]; then
    if (( DRY_RUN )); then say "[dry-run] fix    .claude/skills/$name (wrong link -> $want)"
    else rm -f "$target"; ln -s "$want" "$target"; say "fix    $name (wrong link -> rebuilt)"; fi
    continue
  fi
  if [[ -e "$target" ]]; then
    err "skip   $name: $target is a real directory (not a symlink); not overwriting, resolve manually"
    rc=1
    continue
  fi
  if (( DRY_RUN )); then say "[dry-run] link   .claude/skills/$name → $want"
  else ln -s "$want" "$target"; say "link   $name → $want"; fi
done

shopt -u nullglob
(( rc != 0 )) && err "unresolved real-directory conflicts remain."
exit $rc

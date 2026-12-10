#!/usr/bin/env bash
# install.sh — lucas-skill one-line install: download skills from GitHub (real copies) into the Claude Code personal skills directory
#
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/lucas4ai/lucas-skill/main/scripts/install.sh | bash
#   curl -fsSL https://raw.githubusercontent.com/lucas4ai/lucas-skill/main/scripts/install.sh | bash -s -- lucas-paper-read lucas-paper-blog
#   bash install.sh <skill-name>...    # run locally
#
# Behavior: shallow-clone the repo to a temp dir -> copy skills/<category>/<name>/ as real directories into ~/.claude/skills/<name>/
#   * No symlinks, no Developer Mode / admin rights (on Windows just run inside Git Bash)
#   * Rerunning = update (whole-directory replacement; existing symlinks are safely replaced by real copies)
#   * Custom destination: CLAUDE_SKILLS_DIR=/path bash install.sh
set -euo pipefail

REPO="lucas4ai/lucas-skill"
BRANCH="main"
DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"

say() { printf '%s\n' "$*"; }
die() { printf '[ERROR] %s\n' "$*" >&2; exit 1; }

command -v git >/dev/null 2>&1 || die "git required (on Windows run inside Git Bash / WSL)"
command -v curl >/dev/null 2>&1 || command -v wget >/dev/null 2>&1 || true

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

say "▸ cloning $REPO (shallow)..."
git clone --quiet --depth 1 -b "$BRANCH" "https://github.com/$REPO" "$TMP/repo" || die "clone failed: check network or repo name"

# Collect available skill names (skills/<category>/<name>/ containing SKILL.md)
AVAILABLE="$(find "$TMP/repo/skills" -type f -name SKILL.md -exec dirname {} \; | while IFS= read -r d; do basename "$d"; done | sort)"
[ -n "$AVAILABLE" ] || die "no SKILL.md found in the repo"

if (($#)); then
  WANT=("$@")
  for name in "${WANT[@]}"; do
    grep -qx "$name" <<<"$AVAILABLE" || die "unknown skill: $name (available: $(echo "$AVAILABLE" | tr '\n' ' '))"
  done
else
  # shellcheck disable=SC2207
  WANT=($(echo "$AVAILABLE"))
fi

mkdir -p "$DEST"
installed=0
for name in "${WANT[@]}"; do
  src="$(find "$TMP/repo/skills" -type f -name SKILL.md -exec dirname {} \; | grep "/$name\$" | head -1)"
  rm -rf "$DEST/$name"
  cp -R "$src" "$DEST/$name"
  say "  install  $name"
  installed=$((installed + 1))
done

say ""
say "✔ done: $installed skill(s) -> $DEST"
say "  verify: start a fresh Claude Code session, type /${WANT[0]} or trigger naturally (e.g. 'deep-read this paper')"
say "  update: rerun this script for a whole-directory refresh"

# Post-install validation: every installed skill must satisfy the Agent Skills spec.
if [ -f "$TMP/repo/scripts/check-skill.py" ]; then
  bad=0
  for name in "${WANT[@]}"; do
    python "$TMP/repo/scripts/check-skill.py" "$DEST/$name" >/dev/null 2>&1 || bad=$((bad + 1))
  done
  if [ "$bad" -ne 0 ]; then
    say "[WARN] $bad installed skill(s) failed the Agent Skills spec check:"
    for name in "${WANT[@]}"; do
      python "$TMP/repo/scripts/check-skill.py" "$DEST/$name" 2>&1 | grep -E '^FAIL' || true
    done
  else
    say "  check: all installed skill(s) pass the Agent Skills spec"
  fi
fi

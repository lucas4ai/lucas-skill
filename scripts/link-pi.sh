#!/usr/bin/env bash
# link-pi.sh — register the repo's skills/ as a pi skill source (zero-maintenance: new skills are auto-discovered)
#   appends to the skills array of $PI_AGENT_DIR/settings.json (default ~/.pi/agent/settings.json)
#   config-only: no copies, no per-skill links; automatically backs up settings.json.bak-<timestamp> before rewriting
# Idempotent; supports --dry-run; rerunning never duplicates entries.
set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"
AGENT_DIR="${PI_AGENT_DIR:-$HOME/.pi/agent}"
SETTINGS="$AGENT_DIR/settings.json"
DRY_RUN=0
[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=1

if [[ ! -d "$SKILLS_DIR" ]]; then
  echo "[ERROR] $SKILLS_DIR not found" >&2
  exit 1
fi

# Convert to a Windows absolute path (pi runs natively on Windows; backslash paths are the most robust)
if command -v cygpath >/dev/null 2>&1; then
  SKILLS_ABS="$(cygpath -w "$SKILLS_DIR")"
else
  SKILLS_ABS="$SKILLS_DIR"
fi

python - "$SETTINGS" "$SKILLS_ABS" "$DRY_RUN" <<'PY'
import json, os, shutil, sys, time

settings_path, skill_src, dry = sys.argv[1], sys.argv[2], sys.argv[3] == "1"
norm = lambda p: os.path.normcase(os.path.abspath(p))

data = {}
if os.path.exists(settings_path):
    with open(settings_path, encoding="utf-8") as f:
        data = json.load(f)

skills = data.get("skills")
if not isinstance(skills, list):
    skills = []
    data["skills"] = skills

# Compare only after applying exclusions (-path / !pattern), so excluded entries are not misjudged as registered
registered = [s for s in skills if isinstance(s, str) and not s.startswith(("-", "!", "+"))]
already = any(norm(s) == norm(skill_src) for s in registered)

if already:
    print(f"ok     settings.skills already contains {skill_src}")
    sys.exit(0)

if dry:
    print(f"[dry-run] would add to settings.skills: {skill_src}")
    sys.exit(0)

os.makedirs(os.path.dirname(settings_path) or ".", exist_ok=True)
if os.path.exists(settings_path):
    backup = f"{settings_path}.bak-{time.strftime('%Y%m%d%H%M%S')}"
    shutil.copy2(settings_path, backup)
    print(f"backup {os.path.basename(backup)}")

skills.append(skill_src)
with open(settings_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(f"add    settings.skills += {skill_src}")
PY
rc=$?

echo ""
echo "settings：$SETTINGS"
echo "pi recursively scans that directory for every skill containing SKILL.md; new skills need no rerun of this script."
echo "Take effect via /reload inside pi or a fresh session; verify with /skill:<name>."
exit $rc

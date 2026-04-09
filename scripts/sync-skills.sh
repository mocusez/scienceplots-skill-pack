#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CANONICAL="$ROOT_DIR/skills/scienceplots"

if [[ ! -f "$CANONICAL/SKILL.md" ]]; then
  echo "Canonical skill not found: $CANONICAL/SKILL.md" >&2
  exit 1
fi

sync_target() {
  local target="$1"
  rm -rf "$target"
  mkdir -p "$(dirname "$target")"
  cp -R "$CANONICAL" "$target"
}

sync_target "$ROOT_DIR/.github/skills/scienceplots"
sync_target "$ROOT_DIR/.agents/skills/scienceplots"
sync_target "$ROOT_DIR/.claude/skills/scienceplots"

echo "Synced scienceplots skill to .github/.agents/.claude"

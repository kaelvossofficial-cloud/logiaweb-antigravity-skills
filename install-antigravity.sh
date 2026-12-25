#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"

if [ ! -d "$SKILLS_DIR" ] || [ -z "$(ls -A "$SKILLS_DIR" 2>/dev/null)" ]; then
  echo "Syncing upstream skills into ./skills first..."
  python3 "$REPO_ROOT/scripts/sync_skills.py"
fi

if [ "${1:-}" = "--global" ]; then
  DEST="$HOME/.gemini/config/skills"
elif [ -n "${1:-}" ]; then
  DEST="$1"
else
  DEST="$(pwd)/.agents/skills"
fi

mkdir -p "$DEST"
COUNT=0
for dir in "$SKILLS_DIR"/*/; do
  [ -d "$dir" ] || continue
  name="$(basename "$dir")"
  rm -rf "$DEST/$name"
  cp -R "$dir" "$DEST/$name"
  COUNT=$((COUNT + 1))
done

echo "Installed $COUNT Antigravity skills into: $DEST"
echo "Restart Antigravity or run '/skills reload' in Antigravity CLI to activate."

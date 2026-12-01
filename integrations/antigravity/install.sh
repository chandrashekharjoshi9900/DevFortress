#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
SKILLS_SRC="$REPO_ROOT/.agents/skills"

if [[ "${1:-}" == "--global" ]]; then
  DEST="${HOME}/.gemini/config/skills"
elif [[ -n "${1:-}" ]]; then
  DEST="${1}/.agents/skills"
else
  echo "Usage: $0 <target-project-dir> | --global" >&2
  exit 1
fi

mkdir -p "$DEST"
cp -R "$SKILLS_SRC/"* "$DEST/"
echo "Installed DevFortress skills to $DEST"

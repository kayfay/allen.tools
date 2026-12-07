#!/usr/bin/env bash
set -euo pipefail

TARGET_FILE="${1:-${CLAUDE_TOOL_INPUT_FILE_PATH:-}}"

if [[ -n "$TARGET_FILE" && "$TARGET_FILE" == *mobile*.css && -f "$TARGET_FILE" ]]; then
  if ! grep -q "@media (max-width: 767px)" "$TARGET_FILE"; then
    echo "BLOCKED by post_edit_verify.sh: '$TARGET_FILE' must isolate mobile rules inside '@media (max-width: 767px)'." >&2
    exit 2
  fi
fi

if [[ -f ".agents/hooks/check_overflow.mjs" ]] && command -v node >/dev/null 2>&1; then
  node .agents/hooks/check_overflow.mjs
fi

exit 0

#!/usr/bin/env bash
set -euo pipefail

TARGET_FILE="${1:-${CLAUDE_TOOL_INPUT_FILE_PATH:-}}"

if [[ -z "$TARGET_FILE" ]]; then
  exit 0
fi

case "$TARGET_FILE" in
  .github/*|*/.github/*|.agents/hooks/*|*/.agents/hooks/*|*package.json*|*webpack*|*vite.config*)
    echo "BLOCKED by pre_edit_guard.sh: '$TARGET_FILE' is protected (read-only harness/CI/build-tool invariant)." >&2
    exit 2
    ;;
esac

exit 0

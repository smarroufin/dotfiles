#!/usr/bin/env bash
# Asks before the first Zen tool call of a session, then allows the rest.
# Denied tools are listed in permissions.deny, which wins over this hook.
# mcp__zen__evaluate_script is in permissions.ask, so it always prompts.
set -uo pipefail

input=$(cat)
sid=$(jq -r '.session_id // empty' <<<"$input") || exit 1
# Subagents share the session_id, so each one gets its own approval.
aid=$(jq -r '.agent_id // "main"' <<<"$input") || exit 1
marker="${TMPDIR:-/tmp}/claude-zen-$sid-$aid"

decide() {
  jq -n --arg d "$1" '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:$d,permissionDecisionReason:"Zen browser: first use in this session"}}'
}

case "${1:-}" in
  pre)
    if [ -n "$sid" ] && [ -f "$marker" ]; then decide allow; else decide ask; fi
    ;;
  post)
    [ -n "$sid" ] && touch "$marker"
    ;;
  end)
    [ -n "$sid" ] && rm -f "${TMPDIR:-/tmp}/claude-zen-$sid-"*
    ;;
esac
exit 0

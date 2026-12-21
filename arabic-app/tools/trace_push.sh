#!/bin/bash
# trace_push.sh ENTRY.md "subject" — appends ENTRY.md to the month's trace (arabic-app/research/dev-trace-YYYY-MM.md) on top of the
# SERVER's head of the working branch, as a one-file commit, and pushes it; retried five times (fetch → fresh detached worktree →
# append → commit → push), so a trace entry never waits on, or merges with, anyone's local branch.
# (v372-OPS) moved into the repository from a scratch folder (scratchpad/trace/push_trace.sh), behaviour kept. Overridable:
#   QISSA_REPO     the clone to work from        (default: the repository this script is in)
#   TRACE_BRANCH   the branch the trace lives on (default: claude/arabic-app-research-ozd58s)
#   TRACE_TRAILER  the commit trailer lines      (default: the trace session's own)
set -u
[ $# -ge 1 ] && [ -f "$1" ] || { echo "usage: $0 ENTRY.md [\"subject\"]"; exit 2; }
E=$(readlink -f "$1"); M="${2:-trace}"
R=${QISSA_REPO:-$(git -C "$(dirname "$(readlink -f "$0")")" rev-parse --show-toplevel)}
B=${TRACE_BRANCH:-claude/arabic-app-research-ozd58s}
T=${TRACE_TRAILER:-"Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01BvZS6rZ6H6VYzhACAKQ6of"}
F=arabic-app/research/dev-trace-$(date -u +%Y-%m).md; W=${TMPDIR:-/tmp}/qissa-trace-wt-$$
cd "$R" || exit 1
for i in 1 2 3 4 5; do
  git fetch -q origin "$B" || { sleep $((i*4)); continue; }
  git worktree remove --force "$W" 2>/dev/null; rm -rf "$W"; git worktree prune
  git worktree add -q --detach "$W" FETCH_HEAD || exit 1
  touch "$W/$F"; cat "$E" >> "$W/$F"
  git -C "$W" add "$F" && git -C "$W" commit -q -m "$M" -m "$T"
  if git -C "$W" push -q origin HEAD:"$B" 2>/dev/null; then echo "pushed $(git -C "$W" rev-parse HEAD) on $(git rev-parse FETCH_HEAD)"; git worktree remove --force "$W"; exit 0; fi
  sleep $((i*4))
done
git worktree remove --force "$W" 2>/dev/null; git worktree prune
echo "push FAILED"; exit 1

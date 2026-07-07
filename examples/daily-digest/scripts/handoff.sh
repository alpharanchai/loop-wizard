#!/usr/bin/env bash
set -euo pipefail
# Handoff — one isolated worktree per finding (Move 2 of 5).
# Physical isolation is the antidote to the Tangled Loop: several agents editing the
# same files, and merge day turns into archaeology. One worktree per finding = agents
# physically separated.

# change: set MAX_PARALLEL to how many results you can HONESTLY review,
# not how many your machine can run.
MAX_PARALLEL=3
STATE="state/compile-the-ranch-daily-digest-and-publi.md"

# change: parsing to match your actual state.md columns
findings=$(awk -F'|' 'NR>2 && $5 ~ /open|fixing/ {print $2}' "$STATE" | head -n "$MAX_PARALLEL")

for finding in $findings; do
  slug=$(echo "$finding" | tr ' ' '-' | tr -cd '[:alnum:]-')

  # the key line: physical isolation per agent
  git worktree add "../wt-$slug" -b "fix/$slug"

  # goal = the stop condition the evaluator (Move 3) will judge.
  # `your_agent` = whatever runtime you use (claude, codex, your own harness).
  your_agent --worktree "../wt-$slug" \
    --goal "today's daily/YYYY-MM-DD.md exists AND its mp3 is in the RSS feed with today's pubDate" \
    "draft a fix for: $finding" &
done

wait  # let all parallel agents finish

# Closing rule: agents NEVER auto-merge. Worktrees wait for the human gate (Move 5).
# Main is the landing strip for human review, not the agents' desk.
echo "All worktrees ready for review:"
git worktree list

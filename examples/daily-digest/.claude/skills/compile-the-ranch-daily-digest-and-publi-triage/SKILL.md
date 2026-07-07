---
name: compile-the-ranch-daily-digest-and-publi-triage
trigger: invoked by scheduled automation
---

# Discovery — the loop decides its own work (Move 1 of 5)

> The single most important rule: the loop must CHOOSE what to do, not receive a list.
> If you still hand it the work every morning, you automated the doing but not the choosing —
> and choosing is the expensive part.

## Read (discovery inputs — swap for sources YOUR project actually has)
List concrete sources, down to the actual command. "Read the context" is not a source.
- CI runs that failed since the last run        # e.g. gh run list --status failure
- issues / tasks opened in the last 24h         # e.g. gh issue list --search "created:>=<date>"
- commits merged since yesterday                # e.g. git log --since=yesterday
- the previous ./state/compile-the-ranch-daily-digest-and-publi.md         # the yesterday -> today handoff

## Judge (the ceiling of the whole loop — let it pick; do NOT hand it a list)
Goal this loop serves: Compile the Ranch daily digest and publish it as a subscribable podcast
For each candidate, decide on its own:
- is it actionable NOW, or noise?
- does it block progress toward the goal? -> priority = P0
- is it already tracked / in flight? -> skip
Keep only what is worth an isolated worktree TODAY. If this section picks garbage,
the other four moves spin on worthless work.

## Write (persistence — land it in markdown, not chat)
Append to ./state/compile-the-ranch-daily-digest-and-publi.md:
| finding | source | priority | status |
Commit the file so tomorrow's run can read it.

## Handoff (prep for Move 2)
For each kept finding, emit a task line:
  worktree=fix/<slug>
  goal=today's daily/YYYY-MM-DD.md exists AND its mp3 is in the RSS feed with today's pubDate

## Stop (the ONE non-boilerplate section — think hard here)
The loop does everything this skill says, and ONLY what it says. If you don't write a red line, it won't exist.
- Forbidden (never do): publishing to X, any trading system, the live trading system
- Human approval required for: none (internal only)
- Anything you are less than confident about -> ./inbox/ for a human. NOT an autonomous action.

---
name: {{goal_slug}}-triage
description: Discovery — the loop picks its own work toward the mission, instead of being handed it every morning.
version: 0.1.0
---

# {{goal_slug}}-triage — pick the work (Move 1 of 5: Discovery)

Mission: {{goal}}

## Procedure
1. Read `{{memory_path}}` — what was done, what failed, what's queued.
2. Survey the current state of the target (within scope: may touch {{may_touch}}; read only {{read_only}}).
3. List candidate units of work. Score each: impact toward the done-condition, effort, risk.
4. Pick exactly ONE — the highest impact-per-effort that stays inside the boundaries.
5. State the pick and the expected observable result BEFORE doing it (so the review skill has a prediction to grade against).

## Stop
- Done-condition already met ({{done_check}}) → report success, do nothing else.
- No candidate work inside the boundaries → park and report; do NOT widen scope to stay busy.
- A budget ceiling is hit → {{budget_on_exhaust}}.

# Capability audit — are all six installed?

A loop is complete only when all six capabilities exist. The names differ per runtime; the
capability is what matters. The question was never "which vendor" — it's "are all six installed."

| Capability | What it does | Claude Code | Codex | In this scaffold |
|---|---|---|---|---|
| Scheduling | run itself on a trigger | `/loop`, worker | Automations tab | `.github/workflows/compile-the-ranch-daily-digest-and-publi.yml` |
| Run-to-condition | stop when a fresh judge says done | `/goal` | rerun + judge | `GOAL.md` + `done_check` |
| Parallel isolation | one workspace per task | `--worktree` | background worktree | `scripts/handoff.sh` |
| Sub-agents | a separate evaluator | `.claude/agents/` | `.codex/agents/` | `.claude/agents/reviewer.md` |
| External connect | open PRs / update tickets | MCP + plugins | MCP connector | `.mcp/connectors.json` |
| Runs machine-off | cloud, laptop closed | Cloud routines | cloud | GitHub Actions cron |

## The five moves (every turn runs all five — cut one and the loop won't go anywhere)
1. **Discovery** — `SKILL.md` decides today's work (not you). Prevents the *Blind Loop*.
2. **Handoff** — worktree per finding, capped parallelism. Prevents the *Tangled Loop*.
3. **Verification** — a SEPARATE skeptical evaluator says no. Prevents the *Nodding Loop*.
4. **Persistence** — state to disk + connectors. Prevents the *Amnesiac Loop*.
5. **Scheduling** — cron + caps + human door. Prevents the *Manual Loop*.

## The four silent debts — audit before the first solo run (none of them trip an alarm)
- [ ] **Verification debt** — my evaluator has actually REJECTED something recently; it's not decoration.
- [ ] **Comprehension rot** — I read one sample output a day and can explain what changed and why.
- [ ] **Cognitive surrender** — I still say "this is wrong" when it is.
- [ ] **Token blowout** — my caps were set BEFORE the first run, not after the first bill.

> A loop is a faithful multiplier: bring understanding, it amplifies understanding; bring
> laziness, it amplifies laziness. Build it like someone who intends to stay the engineer —
> not just the person who presses go.

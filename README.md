<div align="center">

![Merlin's Loop](assets/banner.png)

**The universal loop engine.** One short interview → a complete, guard-railed agent loop for *any* runtime — Claude, GPT, Gemini, a local model, a [Hermes agent](https://github.com/NousResearch/hermes-agent), or your own harness.

[![license](https://img.shields.io/badge/license-MIT-3DF0FF?style=flat-square)](LICENSE)
![python](https://img.shields.io/badge/CLI-Python%203-3DF0FF?style=flat-square)
![deps](https://img.shields.io/badge/dependencies-zero-3DF0FF?style=flat-square)
![web](https://img.shields.io/badge/web%20app-runs%20in%20your%20browser-FF8A3D?style=flat-square)
![loop-engineering](https://img.shields.io/badge/implements-Loop%20Engineering-FF8A3D?style=flat-square)

[**Try the live demo →**](https://alpharanchai.com/loop/) &nbsp;·&nbsp; [Quickstart](#quickstart) &nbsp;·&nbsp; [What it generates](#what-it-generates) &nbsp;·&nbsp; [The 5 diseases it prevents](#the-five-diseases-it-prevents)

</div>

---

> "You shouldn't be prompting coding agents anymore. You should be designing **loops** that prompt your agents." — the idea that started *Loop Engineering*.

The hard part of a loop was never the prompt. It's the guardrails: a done-condition a machine can check — *typed*, so you know whether a command, a judge model, or a human verifies it — budgets that stop a runaway, a reviewer that isn't the author (a **different model family**, or it grades its own homework), memory that survives a context flush, and a human door you can't accidentally weld shut. **Merlin's Loop asks you one short interview and writes all of it** — the prompt *and* the scaffold that makes it safe to run itself.

Merlin's Loop is a free, open-source **agent loop generator**: it builds the **stop condition** (also called a **done condition**) every autonomous agent loop needs, plus the full set of **autonomous agent guardrails** — budgets, a forbidden list, and a human approval gate — so the loop can't run away.

## What is Loop Engineering?

Loop Engineering is the practice of designing the **loop**, not just the prompt: a typed **done condition**, hard budgets, a forbidden list, a reviewer that isn't the author, and a human approval gate. Merlin's Loop is a generator that writes all five moves for you, for any agent runtime — Claude, GPT, Gemini, a local model, or a [Hermes agent](https://github.com/NousResearch/hermes-agent).

Two ways to use it, same engine:

| | |
|---|---|
| **Web app** — zero install, runs entirely in your browser, nothing leaves the page | **CLI** — `loop_wizard.py`, no dependencies beyond Python 3 |

<div align="center">
<img src="assets/screenshot-loop.png" width="49%" alt="Single-loop mode: interview on the left, live-generated loop on the right"/>
<img src="assets/screenshot-scaffold.png" width="49%" alt="Full-scaffold mode: the complete 6-capability file tree, downloadable as a zip"/>

<img src="assets/walkthrough.gif" width="85%" alt="15-second tour: the scaffold builds live, then flips to an installable hermes-agent profile"/>

*Fill the interview, flip to scaffold, pick your runtime — [full 47-second walkthrough (mp4)](https://github.com/alpharanchai/merlins-loop/releases/download/v0.3/merlins-loop-walkthrough.mp4)*
</div>

## Quickstart

**Web** — open [`web/index.html`](web/index.html) in any browser (or [the live demo](https://alpharanchai.com/loop/)). Answer the interview, watch the loop build live, copy or download.

**CLI** — interview mode:

```bash
python3 loop_wizard.py
```

Non-interactive, straight to the full scaffold:

```bash
python3 loop_wizard.py --from answers.json --scaffold --out my-loop/
```

Or start from a ready-made pattern:

```bash
python3 loop_wizard.py --template security-scan --scaffold --out my-loop/
```

## What it generates

Every run emits the **loop prompt** (in your chosen format), a machine-readable **`objectives.json`**, and an operator **`RUNBOOK.md`**. Add `--scaffold` (or flip the **Full scaffold** toggle in the web app) and you get a complete, runnable Loop-Engineering setup — the five moves, all six capabilities:

| File | Move / capability | Prevents |
|---|---|---|
| `.claude/skills/<slug>-triage/SKILL.md` | **1 · Discovery** — the loop picks its own work | the *Blind Loop* |
| `scripts/handoff.sh` | **2 · Handoff** — one git worktree per finding, capped parallelism | the *Tangled Loop* |
| `.claude/agents/reviewer.md` | **3 · Verification** — a *separate*, default-skeptical evaluator | the *Nodding Loop* |
| `state/<slug>.md` + `.mcp/connectors.json` | **4 · Persistence** — memory on disk; PASS → draft PR, REJECT → ticket | the *Amnesiac Loop* |
| `.github/workflows/<slug>.yml` | **5 · Scheduling** — cron + three caps + a human gate | the *Manual Loop* |
| `GOAL.md` · `CAPABILITIES.md` | run-to-condition stop · the 6-capability audit + the 4 debts | drift & runaway spend |

In the web app, **Download all (.zip)** hands you the whole tree in one click.

## Output formats

Pick the shape that fits your runtime — the guardrails are identical across all five:

- **`goal`** — goal-oriented loop (Markdown), drop-in for any agent
- **`continuous`** — continuous / scheduled loop (Markdown)
- **`yaml`** — portable profile + a scheduler-agnostic run line
- **`spec`** — portable Generate / Evaluate / Remember / Schedule specification
- **`hermes`** — SOUL.md-shaped loop for [hermes-agent](https://github.com/NousResearch/hermes-agent); with `--scaffold` it becomes a complete **profile distribution** (manifest, SOUL, triage + review skills, cron job) that anyone installs with `hermes profile install <your-repo-url>`

## Pattern templates

Five ready-made loops — prefilled answers you can run as-is or tweak with `--from`:

| Template | The loop |
|---|---|
| `security-scan` | read-only sweep for secrets/PII/vulns → triaged findings report |
| `code-review` | diff review vs base branch → severity-rated findings with failure scenarios |
| `bug-hunt` | reproduce → fix root cause → prove with a before/after failing test |
| `docs-sync` | find doc/code drift → fix docs, never bend code to match docs |
| `research-synthesis` | sources → cited report, every claim traceable |

```bash
python3 loop_wizard.py --template code-review --dialect hermes --scaffold --out review-agent/
```

## The one rule Merlin won't break

**No loop without a checkable done-condition.** If you can't say how a machine verifies "finished," the wizard refuses to emit — because a loop with no stop condition doesn't stop. It's the single most important guardrail, and it's not optional.

And the done-condition is **typed**: every loop declares whether it's verified by a **command** (a script returns pass/fail), a **judge** (a separate model scores a rubric), or a **human** (a person signs off) — and which model does the reviewing. Merlin recommends a *different model family* than the worker, because an author asked to grade its own homework passes itself.

## The five diseases it prevents

Loop Engineering names the ways a loop rots — Merlin bakes the antidote into every scaffold:

1. **Blind Loop** — you still hand it the work every morning. *Fix: the loop's `SKILL.md` chooses its own work.*
2. **Tangled Loop** — parallel agents collide in the same files. *Fix: one worktree per task.*
3. **Nodding Loop** — the agent grades its own homework and always passes. *Fix: a separate, skeptical evaluator.*
4. **Amnesiac Loop** — every run starts from zero. *Fix: state on disk, not context.*
5. **Manual Loop** — beautiful loop, no trigger; a script you ran once. *Fix: cron + caps + a human door.*

## Examples

Real loops in [`examples/`](examples/) — pass any of them with `--from`:

- [`examples/benchmark/`](examples/benchmark) — a local-vs-cloud benchmark + draft loop (`goal` format); approval gate and forbidden-actions carried through automatically
- [`examples/daily-digest/`](examples/daily-digest) — a daily digest cron (`yaml` format) generated **with `--scaffold`**, so you can browse a complete 6-capability tree without running anything

## Credits & prior art

Merlin's Loop implements the **Loop Engineering** framework — the "5 moves, 6 capabilities, one door that says no" articulation of a practice named by Peter Steinberger, Boris Cherny, Addy Osmani, and mapped by Andrew Ng, with the adversarial-evaluator insight from Anthropic's Prithvi Rajasekaran. The portable Generate/Evaluate/Remember/Schedule shape and the typed verification (command / judge / human, cross-model reviewer) follow **[Looper](https://github.com/ksimback/looper)** by @KSimback.

Built by [Alpha Ranch](https://github.com/alpharanchai).

## License

MIT — see [LICENSE](LICENSE).

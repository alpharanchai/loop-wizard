# Loop Wizard

Loop Wizard is a Python CLI tool designed to generate robust, guard-railed agent loops from a concise 8-question interview. It helps you define clear objectives, set practical constraints, and establish sensible budgets for autonomous agents.

## What it is

The Loop Wizard takes your answers to a set of critical questions and outputs:
*   **`objectives.json`**: A structured JSON file detailing your agent's goal, done-condition, constraints, budgets, and human gates.
*   **`RUNBOOK.md`**: A markdown file outlining the operational plan for your agent.
*   **`loop.<dialect>.md`** (or `.txt` for `loop-spec`): A ready-to-paste agent loop tailored to your chosen dialect (e.g., Claude Goal, Claude Loop, Hermes Cron, or a portable Loop Spec).

## Why it exists

Hand-written agent loops often suffer from common pitfalls:
*   **Undefined Done Conditions**: Agents can run indefinitely without a clear success metric.
*   **Forgotten Budgets**: Resource consumption (iterations, tokens, wall-time) can spiral out of control.
*   **Drift and Scope Creep**: Agents may deviate from their original intent without explicit guardrails.
*   **Lack of Human Oversight**: Critical decisions might be made autonomously without necessary approvals.

Loop Wizard addresses these issues by systematically incorporating a "guardrail battery" into every generated loop:

*   **Checkable Done-Condition Refusal**: Ensures a concrete, verifiable done-condition is defined, refusing to proceed if it's empty.
*   **Budgets with Park-and-Report**: Implements limits on iterations, tokens, and wall-time, with a defined action (e.g., "park and report") upon exhaustion.
*   **Heartbeat & Watchdog**: (Implicit in generated loops) Encourages regular progress reporting and external monitoring.
*   **Forbidden Actions**: Explicitly lists actions the agent must *never* take.
*   **Approval Gates**: Defines points where human review or approval is required.
*   **Grade-Last-Iteration Preamble**: Prompts the agent to self-assess its previous step before proceeding.
*   **Anti-Drift Objectives Re-read**: Reminds the agent to periodically review its core objectives and constraints.

## Installation

Currently, Loop Wizard is run directly:

```bash
python3 loop_wizard.py
```

(Future plans include `pipx` packaging for easier global installation.)

## Usage

### Interactive Mode (Default)

Run without arguments to be guided through the 8-question interview:

```bash
python3 loop_wizard.py
```

### From a JSON File

Provide answers from a pre-filled JSON file:

```bash
python3 loop_wizard.py --from answers.json --dialect claude-goal --out loop-out/
```

### List Agent Questions

Get a JSON list of all questions the agent asks:

```bash
python3 loop_wizard.py --agent
```

### Arguments

*   `--from <answers.json>`: Path to a JSON file containing pre-filled answers.
*   `--agent`: Output a JSON list of all questions the agent asks, then exit.
*   `--dialect {claude-goal,claude-loop,hermes-cron,loop-spec}`: Specify the output format for the agent loop.
*   `--out <dir>`: Directory to emit the generated files (objectives.json, RUNBOOK.md, loop.<dialect>).

## Prior Art & Credit

Loop Wizard draws inspiration from and builds upon excellent work in the field of agent engineering:

*   **Looper by @KSimback**: A foundational concept for structured agent execution.
*   **cobusgreyling/loop-engineering**: Insights into designing robust and reliable agent loops.

The core shape of "Generate/Evaluate/Remember/Schedule" is a widely recognized pattern in autonomous agent design, and this tool aims to make its implementation more accessible and robust.

## License

MIT License. See `LICENSE` for details.

## Receipts — dogfooded on the Ranch's own loops
The Wizard authored the Ranch's real loops (see `examples/`):
- `answers-daily-digest.json` → the daily digest + podcast cron (hermes-cron dialect)
- `answers-benchmark.json` → the local-vs-cloud benchmark + X-draft loop (claude-goal), with Craig's approval gate and forbidden-actions carried through automatically.

Loops-as-code: reviewable, guard-railed, regenerable.

# Continuous Agent Loop

> Universal loop spec — drop into any agent runtime (Claude, GPT, Gemini, a local model, or your own harness).

## Cadence
{{cadence}}

## Goal
The overarching objective for this continuous loop is: {{goal}}

## Done Condition
The agent will consider its primary mission accomplished when: {{done_check}}

## Agent Behavior
This agent is designed for continuous operation, performing tasks and maintaining a state according to its defined cadence.

### Iteration Cycle
1.  **Context & Objectives:** Review `objectives.json`, current environment, and recent memory.
2.  **Cadence Check:** Adhere to the `{{cadence}}` schedule. If `cron` or `event`, wait for trigger. If `loop`, proceed immediately.
3.  **Task Identification:** Identify the most critical or next logical task to advance towards the `{{goal}}`.
4.  **Action & Execution:** Perform the identified task using available tools or internal reasoning.
5.  **Observation & Learning:** Process the results of the action, update internal models, and store relevant information in memory.
6.  **Done Condition Check:** Evaluate if {{done_check}} has been met. If so, report completion and transition to a monitoring/idle state, or terminate if appropriate.
7.  **Self-Correction & Adaptation:** Reflect on performance, identify areas for improvement, and adjust future plans.

## Delegation Model
The agent will use a {{delegation_model}} approach.
Can sub-delegate without explicit approval: {{delegation_subdelegate}}

## Memory and State
The agent's persistent memory and state are stored at: `{{memory_path}}`

---
### Guardrail Battery:
*   **Before each iteration:** Grade last iteration's result vs its prediction before doing more.
*   **Budget & Park-and-Report:** This loop is budgeted for:
    *   Max Iterations: {{budget_max_iters}} (0 for unlimited)
    *   Max Tokens: {{budget_max_tokens}} (0 for unlimited)
    *   Max Wall-Clock Time: {{budget_max_wall}} minutes (0 for unlimited)
    If any budget is exhausted, the agent MUST {{budget_on_exhaust}}.
*   **Forbidden:** {{forbidden}}
*   **Approval Gates:** {{human_gates}}
*   **Verification:** the done-condition is checked by **{{verify_type}}**; the reviewer is {{reviewer_model}} — the worker never grades its own work as final.
*   **Anti-Drift:** Re-read `objectives.json` every few iterations.
---

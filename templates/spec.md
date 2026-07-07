# Portable Agent Loop Specification

> Universal, runtime-agnostic loop spec (Generate / Evaluate / Remember / Schedule). Implement these beats in any agent framework.

## Loop ID
{{goal}} (Consider slugifying this for actual IDs)

## Core Objectives
*   **Goal:** {{goal}}
*   **Done Condition:** {{done_check}}
*   **Cadence:** {{cadence}}

## Loop Beats (Generate/Evaluate/Remember/Schedule)

### 1. Generate (Plan & Act)
The agent's primary function is to generate the next action or set of actions.
*   **Input:** Current state (from memory), `objectives.json`, external observations.
*   **Process:**
    *   Analyze the current situation relative to the `{{goal}}`.
    *   Decompose the goal into smaller, actionable steps if necessary.
    *   Formulate a concrete plan for the next iteration.
    *   Select appropriate tools or internal reasoning to execute the plan.
    *   Predict the outcome of the planned action.
*   **Output:** A proposed action, a prediction of its outcome, and updated internal state.

### 2. Evaluate (Observe & Reflect)
After an action is taken, the agent must evaluate its outcome.
*   **Input:** Actual outcome of the executed action, predicted outcome (from Generate beat).
*   **Process:**
    *   Compare the actual outcome against the predicted outcome.
    *   Assess progress towards the `{{goal}}` and `{{done_check}}`.
    *   Identify discrepancies, errors, or unexpected results.
    *   Determine if the `{{done_check}}` is met.
*   **Output:** Evaluation report, updated understanding of the environment, and a boolean indicating if `{{done_check}}` is met.

### 3. Remember (Store & Learn)
The agent must persist relevant information for future iterations.
*   **Input:** Evaluation report, current internal state, new observations.
*   **Process:**
    *   Store critical observations, reflections, and progress updates in `{{memory_path}}`.
    *   Update long-term memory or knowledge base.
    *   Ensure `objectives.json` is periodically re-read to prevent drift.
*   **Output:** Updated persistent memory.

### 4. Schedule (Control Flow)
This beat determines when and how the next iteration occurs.
*   **Input:** `{{cadence}}`, `{{done_check}}` status, budget status.
*   **Process:**
    *   If `{{done_check}}` is met, signal loop termination.
    *   If budgets (max_iters, max_tokens, max_wall) are exhausted, execute `{{budget_on_exhaust}}`.
    *   Based on `{{cadence}}` (goal, loop, cron, event), determine the timing for the next `Generate` beat.
    *   Integrate `{{human_gates}}` for required approvals before proceeding.
*   **Output:** Signal for next iteration, or termination signal.

## Constraints & Guardrails
*   **May Touch:** {{may_touch}}
*   **Read Only:** {{read_only}}
*   **Forbidden:** {{forbidden}}

## Delegation
*   **Model:** {{delegation_model}}
*   **Sub-delegation without approval:** {{delegation_subdelegate}}

## Memory Path
`{{memory_path}}`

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

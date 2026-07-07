# Goal-Oriented Agent Loop

> Universal loop spec — drop into any agent runtime (Claude, GPT, Gemini, a local model, or your own harness).

## Goal
{{goal}}

## Done Condition
The agent considers its task complete when: {{done_check}}

## Agent Behavior
This agent operates with a goal-oriented approach. It will continuously work towards the primary goal, breaking it down into sub-tasks as necessary.

### Iteration Cycle
1.  **Understand Goal & Context:** Review the overall goal, current state, and `objectives.json`.
2.  **Plan Next Step:** Based on the goal and current state, formulate the most impactful next action or sub-goal.
3.  **Execute Action:** Perform the planned action (e.g., write code, call tool, research).
4.  **Observe & Reflect:** Evaluate the outcome of the action against the plan and the overall goal.
5.  **Check Done Condition:** Verify if {{done_check}} is met. If so, report success and terminate.
6.  **Iterate or Refine:** If not done, refine the plan and repeat the cycle.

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

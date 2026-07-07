# Goal-Oriented Agent Loop

> Universal loop spec — drop into any agent runtime (Claude, GPT, Gemini, a local model, or your own harness).

## Goal
Run local-vs-cloud inference benchmarks on the rig and draft an X post from the results

## Done Condition
The agent considers its task complete when: a new row in the Lab (/api/bench/summary) dated today AND a draft posted to #reply-drafts

## Agent Behavior
This agent operates with a goal-oriented approach. It will continuously work towards the primary goal, breaking it down into sub-tasks as necessary.

### Iteration Cycle
1.  **Understand Goal & Context:** Review the overall goal, current state, and `objectives.json`.
2.  **Plan Next Step:** Based on the goal and current state, formulate the most impactful next action or sub-goal.
3.  **Execute Action:** Perform the planned action (e.g., write code, call tool, research).
4.  **Observe & Reflect:** Evaluate the outcome of the action against the plan and the overall goal.
5.  **Check Done Condition:** Verify if a new row in the Lab (/api/bench/summary) dated today AND a draft posted to #reply-drafts is met. If so, report success and terminate.
6.  **Iterate or Refine:** If not done, refine the plan and repeat the cycle.

## Delegation Model
The agent will use a Chadrock :8083 writes the report; Flash drafts the post approach.
Can sub-delegate without explicit approval: yes

## Memory and State
The agent's persistent memory and state are stored at: `ar-bench-runner/.bench-state.json`

---
### Guardrail Battery:
*   **Before each iteration:** Grade last iteration's result vs its prediction before doing more.
*   **Budget & Park-and-Report:** This loop is budgeted for:
    *   Max Iterations: 3 (0 for unlimited)
    *   Max Tokens: 400000 (0 for unlimited)
    *   Max Wall-Clock Time: 45m minutes (0 for unlimited)
    If any budget is exhausted, the agent MUST park and report.
*   **Forbidden:** posting to X directly, placing any trade, the live trading system, publishing without Craig
*   **Approval Gates:** Craig approves the X draft before it posts
*   **Anti-Drift:** Re-read `objectives.json` every few iterations.
---

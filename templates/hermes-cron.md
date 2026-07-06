# Hermes Cron Agent Profile

## Cron Command
`hermes cron add --name "{{goal}}" --schedule "{{cadence}}" --command "python your_agent_script.py --profile {{goal_slug}}"`
(Note: `{{cadence}}` here should be a cron-compatible string, e.g., `0 * * * *` for hourly, or `event` for event-driven. The wizard uses a simplified `cadence` input, you may need to manually adjust this for actual cron scheduling.)

## Agent Profile Snippet (for `hermes.yaml` or similar config)

```yaml
profiles:
  {{goal_slug}}: # A slugified version of the goal for unique identification
    goal: "{{goal}}"
    done_check: "{{done_check}}"
    cadence: "{{cadence}}"
    budgets:
      max_iters: {{budget_max_iters}}
      max_tokens: {{budget_max_tokens}}
      max_wall: {{budget_max_wall}}
      on_exhaust: "{{budget_on_exhaust}}"
    constraints:
      may_touch: [{{may_touch}}]
      read_only: [{{read_only}}]
      forbidden: [{{forbidden}}]
    human_gates: "{{human_gates}}"
    delegation:
      model: "{{delegation_model}}"
      subdelegate: "{{delegation_subdelegate}}"
    memory_path: "{{memory_path}}"
    # Add other Hermes-specific configurations here
```

## Agent Behavior
This agent is designed to be invoked periodically via a cron-like mechanism. Each invocation should be treated as a distinct execution cycle, though it can leverage persistent memory.

### Execution Flow
1.  **Load State:** Load agent's state from `{{memory_path}}`.
2.  **Review Objectives:** Read `objectives.json` to ensure alignment.
3.  **Execute Task:** Perform a single, focused task towards the `{{goal}}`.
4.  **Update State:** Save any changes or progress to `{{memory_path}}`.
5.  **Check Done Condition:** Evaluate if {{done_check}} is met. If so, log completion and potentially disable the cron job.
6.  **Report:** Log status and any relevant output.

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
*   **Anti-Drift:** Re-read `objectives.json` every few iterations.
---

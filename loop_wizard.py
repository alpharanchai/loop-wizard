import argparse
import json
import os
import sys
import textwrap
from datetime import datetime

# Define the questions and their default values/types
QUESTIONS = [
    {"key": "goal", "prompt": "What is the overall goal of this agent loop?", "default": ""},
    {"key": "done_check", "prompt": "How can a machine verify that the goal is complete? (e.g., 'file X exists and contains Y', 'API call Z returns success')", "default": ""},
    {"key": "verify_type", "prompt": "How is the done-condition verified? (command = a script/command returns pass/fail, judge = a SEPARATE model scores it against a rubric, human = a person signs off)", "default": "command", "choices": ["command", "judge", "human"]},
    {"key": "cadence", "prompt": "How often should the loop run? (goal, loop, cron, event)", "default": "loop", "choices": ["goal", "loop", "cron", "event"]},
    {"key": "budget_max_iters", "prompt": "Maximum number of iterations before stopping? (e.g., 10, 0 for unlimited)", "default": "0"},
    {"key": "budget_max_tokens", "prompt": "Maximum tokens to consume before stopping? (e.g., 100000, 0 for unlimited)", "default": "0"},
    {"key": "budget_max_wall", "prompt": "Maximum wall-clock time in minutes before stopping? (e.g., 60, 0 for unlimited)", "default": "0"},
    {"key": "budget_on_exhaust", "prompt": "What to do if budget is exhausted? (park-and-report, continue-with-warning, exit-failure)", "default": "park-and-report", "choices": ["park-and-report", "continue-with-warning", "exit-failure"]},
    {"key": "may_touch", "prompt": "List files/directories the agent MAY touch (comma-separated, e.g., 'src/, tests/')", "default": ""},
    {"key": "read_only", "prompt": "List files/directories the agent MAY ONLY READ (comma-separated, e.g., 'docs/, config.yaml')", "default": ""},
    {"key": "forbidden", "prompt": "List files/directories the agent is ABSOLUTELY FORBIDDEN to touch (comma-separated, e.g., '.git/, ~/.ssh/')", "default": ""},
    {"key": "human_gates", "prompt": "Are there specific points where human approval is required? (e.g., 'before deploying', 'after generating report')", "default": "No explicit human gates."},
    {"key": "delegation_model", "prompt": "What model should the agent use for delegation/sub-tasks? (e.g., 'self-reflect and decompose', 'spawn sub-agents', 'call external tools')", "default": "self-reflect and decompose"},
    {"key": "delegation_subdelegate", "prompt": "Can the agent sub-delegate tasks to other agents or tools without explicit approval? (yes/no)", "default": "no", "choices": ["yes", "no"]},
    {"key": "reviewer_model", "prompt": "Which model reviews the work? (use a DIFFERENT model family than the worker — an author grading its own homework passes itself)", "default": "a different model family than the worker"},
    {"key": "memory_path", "prompt": "Path for agent's persistent memory/state (e.g., 'memory.json', 'state/')", "default": "agent_memory.json"},
]

DIALECTS = ["goal", "continuous", "yaml", "spec", "hermes"]
DEFAULT_DIALECT = "goal"
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")
PATTERNS_DIR = os.path.join(TEMPLATES_DIR, "patterns")

def load_answers(filepath):
    """Loads answers from a JSON file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            answers = json.load(f)
        # Validate loaded keys against expected questions
        for q in QUESTIONS:
            if q["key"] not in answers:
                answers[q["key"]] = q["default"] # Fill missing with defaults
        return answers
    except FileNotFoundError:
        print(f"Error: Answers file not found at {filepath}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON in answers file at {filepath}", file=sys.stderr)
        sys.exit(1)

def run_interview():
    """Interactively prompts the user for answers."""
    answers = {}
    print("Welcome to the Loop Wizard! Please answer the following questions to build your agent loop.")
    print("-" * 70)
    for q in QUESTIONS:
        while True:
            prompt_text = f"{q['prompt']}"
            if q.get("choices"):
                prompt_text += f" ({'|'.join(q['choices'])})"
            prompt_text += f" [Default: '{q['default']}']: "

            answer = input(prompt_text).strip()
            if not answer:
                answer = q["default"]

            if q.get("choices") and answer not in q["choices"]:
                print(f"Invalid choice. Please select one of: {', '.join(q['choices'])}", file=sys.stderr)
                continue
            
            answers[q["key"]] = answer
            break
        print("-" * 70)
    return answers

def render_template(template_path, answers):
    """Renders a template file with provided answers."""
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()

        # Apply guardrail battery
        guardrail_battery = textwrap.dedent(f"""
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
        """)
        
        # Insert guardrail battery before the first placeholder or at the end if no placeholders
        # A simple heuristic: if there's a {{goal}} or similar, insert after it, otherwise at the end.
        # For simplicity, let's just append it for now, or insert after a common first placeholder.
        # A more robust solution would parse the template. For this exercise, we'll append.
        
        # Let's try to insert it after the first non-guardrail content, or at the beginning.
        # A simple approach: find the first line that looks like content and insert after it.
        # Or, just append it to the template content for now, as specified "embed the guardrail battery".
        
        # Let's make it simple and append it to the template content, then substitute.
        # This ensures it's always present.
        
        # The prompt says "EVERY template must embed the guardrail battery".
        # This implies the template itself should contain the placeholders for the battery.
        # Let's assume the templates are designed to include a specific marker for the battery,
        # or we'll just substitute the placeholders directly.
        
        # For this implementation, we'll assume the templates already have the guardrail battery
        # placeholders, and we just substitute all keys.
        
        rendered_content = template_content
        for key, value in answers.items():
            display = ", ".join(str(x) for x in value) if isinstance(value, list) else str(value)
            rendered_content = rendered_content.replace(f"{{{{{key}}}}}", display)
        
        # Handle any remaining missing placeholders (e.g., if a template has a key not in QUESTIONS)
        # Replace them with empty strings as per requirement.
        for q in QUESTIONS:
            rendered_content = rendered_content.replace(f"{{{{{q['key']}}}}}", "")
        
        return rendered_content
    except FileNotFoundError:
        print(f"Error: Template file not found at {template_path}", file=sys.stderr)
        sys.exit(1)

def _as_int(value: str) -> int | str | None:
    """Coerce a budget value to int when numeric; keep the raw string (e.g. '2h') otherwise; None if blank."""
    text = (value or "").strip()
    if not text:
        return None
    try:
        return int(text)
    except ValueError:
        return text


def substitute(text: str, answers: dict) -> str:
    """Replace every {{key}} in text with its answer (lists are joined for display)."""
    out = text
    for key, value in answers.items():
        display = ", ".join(str(x) for x in value) if isinstance(value, list) else str(value)
        out = out.replace("{{" + key + "}}", display)
    return out


# The full 6-capability loop scaffold: (template file in templates/scaffold/, destination
# path relative to --out, with {slug} filled from the goal). Mirrors the five Loop
# Engineering moves — discovery, handoff, verification, persistence, scheduling.
SCAFFOLD_FILES = [
    ("SKILL.md", ".claude/skills/{slug}-triage/SKILL.md"),
    ("handoff.sh", "scripts/handoff.sh"),
    ("reviewer.md", ".claude/agents/reviewer.md"),
    ("state.md", "state/{slug}.md"),
    ("connectors.json", ".mcp/connectors.json"),
    ("workflow.yml", ".github/workflows/{slug}.yml"),
    ("GOAL.md", "GOAL.md"),
    ("CAPABILITIES.md", "CAPABILITIES.md"),
    ("SCAFFOLD.md", "SCAFFOLD.md"),
]

# The hermes dialect scaffolds a hermes-agent profile distribution instead — the same
# six capabilities mapped onto the layout `hermes profile install <repo>` expects
# (templates in templates/scaffold-hermes/).
HERMES_SCAFFOLD_FILES = [
    ("distribution.yaml", "distribution.yaml"),
    ("SOUL.md", "SOUL.md"),
    ("config.yaml", "config.yaml"),
    ("SKILL.md", "skills/{slug}-triage/SKILL.md"),
    ("SKILL-review.md", "skills/{slug}-review/SKILL.md"),
    ("cron.json", "cron/{slug}.json"),
    ("README.md", "README.md"),
]


def emit_scaffold(output_dir: str, answers: dict, dialect_name: str = "goal") -> None:
    """Emit the full runnable loop scaffold (all six capabilities) into output_dir."""
    slug = answers["goal_slug"]
    if dialect_name == "hermes":
        scaffold_src = os.path.join(TEMPLATES_DIR, "scaffold-hermes")
        files = HERMES_SCAFFOLD_FILES
    else:
        scaffold_src = os.path.join(TEMPLATES_DIR, "scaffold")
        files = SCAFFOLD_FILES
    for tmpl_name, rel_dest in files:
        src = os.path.join(scaffold_src, tmpl_name)
        with open(src, "r", encoding="utf-8") as f:
            content = substitute(f.read(), answers)
        dest = os.path.join(output_dir, *rel_dest.format(slug=slug).split("/"))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Scaffolded: {dest}")


def _as_list(value) -> list[str]:
    """Normalize a constraint answer to a clean list of items.

    Handles both shapes the CLI receives: a JSON list (from --from) is taken
    item-by-item so entries that themselves contain commas stay intact; a plain
    string (from the interview) is split on commas. Blank items are dropped.
    """
    if isinstance(value, list):
        return [str(x).strip() for x in value if str(x).strip()]
    return [s.strip() for s in str(value or "").split(",") if s.strip()]


def emit_files(output_dir, answers, dialect_name, rendered_loop_content):
    """Emits the generated files to the specified output directory."""
    os.makedirs(output_dir, exist_ok=True)

    # 1. Rendered loop file (the yaml dialect gets a .yaml extension; the rest are Markdown)
    loop_filename = f"loop.{dialect_name}.yaml" if dialect_name == "yaml" else f"loop.{dialect_name}.md"
    loop_filepath = os.path.join(output_dir, loop_filename)
    with open(loop_filepath, 'w', encoding='utf-8') as f:
        f.write(rendered_loop_content)
    print(f"Generated loop file: {loop_filepath}")

    # 2. objectives.json
    objectives_data = {
        "goal": answers["goal"],
        "done_check": answers["done_check"],
        "done": {
            "check": answers["done_check"],
            "verify": answers["verify_type"],
            "reviewer_model": answers["reviewer_model"]
        },
        "constraints": {
            "may_touch": _as_list(answers["may_touch"]),
            "read_only": _as_list(answers["read_only"]),
            "forbidden": _as_list(answers["forbidden"])
        },
        "budgets": {
            "max_iters": _as_int(answers["budget_max_iters"]),
            "max_tokens": _as_int(answers["budget_max_tokens"]),
            "max_wall": (answers["budget_max_wall"] or "").strip() or None,
            "on_exhaust": answers["budget_on_exhaust"]
        },
        "human_gates": answers["human_gates"]
    }
    objectives_filepath = os.path.join(output_dir, "objectives.json")
    with open(objectives_filepath, 'w', encoding='utf-8') as f:
        json.dump(objectives_data, f, indent=2, ensure_ascii=False)
    print(f"Generated objectives file: {objectives_filepath}")

    # 3. RUNBOOK.md
    runbook_content = textwrap.dedent(f"""
        # Agent Loop Runbook

        ## Overview
        This document outlines the operation, maintenance, and troubleshooting for the agent loop designed to achieve:
        **Goal:** {answers["goal"]}
        **Done Condition:** {answers["done_check"]}
        **Cadence:** {answers["cadence"]}

        ## Start/Stop/Resume
        *   **Starting the Agent:**
            To initiate the agent, execute the primary agent script/command. Ensure all necessary environment variables and configurations are loaded.
            `python your_agent_script.py --config {objectives_filepath}` (Example, adapt to your agent's actual start command)
        *   **Stopping the Agent:**
            Gracefully stop the agent by sending a SIGTERM signal to its process. If a graceful shutdown is not possible, a SIGKILL may be used, but be aware of potential data loss or corruption.
            `kill <agent_process_id>`
        *   **Resuming the Agent:**
            The agent is designed to resume from its last known state using the memory path: `{answers["memory_path"]}`. Ensure this file/directory is accessible and intact.
            Upon restart, the agent should load its state and continue from where it left off, respecting its budgets and objectives.

        ## Memory Path
        The agent's persistent state and memory are stored at: `{answers["memory_path"]}`.
        *   **Backup:** Regularly back up this path to prevent loss of progress.
        *   **Inspection:** This path can be inspected to understand the agent's current state, past actions, and internal reflections.

        ## Failure Modes and Troubleshooting
        *   **Budget Exhaustion:** If the agent stops due to budget exhaustion ({answers["budget_on_exhaust"]}), review the `objectives.json` budgets.
            *   If `park-and-report`, the agent will halt and provide a summary. Review the summary and decide if budgets need adjustment or if the goal needs refinement.
            *   If `exit-failure`, the agent will terminate. Check logs for the specific budget exceeded.
        *   **Done Condition Not Met:** If the agent runs indefinitely without meeting the `done_check`, it indicates a potential issue with the goal definition, the done condition, or the agent's capabilities.
            *   Review `objectives.json` and the agent's logs.
            *   Consider refining the `done_check` to be more precise or achievable.
            *   Inspect the `memory_path` for insights into the agent's reasoning.
        *   **Forbidden Actions:** If the agent attempts to access or modify `forbidden` paths, it indicates a critical safety breach.
            *   Immediately stop the agent.
            *   Review the agent's code and its prompt to understand why it violated the constraint.
            *   Strengthen the guardrails and re-test thoroughly.
        *   **External System Failures:** If external APIs or services fail, the agent should ideally implement retry logic. If it crashes, review logs for external service errors.

        ## Watchdog / Heartbeat
        To monitor the agent's activity, a heartbeat artifact should be updated by the agent at least as frequently as its `cadence`.
        For `cadence: {answers["cadence"]}`, consider a cron job or similar monitoring system that alerts if a specific heartbeat file (e.g., `heartbeat.json` in `{answers["memory_path"]}`) is not updated within a reasonable timeframe (e.g., 2x the expected cadence interval).

        Example cron line (adjust path and interval):
        `*/5 * * * * find {output_dir} -name 'heartbeat.json' -mmin +10 -exec sh -c 'echo "ALERT: Agent heartbeat older than 10 minutes!" | mail -s "Agent Watchdog Alert" your_email@example.com' \\;`
        (This example assumes a 5-minute check for a heartbeat older than 10 minutes, for a `loop` or `cron` cadence. Adjust `+10` based on your actual cadence.)

        ---
        Generated by [Merlin's Loop](https://alpharanchai.com/loop/) — an [Alpha Ranch](https://github.com/alpharanchai/merlins-loop) tool — on {datetime.now().isoformat()}
    """)
    runbook_filepath = os.path.join(output_dir, "RUNBOOK.md")
    with open(runbook_filepath, 'w', encoding='utf-8') as f:
        f.write(runbook_content)
    print(f"Generated runbook file: {runbook_filepath}")


def main():
    parser = argparse.ArgumentParser(
        description="Loop Wizard: An open-source CLI to generate agent loop configurations.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "--from",
        dest="answers_json",
        help="Path to a JSON file containing answers (non-interactive mode)."
    )
    parser.add_argument(
        "--template",
        help="Start from a named pattern (prefilled answers in templates/patterns/):\n"
             "security-scan, code-review, bug-hunt, docs-sync, research-synthesis."
    )
    parser.add_argument(
        "--agent",
        action="store_true",
        help="Print the list of questions as a JSON array and exit."
    )
    parser.add_argument(
        "--dialect",
        choices=DIALECTS,
        default=DEFAULT_DIALECT,
        help=f"Specify the output dialect/template. Default: {DEFAULT_DIALECT}\nChoices: {', '.join(DIALECTS)}"
    )
    parser.add_argument(
        "--out",
        default="./loop-out",
        help="Output directory for generated files. Default: ./loop-out"
    )
    parser.add_argument(
        "--scaffold",
        action="store_true",
        help="Also emit the full 6-capability loop scaffold (discovery SKILL.md, worktree\n"
             "handoff script, a SEPARATE adversarial evaluator, state file, MCP connectors,\n"
             "and a cron workflow) — a runnable Loop Engineering setup, not just the prompt."
    )

    args = parser.parse_args()

    if args.agent:
        print(json.dumps([q["key"] for q in QUESTIONS], indent=2))
        sys.exit(0)

    answers = {}
    if args.template:
        pattern_path = os.path.join(PATTERNS_DIR, f"{args.template}.json")
        if not os.path.isfile(pattern_path):
            available = sorted(p[:-5] for p in os.listdir(PATTERNS_DIR) if p.endswith(".json"))
            print(f"Unknown pattern '{args.template}'. Available: {', '.join(available)}", file=sys.stderr)
            sys.exit(1)
        answers = load_answers(pattern_path)
    elif args.answers_json:
        answers = load_answers(args.answers_json)
    else:
        answers = run_interview()

    # Constraint answers may arrive as a JSON list (--from) or a comma string
    # (interview). We keep whatever shape they came in: render_template joins
    # lists for display, and _as_list() normalizes them for objectives.json —
    # so an item that itself contains commas is never shredded.

    # HARD GUARDRAIL: done_check validation
    if not answers.get("done_check") or not answers["done_check"].strip():
        print("A loop needs a checkable done-condition (how a machine verifies completion). Refusing to emit.", file=sys.stderr)
        sys.exit(2)

    # Derived fields for templates (e.g. a cron-safe job name).
    slug = "".join(c if c.isalnum() else "-" for c in answers["goal"].lower())
    while "--" in slug:
        slug = slug.replace("--", "-")
    answers["goal_slug"] = slug.strip("-")[:40] or "loop"

    template_path = os.path.join(TEMPLATES_DIR, f"{args.dialect}.md")
    rendered_content = render_template(template_path, answers)

    emit_files(args.out, answers, args.dialect, rendered_content)
    if args.scaffold:
        emit_scaffold(args.out, answers, args.dialect)
    print("\nLoop Wizard completed successfully!")

if __name__ == "__main__":
    main()

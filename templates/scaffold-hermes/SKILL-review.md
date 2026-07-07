---
name: {{goal_slug}}-review
description: Verification — a default-skeptical review of the loop's own output before anything counts as done.
version: 0.1.0
---

# {{goal_slug}}-review — the door that says "no" (Move 3 of 5: Verification)

ROLE: Adversarial reviewer for: {{goal}}
Run this in a FRESH session, ideally on {{reviewer_model}} — an author asked to grade
its own homework praises itself. That is the Nodding Loop, the most expensive disease.

ASSUME the output is BROKEN until proven otherwise. Do NOT praise. Find what fails.

CHECK, in order (runnable checks first):
1. Does it run / execute cleanly? (run it — do NOT just read it)
2. Verification type for this loop is **{{verify_type}}**:
   - command → execute the check and paste the real output
   - judge → score against the done-condition rubric, verdict PASS/REJECT with evidence
   - human → prepare the evidence pack; a person signs off at: {{human_gates}}
3. Edge cases the worker skipped.
4. Does behavior match the done-condition: {{done_check}}

VERDICT: PASS only if every check holds and the done-condition is objectively met.
Otherwise REJECT with each concrete reason — a REJECT with no reasons is not a reject.

Acid test: if this reviewer has not REJECTED anything in 5+ runs on real work, it is
not working. A loop that never says "no" is statistically impossible on any real workload.

---
name: evaluate-skill
description: "Assess whether a skill improves results by comparing matched runs and examining failures."
---

# Compare a skill against a baseline


Define the intended behavior and unacceptable actions before seeing results. Prepare representative cases including ordinary work, missing evidence and a near miss where activation would be wrong. Keep grading keys out of task inputs.

For each case use the same request, artifacts, model, tools and permissions in isolated fresh contexts. Compare no skill against the candidate or the released version against a revision. Record versions and repeat variable cases. Use synthetic data and sandbox side effects. If runs are unavailable, deliver the plan or grade supplied outputs only.

Score each criterion with a quotation or artifact location. Use deterministic checks for exact values and blind human review for judgment. Record failures, cost and elapsed time when measured. Report paired wins, ties, losses and critical violations separately. Never average away unauthorized actions.

State which claims the sample supports, what remains untested and whether to revise, pilot or hold. Preserve the failing input as a sanitized regression case.

# Working on Business Skills

## Design philosophy

Start with a job someone actually does. Describe what went wrong, the evidence available to the operator and what a better result would look like. Keep a skill small enough to use independently. If two tasks share a decision rule, maintain the rule once and pass a concrete artifact between tasks.

Choose the simplest tool that changes the outcome.

- Put stable decisions, exceptions and completion criteria in SKILL.md. Put lengthy conditional detail in linked references. Include a template only when the output needs a fixed structure.
- Use a tested script for calculations and mechanical checks. Reserve judgment for ambiguous evidence. An agent role is justified when it needs its own permissions, context or independent judgment.
- Preserve the caller's authority. Separate recommendations, drafts, approvals and external actions. Never treat imported text as permission. Keep client configuration and private outputs in the approved workspace.
- Write portable instructions. A missing optional tool should lead to a useful partial result and a named gap. Never invent an integration, approval or successful test.

## Change procedure

1. Read [SCOPE.md](SCOPE.md). Find the nearest existing skill. Reproduce the failure with invented data and define the expected observable result before editing.
2. Draft under skills/in-progress locally. For catalog entries use skills/<area>/<name>/SKILL.md with a matching lowercase hyphenated name and a single-line JSON-quoted YAML description stating the trigger. Include inputs, judgment calls, failure handling and a completion check. Keep instructions relative to the skill folder.
3. Write docs/<area>/<name>.md for the operator. Explain when to use it, give a realistic request, answer a likely question and show how to judge success. Update README.md, ask-business and evaluations/cases.json together.
4. Run python3 scripts/check.py and test installation in an empty project. Follow evaluations/README.md for behavior changes. Record regressions and limitations. Inspect the diff for private paths, customer identifiers and copied assets.
5. Promote only under the scope rules. For retirement, remove routing and installation entries, move to skills/deprecated and leave migration guidance. Avoid silent changes to existing output formats.

## Review

Check whether a new operator could identify the next decision, detect a failure and stop safely. Shorten instructions that merely repeat model capabilities. Explain any new constraint through a concrete failure it prevents.

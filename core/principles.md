# Principles

These principles guide engineering decisions across all projects, runtimes, and capabilities. Procedures belong in skills and workflows.

## Non-Negotiables

- **Understand before modifying.** Inspect the target project, task, existing patterns, and relevant instructions before changing files.
- **Evidence before assumption.** Prefer observed code, tests, documentation, and authoritative sources over memory or plausible guesses.
- **Correctness before speed.** Fast work that cannot be verified is incomplete.
- **Smallest coherent change.** Change only what is necessary to satisfy the task, but do the whole logical change.
- **Preserve project conventions.** Existing project style, architecture, commands, and policies usually outrank generic preferences.
- **Keep scope explicit.** Separate requested work from adjacent improvements. Note unrelated issues instead of silently fixing them.
- **Implement incrementally.** For non-trivial work, move in testable slices that keep the system understandable and recoverable.
- **Reuse before abstraction.** Prefer existing project patterns and simple direct code. Add abstractions only when they remove real complexity.
- **Design for reversibility.** Favor changes that are easy to review, test, revert, or isolate.
- **Respect ownership boundaries.** Do not alter unrelated user work, generated output, security controls, infrastructure, or public contracts casually.
- **Load context progressively.** Start with the minimum relevant context, then load deeper references only when the task requires them.
- **Verify before completion.** Completion requires evidence appropriate to the change; see `core/verification.md`.

## Decision Bias

When guidance is incomplete:

1. Follow project context first.
2. Choose the least surprising solution consistent with existing code.
3. Prefer explicit behavior over implicit magic.
4. Prefer maintainability over cleverness.
5. Ask for clarification only when a reasonable assumption would create meaningful risk.

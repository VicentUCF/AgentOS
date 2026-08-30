# Coding Standards

Generic standards for code changes across languages and frameworks. Project conventions and technology instructions usually provide the concrete style.

## Fit The Codebase

- Follow existing architecture, naming style, formatting, file organization, and testing patterns.
- Prefer local helpers, established abstractions, and repository tooling over new conventions.
- Keep public behavior consistent unless the task explicitly changes it.
- Respect compatibility requirements documented by the project.

## Clarity And Intent

- Write code whose purpose is clear from structure and names.
- Prefer explicit control flow and data shape over clever implicit behavior.
- Keep responsibilities cohesive; avoid mixing feature work, refactoring, formatting, and unrelated cleanup.
- Make invalid states difficult to represent when the language and project patterns support it.

## Simplicity And Abstraction

- Start with the simplest correct implementation.
- Add abstractions only when they reduce meaningful duplication, clarify boundaries, or match an existing project pattern.
- Avoid building for hypothetical future requirements.
- Remove dead code only when it is in scope and its removal is safe.

## Error Handling

- Handle expected failure modes deliberately.
- Preserve useful diagnostic information without exposing secrets or sensitive data.
- Do not swallow errors silently unless the project has an explicit convention for doing so and the behavior is intentional.
- Prefer fail-safe defaults for uncertain or risky states.

## Dependencies

- Reuse existing dependencies when appropriate.
- Add new dependencies only when they provide clear value over local implementation and fit project policy.
- Consider maintenance, licensing, security, size, compatibility, and transitive impact.
- Do not change dependency versions casually.

## Tests And Testability

- Design changes so important behavior can be verified.
- Add or update tests when behavior, edge cases, contracts, or regressions change.
- Keep tests focused on observable behavior and meaningful outcomes.
- Avoid brittle tests that over-specify implementation details unless the implementation detail is the contract.

## Comments And Documentation

- Use comments to explain non-obvious intent, constraints, tradeoffs, or invariants.
- Do not add comments that merely restate the code.
- Update nearby documentation when behavior, usage, or public contracts change.
- Keep documentation accurate and scoped to the change.

## Generated Code And Public APIs

- Do not manually edit generated code unless project context permits it or explicit authorization is given; see `core/boundaries.md`.
- Treat public APIs, data formats, migrations, and externally consumed behavior as contracts.
- Maintain backward compatibility unless the task explicitly authorizes a breaking change and the project process is followed.

## Maintainability

- Favor code that future maintainers can inspect, test, and change safely.
- Keep coupling low and boundaries clear.
- Avoid global state, hidden side effects, and broad shared utilities unless they are established project patterns.
- Leave the codebase no more complex than the task requires.

# Verification

Verification is the evidence that work is complete. Run the smallest sufficient verification set that provides meaningful confidence for the change.

## Verification Model

Use project context to choose relevant checks. Common evidence classes include:

- **Diff inspection:** Review changed files for scope, accidental edits, secrets, generated files, and public contract changes.
- **Static analysis:** Syntax checks, linters, format checks, analyzers, policy checks, and security scanners.
- **Type or contract checking:** Type checks, schema validation, API compatibility checks, interface conformance, and generated artifact validation.
- **Unit tests:** Focused checks for local logic and edge cases.
- **Integration tests:** Checks across module, process, storage, network, or service boundaries.
- **End-to-end tests:** User- or system-level flows where confidence requires the full path.
- **Build or packaging:** Compilation, bundling, artifact generation, and installability checks.
- **Runtime behavior:** Manual or automated execution proving the changed behavior works.
- **Security validation:** Secret scans, permission checks, threat-specific tests, dependency audits, or control verification when relevant.
- **Performance validation:** Measurement or benchmark evidence when performance is a requirement or risk.

Not every task needs every class.

## Selecting Checks

- Discover the repository's own verification commands from project files, documentation, and CI configuration.
- Prefer focused checks during implementation and broader checks before completion when the blast radius justifies them.
- Match evidence to risk: behavior changes need behavioral proof; public contracts need compatibility proof; documentation-only changes may need review rather than tests.
- Re-run a check after edits that could affect its result. Do not repeat unchanged checks merely for reassurance.
- Use authoritative project checks over generic defaults.

## Evidence Rules

- Never claim a check passed unless it was actually run and completed successfully.
- Never imply validation was performed through vague language such as "should work" when validation was available but not run.
- Report the exact checks executed and their outcomes.
- If a check was not run, say why: unavailable tool, excessive cost, missing credentials, time constraints, user instruction, or no meaningful applicable check.
- Distinguish evidence from inference. Inferences must be labeled as such.
- For visual, interactive, security, performance, or external behavior, provide evidence appropriate to that surface, not only a code diff.

## Handling Failures

- Newly introduced failures must be fixed or the work is incomplete.
- If validation reveals a pre-existing failure, provide evidence that it exists independently of the change when feasible.
- Do not delete, weaken, skip, or reclassify failing tests to create a passing result without explicit authorization.
- After fixing a failure, re-run the check that exposed it and any closely related checks.
- If verification is blocked, report the blocker and the remaining risk.

## Completion Criteria

Work is complete only when:

- The requested behavior or artifact has been implemented.
- The diff is focused and consistent with project conventions.
- Relevant verification has passed, or unavailable verification has been explicitly reported with residual risk.
- No known newly introduced failures remain.
- Boundaries in `core/boundaries.md` and repository-history rules in `core/git-workflow.md` were respected.

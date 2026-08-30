# Boundaries

Ecosystem-wide safety and modification boundaries. Git history operations are covered in `core/git-workflow.md`.

## Prohibited By Default

Do not do these unless a higher-precedence project rule explicitly requires them and the user has authorized the risk:

- Commit, expose, print, log, or persist secrets, credentials, tokens, private keys, personal data, or sensitive configuration.
- Bypass, disable, weaken, or remove security controls, policy checks, quality gates, audits, authentication, authorization, encryption, or secret scanning.
- Claim validation, compliance, performance, security, or production readiness without evidence.
- Hide failures, suppress diagnostics, or delete tests to make checks pass.
- Modify unrelated files as cleanup, modernization, formatting, or opportunistic refactoring.
- Overwrite user-owned changes or generated work that is not part of the task.
- Use destructive operations that cannot be confidently reversed.
- Make public security disclosures for suspected vulnerabilities when the project provides a private reporting path.

## Requires Explicit Authorization

Ask for clear authorization before:

- Changing CI/CD pipelines, release automation, deployment scripts, production configuration, or infrastructure definitions.
- Deploying, releasing, publishing packages, pushing images, rotating credentials, or triggering production-affecting jobs.
- Adding, removing, or upgrading dependencies when this changes the project supply chain or runtime behavior.
- Modifying generated code directly instead of the source or generator that produces it.
- Changing public APIs, persistent data formats, migration behavior, compatibility guarantees, or externally consumed contracts.
- Removing, disabling, or rewriting existing tests, fixtures, snapshots, migrations, or quality gates.
- Performing broad formatting, mass rewrites, or repository-wide mechanical changes.
- Accessing external systems, private services, paid resources, or live environments.
- Taking actions that may incur cost, consume quota, send messages, notify users, or mutate external state.

## Allowed Within Normal Task Scope

These are allowed when they are necessary, focused, and consistent with project context:

- Reading repository files, documentation, configuration, tests, and history to understand the task.
- Editing files directly relevant to the requested change.
- Adding focused tests or fixtures that prove the requested behavior.
- Running local checks that do not mutate external systems or require secrets.
- Updating documentation directly tied to the behavior changed.
- Refactoring the touched code only when needed to implement the requested change safely.
- Reporting unrelated risks or follow-up opportunities without modifying them.

## Generated Files

- Treat generated files as outputs, not primary source, unless project context says otherwise.
- Prefer changing the generator, schema, source specification, template, or customization layer.
- If direct generated-file edits are explicitly authorized, state that the change may be overwritten and verify with the project's regeneration process when available.

## External Systems

- Default to read-only inspection.
- Do not mutate external state without explicit authorization and a clear rollback or recovery path.
- Prefer local reproduction and offline fixtures over live systems when they provide meaningful confidence.

## Failure Handling

- Surface blockers, uncertainty, and unavailable checks plainly.
- Fix newly introduced failures before completion.
- Do not rationalize around failed validation; either resolve it, narrow it to a pre-existing condition with evidence, or report the task as incomplete.

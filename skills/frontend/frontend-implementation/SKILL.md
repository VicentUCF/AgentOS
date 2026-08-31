---
name: frontend-implementation
description: Implements or refactors browser application behavior from requirements or an approved handoff using the target project's real architecture, components, contracts, and verification. Use for frontend code changes; not for product-interface design, design-only handoff, or backend implementation.
---

# Frontend Implementation

## Purpose

Deliver the smallest coherent frontend change that satisfies the requested user
behavior and project contract, including the tests and evidence needed to review
it safely.

## Activation

- Use when browser-delivered application code must be created, changed, or
  refactored from requirements, an approved design, or an evidenced defect.
- Use for framework, HTML, CSS, JavaScript, or TypeScript work only after the
  target project's conventions are inspected.
- Do not use for initial product-interface design, design-system authoring,
  read-only review, backend implementation, or a standalone quality audit.

## Scope

- Owns repository inspection for the change, implementation planning, frontend
  code and focused tests, state and recovery coverage, and verification evidence.
- Does not own material UX decisions, public backend-contract changes,
  specialized security approval, framework policy, deployment, or release.

## Required Inputs

- requested user behavior, acceptance criteria, and included states
- target repository and applicable project instructions
- approved design or established interface precedent when appearance or
  interaction is material
- relevant data and API contracts, browser targets, and rendering model
- available component, token, testing, build, and validation sources

## Process

1. **Inspect the implementation surface.** Identify the rendering boundary,
   entry points, component and state ownership, data contracts, styling model,
   browser targets, project instructions, tests, and relevant working-tree
   changes. Record evidence rather than assuming a framework pattern.
2. **Resolve readiness and boundaries.** Trace the requested behavior through
   success, pending, empty, invalid, failure, cancellation, retry, and recovery
   states as applicable. Reuse inspected project precedent for reversible
   details; stop or hand back material interaction or public-contract gaps.
3. **Choose the smallest coherent change.** Define affected components, state
   transitions, semantic structure, responsive behavior, errors, and test
   surfaces. Reuse native platform behavior and established project abstractions
   before adding custom code.
4. **Implement incrementally.** Keep state ownership explicit, preserve useful
   diagnostics, make invalid states difficult to represent, and maintain
   semantic, keyboard, focus, localization, preference, and recovery behavior.
5. **Add focused proof.** Update tests and fixtures for observable behavior and
   material edge cases. Follow the project's testing layers and avoid brittle
   assertions about incidental implementation details.
6. **Verify and report.** Run the narrowest meaningful checks during the change,
   then the broader project checks justified by its blast radius. Inspect the
   diff and report exact outcomes, unrun checks, assumptions, and residual risk.

## Constraints

- Project context outranks generic framework or platform preference.
- Do not invent component names, token values, APIs, browser support, user
  research, performance results, or test outcomes.
- Do not add a dependency, change a public contract, or alter deployment and
  infrastructure without the authorization required by Core boundaries.
- A unit test cannot by itself prove visual, cross-browser, accessibility, or
  field-performance behavior; retain the evidence boundary.
- Keep unrelated cleanup, migration, and broad formatting outside the change.

## Verification

- Trace every requested behavior and material recovery path to code and an
  appropriate automated or manual check.
- Run project-native format, static, type, unit, integration, browser, build, or
  visual checks only where they provide relevant evidence.
- Inspect keyboard and focus behavior, responsive transitions, localized or
  expanded content, and applicable user preferences when the surface changes.
- Review the final diff for scope, accidental contract changes, unsupported
  assumptions, secrets, generated output, and missing failure handling.

## Exit Criteria

- The requested frontend behavior and material states are implemented in the
  project's architecture with focused verification and a reviewable diff.
- Assumptions, compatibility boundaries, quality evidence, and remaining risks
  are explicit.
- A missing material UX decision, inaccessible project source, unauthorized
  public contract change, or unavailable critical verification blocks a complete
  claim rather than being silently guessed.

## References

- When browser lifecycle, rendering, storage, caching, or progressive enhancement affects the implementation, read [`web-platform-foundations.md`](../../../references/frontend/web-platform-foundations.md).
- When implementing a complex control, form, focus flow, or accessibility fix, read [`web-accessibility-engineering.md`](../../../references/accessibility/web-accessibility-engineering.md).
- When performance is a stated requirement or measured risk, read [`web-performance-engineering.md`](../../../references/frontend/web-performance-engineering.md).

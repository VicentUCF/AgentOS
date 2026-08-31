---
name: frontend-code-review
description: Reviews frontend code or a diff for user-visible correctness, project fit, semantics, maintainability, compatibility, accessibility, performance, and verification gaps. Use for read-only technical review; not for implementing fixes, designing interfaces, or certifying compliance.
---

# Frontend Code Review

## Purpose

Produce prioritized, location-specific frontend findings that distinguish
demonstrated defects from risks requiring runtime or project evidence.

## Activation

- Use when reviewing browser application source, a proposed change, a pull
  request, or supplied verification evidence.
- Use when a frontend-focused assessment is needed across code and user-visible
  behavior rather than one specialized quality domain alone.
- Do not use to implement fixes, create a new interface, perform a complete
  accessibility audit, optimize performance, or approve legal compliance.

## Scope

- Owns review scoping, project-context inspection, change-path analysis,
  evidence-linked findings, severity and confidence, and verification gaps.
- Does not own repository mutation, product-design decisions, exhaustive
  specialist audits, deployment approval, or release authorization.

## Process

1. **Establish the review contract.** Identify the requested scope, changed
   behavior, target environments, acceptance criteria, and evidence supplied.
   Inspect project instructions and the smallest relevant surrounding code.
2. **Trace behavior, not only syntax.** Follow data, state transitions, DOM and
   focus effects, navigation, asynchronous ordering, cleanup, errors, and
   recovery through the changed paths and material edge cases.
3. **Assess project and platform fit.** Check component boundaries, state
   ownership, native semantics, CSS resilience, framework lifecycle, API
   contracts, compatibility assumptions, and test alignment against inspected
   sources rather than preference.
4. **Inspect quality risks.** Evaluate applicable accessibility, localization,
   security-boundary, loading, runtime, and visual-stability implications.
   Escalate specialist concerns without pretending to complete those audits.
5. **Validate available evidence.** Run focused read-only checks when authorized
   and useful. Separate code-proven defects, observed runtime behavior, tool
   output, and unverified hypotheses.
6. **Report by impact.** For each finding include severity, confidence, precise
   location, triggering condition, evidence, user or system impact, and the
   smallest credible correction. List important verification gaps separately.

## Constraints

- Lead with actionable findings; do not bury defects in a general summary.
- Do not report a stylistic preference as a defect unless it violates an
  evidenced project convention or creates observable risk.
- Do not invent browser support, runtime execution, metrics, tests, or hidden
  requirements.
- Do not claim there are no issues beyond the inspected scope and evidence.
- Keep the review read-only unless the user separately requests implementation.

## Verification

- Confirm each finding names a reachable condition, source location, evidence,
  impact, and proportionate remediation.
- Remove duplicates and speculative findings unsupported by code or declared
  uncertainty.
- Check that material behavior, failure states, keyboard and focus effects,
  browser assumptions, and relevant tests were considered.

## Exit Criteria

- The report prioritizes all supported findings and separates blockers, defects,
  risks, and unavailable evidence.
- If the code, diff, project context, or required runtime surface cannot be
  inspected, state the exact review limitation instead of issuing approval.

## References

- When a finding depends on browser semantics or feature support, read [`web-platform-foundations.md`](../../../references/frontend/web-platform-foundations.md).
- When deeper accessibility evidence is required, use the [`frontend-accessibility`](../frontend-accessibility/SKILL.md) Skill instead of embedding its audit.
- When deeper performance diagnosis is required, use the [`frontend-performance`](../frontend-performance/SKILL.md) Skill instead of inferring a bottleneck from code shape alone.

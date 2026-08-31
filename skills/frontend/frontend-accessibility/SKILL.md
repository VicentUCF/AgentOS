---
name: frontend-accessibility
description: Evaluates an implemented Web interface for technical accessibility using inspected code, runtime behavior, automated checks, and manual interaction evidence. Use for frontend accessibility audits and remediation findings; not for visual-only design critique, legal certification, or claiming conformance from automation alone.
---

# Frontend Accessibility

## Purpose

Produce location-specific, testable accessibility findings for an implemented
Web experience and define the evidence needed to verify remediation.

## Activation

- Use when browser application code, a runnable page, or supplied test evidence
  must be evaluated for technical accessibility.
- Use for semantic, keyboard, focus, form, reflow, preference, and
  assistive-technology behavior in an existing implementation.
- Do not use for initial interface design, visual-only critique, legal approval,
  generic code review, or a conformance claim based on incomplete evidence.

## Scope

- Owns audit scope, applicable technical criteria, code and runtime inspection,
  automated and manual evidence, prioritized findings, and remediation
  verification criteria.
- Does not own product-interface design, implementation of fixes, legal
  interpretation, organization-wide conformance, or inaccessible environments.

## Required Inputs

- pages, components, states, and user journeys in scope
- target environments and project accessibility requirements
- inspectable source and, when behavior matters, a runnable surface
- available automated, keyboard, zoom, contrast, and assistive-technology
  evidence

## Process

1. **Define scope and target.** Record included pages, components, states,
   environments, and known limitations. Use the project's standard when present;
   otherwise use WCAG 2.2 Level AA as the engineering target without implying
   legal certification.
2. **Inspect semantic implementation.** Evaluate document structure, native
   elements, accessible names and descriptions, roles, states, values,
   relationships, language, landmarks, headings, images, tables, and status or
   error announcements against the rendered behavior.
3. **Exercise interaction.** Test keyboard order, focus visibility and movement,
   dismissal, escape and recovery, pointer alternatives, forms, validation,
   dynamic updates, routing, and focus restoration across material states.
4. **Exercise presentation resilience.** Check contrast evidence, zoom, reflow,
   text spacing, orientation, reduced motion, forced colors or contrast modes,
   target sizing, content expansion, and non-color communication as applicable.
5. **Combine evidence layers.** Run authorized automated checks, inspect their
   exact findings, and supplement them with manual keyboard, browser, and
   assistive-technology checks. Record untested combinations explicitly.
6. **Report and define remediation proof.** For each finding state criterion or
   user need, severity, confidence, location, reproduction, impact, likely cause,
   smallest credible fix direction, and the manual or automated retest required.

## Constraints

- Automated tools find only a subset of accessibility problems; a clean scan is
  neither conformance nor usability evidence.
- Do not infer rendered names, focus behavior, contrast, reflow, or
  assistive-technology output from source code when runtime evidence is needed.
- Do not force ARIA onto a native element when native semantics and behavior
  satisfy the requirement.
- Do not present WCAG success criteria, techniques, and legal obligations as
  interchangeable authorities.
- Remediation belongs to `frontend-implementation`; preserve audit independence
  and retest the observable behavior after fixes.

## Verification

- Trace every finding to inspectable code or reproducible behavior and to the
  user impact or applicable criterion it affects.
- Confirm critical flows include non-ideal states, dynamic updates, keyboard and
  focus behavior, zoom or reflow, and at least the assistive-technology evidence
  required by project risk.
- Re-run the exposing check after remediation and record remaining limitations.

## Exit Criteria

- Findings are prioritized, reproducible, location-specific, and paired with
  remediation verification evidence.
- Scope, tools, browsers, states, assistive technologies, and untested surfaces
  are explicit.
- Missing runtime or assistive-technology access produces a bounded partial
  audit, never a complete-conformance claim.

## References

- When selecting technical criteria, evidence layers, or manual test coverage, read [`web-accessibility-engineering.md`](../../../references/accessibility/web-accessibility-engineering.md).

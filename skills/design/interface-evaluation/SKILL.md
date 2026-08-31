---
name: interface-evaluation
description: Evaluates an existing interface, prototype, implementation, or supplied test evidence for usability, accessibility, localization resilience, privacy, ethical autonomy, and design consistency. Use for UI/UX audits or feedback interpretation; not for net-new interface design, legal certification, or fabricated compliance claims.
---

# Interface Evaluation

## Purpose

Produce an evidence-linked, prioritized assessment of an existing interface and
a proportionate validation or refinement plan.

## Activation

- Use when reviewing supplied screens, prototypes, flows, implemented UI,
  analytics, usability findings, A/B results, or design feedback.
- Use for heuristic, accessibility, localization, privacy, consistency, or
  cross-context interface reviews.
- Do not use to originate a net-new interface, create assets, perform a complete
  implementation handoff, or claim legal or standards certification.

## Scope

- Owns evaluation scope, task walkthroughs, heuristic inspection, design-system
  consistency review, accessibility and inclusion review, evidence synthesis,
  finding prioritization, and validation recommendations.
- Does not own empirical research execution, statistical experiments, legal
  advice, automated-tool operation, code remediation, or production sign-off.

## Process

1. **Define the review contract.** Record the artifact version, target users,
   critical tasks, environments, design system, stated quality bar, available
   evidence, and surfaces that could not be inspected.
2. **Walk representative tasks.** Inspect entry, comprehension, action,
   feedback, completion, cancellation, recovery, and return paths. Include
   loading, empty, validation, permission, error, and destructive states when
   applicable.
3. **Evaluate the experience.** Apply relevant usability heuristics, content and
   visual hierarchy, interaction consistency, responsive behavior, user control,
   and error prevention. Cite the exact screen, component, state, or evidence for
   every finding.
4. **Evaluate inclusion and trust.** Check applicable WCAG criteria and keyboard,
   focus, zoom, reflow, contrast, target, label, status, and alternative-content
   behavior. Inspect longer translations, RTL or local formats where relevant,
   cultural assumptions, consent, privacy clarity, and deceptive pressure.
5. **Compare with project rules.** Distinguish reuse violations and genuine
   design-system gaps. Do not invent tokens, components, brand rules, or platform
   behavior that were not supplied or inspected.
6. **Prioritize findings.** For each issue state evidence, affected task or user,
   violated principle or requirement, impact, confidence, recommendation, and a
   verification method. Separate confirmed defects from risks and hypotheses.
7. **Choose follow-up evidence.** Recommend the cheapest method that answers the
   unresolved question: expert review, automated check, moderated or unmoderated
   usability test, accessibility testing with disabled users, analytics, or a
   controlled experiment. Do not prescribe A/B testing without adequate traffic,
   a decision metric, and safeguards against misleading interpretation.

## Finding Format

Use this compact structure:

| Field | Meaning |
|---|---|
| Location | Screen, state, component, or evidence source |
| Observation | What is present or missing, without speculation |
| Impact | Affected task and user consequence |
| Basis | Heuristic, criterion, project rule, or supplied evidence |
| Severity | Blocker, high, medium, or low with rationale |
| Confidence | Confirmed, probable, or hypothesis |
| Recommendation | Outcome to achieve, not an unverified cosmetic fix |
| Verification | Evidence that would demonstrate resolution |

## Constraints

- Automated accessibility tools find only a subset of issues; never equate a
  clean automated scan with WCAG conformance or usable accessibility.
- A heuristic review identifies expert findings, not observed user behavior.
- Do not infer causality from an A/B result without checking assignment, sample,
  metric definition, duration, confounds, and practical significance.
- Do not assign severity from visual preference alone.
- Preserve uncertainty and report inaccessible artifacts or missing states.

## Verification

- Every finding points to inspectable evidence and an affected task or user.
- Duplicate findings are consolidated without hiding distinct impacts.
- Severity and confidence are justified separately.
- Recommendations address the cause and include a verification path.
- The final summary states methods used, methods not used, and resulting limits.

## Exit Criteria

- Findings are prioritized, actionable, traceable, and bounded by the available
  evidence.
- The next validation or refinement decision is explicit.
- If the artifact, task, or necessary state cannot be inspected, report the exact
  evidence gap rather than claiming a complete audit.

## References

- When deeper evaluation guidance is needed, read [`interface-design-foundations.md`](../../../references/design/interface-design-foundations.md)
  for heuristics, accessibility, localization, ethics, and method selection.
- When a comparable scenario would improve interpretation, read [`interface-casebook.md`](../../../references/design/interface-casebook.md)
  and preserve its stated confidence and limits.

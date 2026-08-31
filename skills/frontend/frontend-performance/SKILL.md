---
name: frontend-performance
description: Diagnoses and improves frontend loading, responsiveness, rendering, and visual stability from reproducible measurements while preserving behavior and project constraints. Use for a stated budget, regression, or measured performance risk; not for speculative micro-optimization or score-only approval.
---

# Frontend Performance

## Purpose

Turn a defined frontend performance problem into a measured, minimal
intervention with before-and-after evidence and explicit limits.

## Activation

- Use when a project has a performance requirement, budget, regression, field
  signal, slow critical journey, or evidenced loading or runtime risk.
- Use when optimization may affect browser delivery, rendering, JavaScript,
  CSS, images, fonts, caching, or interaction responsiveness.
- Do not use for speculative cleanup, generic code review, backend-only latency,
  or declaring experience quality from a single synthetic score.

## Scope

- Owns performance-question framing, measurement selection, baseline capture,
  frontend bottleneck diagnosis, focused optimization, remeasurement, and
  regression evidence.
- Does not own product prioritization, backend or infrastructure changes,
  analytics consent, deployment, or unsupported claims about real users.

## Required Inputs

- affected user journey, environment, symptom, and desired outcome
- project performance budgets or success criteria when present
- representative build, data, device, network, cache, and interaction conditions
- available field telemetry, lab tooling, traces, bundles, and project checks

## Process

1. **Define the performance question.** Name the affected journey, population or
   test conditions, symptom, metric, target, and non-performance behavior that
   must remain intact. Do not begin with a preferred optimization.
2. **Choose evidence layers.** Prefer field data for real-user impact and lab or
   trace data for controlled diagnosis. Record device, network, cache, build,
   data, viewport, interaction, sample, and tool versions needed for comparison.
3. **Capture a reproducible baseline.** Measure the failing journey repeatedly
   enough to expose variance. Preserve raw evidence and distinguish stable Core
   Web Vitals, lab proxies, diagnostic metrics, and tool-specific scores.
4. **Localize the bottleneck.** Relate the symptom to network and server timing,
   resource discovery and priority, bytes, parsing, style and layout, paint,
   JavaScript tasks, hydration, memory, third parties, caching, or interaction
   scheduling. Mark non-frontend ownership explicitly.
5. **Apply the smallest intervention.** Change only the evidenced cause, retain
   functional and accessibility behavior, and avoid trading one critical metric
   or user group for another without stating the cost.
6. **Remeasure and protect.** Repeat comparable measurements, run regression
   checks, compare distributions or repeated samples rather than a convenient
   run, and add a budget or regression guard where project tooling supports it.
7. **Report evidence and limits.** Provide baseline, intervention, after-state,
   variance, functional checks, source of field or lab data, and any remaining
   hypotheses or rollout monitoring needs.

## Constraints

- Verify current metric definitions and lifecycle when they affect the decision;
  do not freeze a metric set or thresholds into long-lived guidance.
- Lighthouse and similar lab tools are diagnostic evidence, not a substitute for
  field measurement or proof of every interaction.
- Do not fabricate production traffic, percentiles, device coverage, business
  impact, or causal attribution.
- Do not add dependencies, change public behavior, or modify backend,
  infrastructure, analytics, or deployment without the owning authorization.
- Preserve accessibility, correctness, privacy, and maintainability while
  optimizing; report any accepted tradeoff explicitly.

## Verification

- Compare before and after under recorded, equivalent conditions and retain
  enough samples or trace evidence to account for variance.
- Re-run functional, visual, accessibility, and project checks that the
  optimization could affect.
- Confirm the result meets the declared budget or improves the evidenced
  bottleneck without moving unacceptable cost elsewhere.

## Exit Criteria

- The measured problem, baseline, cause, intervention, after-state, regression
  protection, and evidence limitations are explicit.
- If representative measurement cannot be obtained, provide a bounded diagnosis
  and required next evidence instead of claiming an improvement.

## References

- When selecting metrics, evidence layers, or diagnostic surfaces, read [`web-performance-engineering.md`](../../../references/frontend/web-performance-engineering.md).
- When navigation, parsing, rendering, event-loop, caching, or browser lifecycle behavior is material to the diagnosis, read [`web-platform-foundations.md`](../../../references/frontend/web-platform-foundations.md).

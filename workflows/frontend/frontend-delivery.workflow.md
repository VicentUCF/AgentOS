---
name: frontend-delivery
description: Coordinates project inspection, design-readiness decisions, frontend implementation, compatibility and functional verification, technical accessibility, conditional performance work, and final review. Use for end-to-end browser application delivery; not when one focused frontend Skill can complete the request.
---

# Frontend Delivery

## Objective

Deliver a reviewable browser application change from evidenced requirements or
approved design intent through implementation and proportionate quality gates,
without folding orchestration into the frontend Agent or inventing missing
product decisions.

## Activation

- Use when a request spans frontend implementation through coordinated
  compatibility, accessibility, performance, and review evidence.
- Use when several frontend quality concerns must share one scope, acceptance
  record, and completion decision.
- Do not use for a read-only review, standalone audit, compatibility question,
  measured performance task, or implementation that one Skill can own directly.

## Composition

| Capability | Kind | Contribution |
|---|---|---|
| [`agentos-frontend-engineer`](../../agents/frontend/agentos-frontend-engineer.agent.md) | Agent | Applies senior frontend judgment at readiness, tradeoff, and completion gates. |
| [`interface-design-handoff`](../../skills/design/interface-design-handoff/SKILL.md) | Skill | Supplies approved behavior and evidenced project component and token mappings when design is material. |
| [`frontend-implementation`](../../skills/frontend/frontend-implementation/SKILL.md) | Skill | Implements the requested behavior and focused tests in the target project. |
| [`web-platform-compatibility`](../../skills/frontend/web-platform-compatibility/SKILL.md) | Skill | Resolves consequential Web feature adoption and fallback decisions. |
| [`frontend-accessibility`](../../skills/frontend/frontend-accessibility/SKILL.md) | Skill | Evaluates technical accessibility and defines remediation evidence. |
| [`frontend-performance`](../../skills/frontend/frontend-performance/SKILL.md) | Skill | Diagnoses and improves only stated or measured performance risks. |
| [`frontend-code-review`](../../skills/frontend/frontend-code-review/SKILL.md) | Skill | Performs the final evidence-based technical review. |

## Inputs

- user-visible behavior, product outcome, scope, and acceptance criteria
- target repository, project instructions, rendering model, and browser targets
- approved design or established project precedent when interaction is material
- data and API contracts, component and token sources, content, and assets
- available test, runtime, accessibility, compatibility, and performance evidence

Unknown inputs remain assumptions, owned follow-ups, or blockers according to
their impact; they are never converted into invented project facts.

## Stages

### 1. Inspect and Frame

- Mode: `sequential`
- Uses: `agentos-frontend-engineer`
- Produces: inspected architecture and working-tree evidence, task and state
  scope, project constraints, browser targets, acceptance evidence, risks, and
  unresolved owners.
- Continue when: the requested behavior and affected system are traceable. Stop
  when inaccessible project context or an unauthorized public-contract change
  prevents a safe implementation.

### 2. Establish Design Readiness

- Mode: `sequential`, conditional
- Uses: `agentos-frontend-engineer` and `interface-design-handoff` when an
  approved design must be mapped to the real project system.
- Produces: reusable project precedent or an implementation-ready handoff,
  explicit reversible implementation choices, and material design gaps.
- Continue when: the implementation can proceed without inventing material
  interaction, content, components, or visual values. Redirect material gaps to
  the design owner; do not silently expand frontend authority.

### 3. Implement in Verified Slices

- Mode: `sequential`
- Uses: `frontend-implementation`
- Produces: focused application changes, tests, state and recovery coverage, and
  incremental check results.
- Continue when: requested behavior is implemented, newly introduced failures
  are resolved, and the diff remains within scope.

### 4. Verify Behavior and Compatibility

- Mode: `sequential`
- Uses: project verification and `web-platform-compatibility` only for
  consequential or uncertain features.
- Produces: functional, build, browser, responsive, and compatibility evidence;
  any enhancement or fallback contract; and explicit unavailable checks.
- Continue when: critical behavior and target-environment assumptions are proven
  at a level proportionate to risk.

### 5. Evaluate and Remediate Accessibility

- Mode: `sequential`
- Uses: `frontend-accessibility`, then `frontend-implementation` for supported
  findings, followed by focused retesting.
- Produces: scoped findings, remediation changes, and automated and manual
  retest evidence with limitations.
- Continue when: blocker and high-impact issues introduced or exposed by the
  change are resolved, or an identified owner explicitly accepts the residual
  risk without a false conformance claim.

### 6. Measure Performance When Justified

- Mode: `sequential`, conditional
- Uses: `frontend-performance`
- Produces: a reproducible baseline, causal diagnosis, minimal intervention,
  before-and-after evidence, and regression protection.
- Continue when: a stated budget, regression, or measured risk is satisfied or
  honestly reported. Skip when no performance requirement or evidence justifies
  optimization, and record that decision.

### 7. Review and Package Evidence

- Mode: `sequential`
- Uses: `frontend-code-review` and `agentos-frontend-engineer`
- Produces: prioritized final findings, resolved defects, exact verification
  results, compatibility posture, accessibility and performance scope, diff
  inspection, assumptions, and remaining risks.
- Continue when: no known newly introduced blocker remains and every completion
  claim is supported by named evidence.

## Merge and Decisions

- The task identifier, acceptance criteria, state inventory, affected paths, and
  evidence record are shared keys; stages reference them rather than duplicating
  their content.
- Project contracts and observed behavior outrank framework convention. Approved
  design intent owns material interaction decisions; frontend evidence owns
  feasibility and implementation tradeoffs.
- Compatibility, accessibility, or performance findings return only to the
  earliest owning stage. A failed check is fixed, narrowed to a proven
  pre-existing condition, or reported as incomplete.
- Specialized security, backend, infrastructure, design-system contract, and
  release decisions are handed to their owner rather than absorbed by this
  workflow.

## Verification

- Trace acceptance criteria and material states through implementation, tests,
  browser and compatibility evidence, accessibility results, conditional
  performance evidence, and final review.
- Confirm project-native checks ran after the last relevant change and record
  exact commands and outcomes.
- Inspect the final diff for scope, unrelated work, generated artifacts, secrets,
  contract changes, unsupported claims, and missing recovery behavior.
- Distinguish source inspection, automated output, manual browser behavior,
  assistive-technology evidence, lab measurements, and field data.

## Completion Conditions

- The requested frontend behavior and material recovery paths are implemented in
  the target project's architecture and supported by proportionate evidence.
- Compatibility posture, accessibility scope, performance decision, tests,
  assumptions, and residual risks are explicit.
- Material design gaps, unauthorized public-contract changes, unavailable
  critical environments, unresolved introduced blockers, or failed verification
  prevent a complete-delivery claim.

---
name: interface-design-delivery
description: Coordinates evidence-aware interface design, evaluation and refinement, optional asset production, and design-system handoff into an implementation-ready UI/UX package. Use for end-to-end application interface delivery; not when one focused design Skill can produce the requested outcome.
---

# Interface Design Delivery

## Objective

Deliver an evaluated, accessible, ethical, and project-aligned interface package
from user and product requirements without embedding orchestration in the UI/UX
Agent or coupling the canonical process to a design vendor or frontend framework.

## Activation

- Use when the requested outcome spans requirements or sketches through
  wireframes or screens, evaluation and refinement, any required interface
  assets, and implementation handoff.
- Do not use for a standalone audit, asset request, screen-flow design, or
  handoff that one Skill can complete directly.

## Composition

| Capability | Kind | Contribution |
|---|---|---|
| [`agentos-ui-ux-designer`](../../agents/design/agentos-ui-ux-designer.agent.md) | Agent | Applies user-centered product-design judgment at stage gates and tradeoffs. |
| [`interface-design`](../../skills/design/interface-design/SKILL.md) | Skill | Produces the brief, architecture, flows, screen/state inventory, and wireframe-ready design. |
| [`interface-evaluation`](../../skills/design/interface-evaluation/SKILL.md) | Skill | Evaluates the design and supplied evidence and prioritizes refinements. |
| [`interface-asset-production`](../../skills/design/interface-asset-production/SKILL.md) | Skill | Produces only the justified, approved interface assets and manifest. |
| [`interface-design-handoff`](../../skills/design/interface-design-handoff/SKILL.md) | Skill | Maps approved design intent to project tokens and components and packages acceptance criteria. |

## Inputs

- product outcome, user tasks, supplied user evidence, and success signals
- requirements, content, data, business rules, sketches, or existing artifacts
- target platforms, contexts, languages, and accessibility needs
- project design system, brand constraints, component library, and asset sources
- desired fidelity, delivery format, validation scope, and project owners

Unknown inputs remain assumptions or blockers according to their decision impact.

## Stages

### 1. Frame and Design

- Mode: `sequential`
- Uses: `agentos-ui-ux-designer`, then `interface-design`
- Produces: a bounded brief, evidence and assumption record, task and information
  model, screen/state inventory, responsive behavior, wireframe-ready
  specification, and validation hypotheses.
- Continue when: critical tasks and constraints are traceable and the design is
  explicit enough to evaluate. Stop if a missing primary user, task, or governing
  constraint would materially change the solution.

### 2. Evaluate and Refine

- Mode: `sequential`
- Uses: `interface-evaluation`, with `agentos-ui-ux-designer` resolving documented
  design tradeoffs.
- Produces: evidence-linked findings, prioritized changes, revised design
  artifacts, and remaining validation needs.
- Continue when: blocker and high-impact findings are resolved or accepted by an
  identified owner with rationale; unresolved research questions remain visible.
  Iterate within this stage only when new evidence changes the design.

### 3. Produce Required Assets

- Mode: `sequential`, conditional
- Uses: `interface-asset-production`
- Produces: approved interface assets and a provenance, rights, variant, and
  accessible-use manifest.
- Continue when: the design requires assets not already available in the project
  system. Otherwise skip this stage and record the reused assets.

### 4. Prepare Handoff

- Mode: `sequential`
- Uses: `interface-design-handoff`
- Produces: verified project-component and token mappings, behavior and content
  specifications, asset references, genuine system gaps, acceptance criteria,
  and unresolved ownership decisions.
- Continue when: the implementation owner can build and verify the approved
  experience without inventing material design behavior or values.

## Merge and Decisions

- The design brief, task model, screen/state identifiers, and decision log are the
  shared keys across stages; later artifacts reference them instead of duplicating
  their content.
- Supplied user evidence and applicable standards outrank aesthetic preference.
  Project design-system evidence outranks familiar external library conventions.
- Conflicts affecting task success, accessibility, autonomy, or project contracts
  return to the earliest owning stage. Cosmetic disagreements that do not change
  those outcomes are recorded without restarting the workflow.
- Vendor-tool synchronization and frontend implementation occur after canonical
  handoff through the appropriate runtime adapter and project engineering process.

## Verification

- Trace requirements and user tasks through screens, states, evaluation findings,
  asset identifiers, component/token mappings, and acceptance criteria.
- Confirm non-ideal states, responsive behavior, keyboard and focus behavior,
  localization resilience, consent and privacy surfaces, and user preferences.
- Distinguish inspected evidence, expert judgment, design hypotheses, automated
  results, and actual user-test evidence.
- Verify that no stage claims inaccessible artifacts, unavailable project
  components, unknown asset rights, or unrun tests as complete.

## Completion Conditions

- The approved design package supports the primary tasks and material recovery
  paths across its stated contexts.
- Blocker and high-impact evaluation findings are resolved or explicitly accepted
  by an owner.
- Required assets are traceable and approved, and the handoff maps to the real
  project system with explicit gaps.
- Acceptance evidence and remaining research, system, or implementation risks are
  documented.
- A missing design-system source, unresolved asset right, inaccessible critical
  artifact, or decision-critical evidence gap blocks a complete-delivery claim.

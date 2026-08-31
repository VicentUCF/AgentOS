---
name: workflow-name
description: Coordinates multiple capabilities toward a defined outcome. Use when the work requires their sequencing, parallel execution, or synthesis.
---

<!--
Replace both sample metadata values. Use a stable lowercase kebab-case
identifier. Coordinate capabilities here; keep each Agent's perspective and
each Skill's internal process in its canonical file.
-->

# Workflow Title

## Objective

[State the outcome that requires coordinated capabilities.]

## Activation

- Use when: [conditions that require orchestration]
- Do not use for: [work a single capability can complete directly]

## Composition

| Capability | Kind | Contribution |
|---|---|---|
| `[canonical path or identifier]` | Agent / Skill / Instruction | [Owned contribution] |

## Stages

<!--
Define only the necessary stages. Mark independent work as parallel and state
how its outputs rejoin; otherwise keep stages sequential. Fan out only when the
independent contribution justifies the additional model and context cost. Give
each participant focused constraints, artifacts, evidence, and output needs;
handoffs should contain structured findings and artifact references rather than
transcripts. See `../core/context-engineering.md`.
-->

### 1. [Stage Name]

- Mode: `sequential` or `parallel`
- Uses: [capabilities from Composition]
- Produces: [evidence, decision, or handoff]
- Continue when: [stage gate]

### 2. [Stage Name]

- Mode: `sequential` or `parallel`
- Uses: [capabilities from Composition]
- Produces: [evidence, decision, or handoff]
- Continue when: [stage gate]

## Merge and Decisions

- [How parallel outputs are reconciled, when applicable]
- [Who or what resolves conflicting evidence]
- [Decision that stops, retries, or redirects the workflow]

## Verification

- [Checks applied to the composed outcome]
- [Evidence required before completion]

## Completion Conditions

- [Observable final outcome]
- [Required handoff or report]
- [Blocking condition that must remain explicit]

---
name: interface-design
description: Translates evidenced user goals, product requirements, and interface constraints into information architecture, task flows, screen and state inventories, responsive behavior, and wireframe-ready specifications. Use for a new or materially reworked application UI; not for auditing an existing design, producing standalone assets, or implementing frontend code.
---

# Interface Design

## Purpose

Produce a traceable interface specification that converts user and product needs
into coherent flows, screens, states, content priorities, and responsive behavior
ready for prototyping or detailed visual design.

## Activation

- Use when a new application experience, feature flow, screen family, or material
  information-architecture change must be designed.
- Use when supplied requirements or sketches need to become a screen inventory,
  user flow, wireframe, or structured view specification.
- Do not use to audit an existing interface, create a standalone asset set, map
  an approved design to a design system, or implement production code.

## Scope

- Owns design framing, evidence-aware scenarios, task and navigation models,
  information architecture, screen/state coverage, responsive decisions,
  wireframe-ready structure, and validation hypotheses.
- Does not own user-research execution, empirical findings, visual-asset
  production, frontend implementation, vendor-tool operations, or design-system
  authoring.

## Required Inputs

Collect what exists; do not block on every optional item:

- product outcome and primary user task
- target users and the evidence supporting their needs
- platforms, viewports, input modes, languages, and operating contexts
- content, data, permissions, business rules, and technical constraints
- existing design-system components, tokens, brand rules, and known patterns
- success signals, risks, examples, sketches, analytics, or prior findings

Label missing decision-critical inputs as assumptions or open questions. Do not
invent research to fill them.

## Process

1. **Frame the design brief.** Restate the intended outcome, primary task, scope,
   supplied evidence, assumptions, constraints, and explicit exclusions. Define
   what successful task completion means before drawing screens.
2. **Model users and scenarios from evidence.** Capture relevant goals,
   proficiency, access needs, language, device and input conditions, and failure
   risks. Use a provisional scenario rather than a fictional demographic persona
   when research is absent.
3. **Map information and tasks.** Define content objects, hierarchy, entry points,
   the critical path, alternate paths, exits, permissions, and recovery. Prefer
   recognition, clear feedback, and reversible actions.
4. **Inventory screens and states.** For every step, specify purpose, content
   priority, components or regions, primary and secondary actions, navigation,
   validation, and transitions. Include relevant loading, empty, partial, error,
   permission, offline, success, and destructive-confirmation states.
5. **Design responsive and contextual behavior.** Start from content and task
   priority, then define layout changes at the points where the content no longer
   works. Account for viewport, pointer, keyboard, zoom, text expansion, motion
   and contrast preferences, and orientation when they matter. Prefer explicit
   user settings and system-expressed preferences over inferred sensitive
   context.
6. **Specify wireframes.** Produce a diagram, structured Markdown, JSON, or
   low-fidelity view representation that makes hierarchy, grouping, sequence,
   and behavior unambiguous without pretending unsupported visual precision.
7. **Attach design rationale and validation.** Trace major decisions to evidence
   or marked hypotheses. Define the tasks, edge cases, accessibility checks, and
   outcome signals that should validate the design.

## Output Contract

Return the applicable subset of:

- design brief with evidence, assumptions, and open questions
- primary scenario and task-success definition
- information architecture and user-flow diagram
- screen and state inventory
- per-screen wireframe specification
- responsive and contextual behavior matrix
- accessibility, localization, privacy, and ethical considerations
- design-system reuse notes and unresolved gaps
- validation plan and handoff recommendation

## Constraints

- Preserve an existing project design system unless evidence justifies a gap.
- Do not infer disability, location, behavior, ambient conditions, or other
  sensitive context for personalization without a legitimate, transparent, and
  user-controlled basis.
- Do not treat mobile as a scaled desktop or desktop as an enlarged mobile view.
- Do not omit non-ideal states or use color, hover, gesture, or iconography as the
  only carrier of important meaning.
- Keep output tool-neutral; runtime adapters own Figma, Sketch, Storybook, image
  generation, export, and storage mechanics.

## Verification

- Trace every required task to an entry point, complete path, outcome, and
  recovery or exit.
- Check screen/state coverage against business rules, permissions, asynchronous
  operations, and failure modes.
- Walk the critical path with keyboard, touch or pointer, zoom/reflow, longer
  localized content, and applicable user preferences in mind.
- Confirm that every major decision cites supplied evidence or is visibly marked
  as a hypothesis requiring validation.

## Exit Criteria

- The interface model is internally consistent and sufficiently explicit for a
  prototype, evaluation, or detailed design pass.
- Critical unknowns, system gaps, and validation needs remain visible.
- If the primary task, target users, or governing constraints cannot be
  established without materially changing the design, report the blocker instead
  of fabricating a complete solution.

## References

- When a decision needs deeper guidance, read [`interface-design-foundations.md`](../../../references/design/interface-design-foundations.md)
  for usability, responsive, accessibility, localization, ethical, or evaluation
  knowledge.
- When an analogous product scenario would help compare options, read [`interface-casebook.md`](../../../references/design/interface-casebook.md)
  and treat cases as bounded evidence, not universal templates.

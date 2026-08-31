---
name: interface-design-handoff
description: Maps an approved interface design to an existing project's semantic tokens and components and produces an implementation-ready, tool-neutral specification of behavior, states, content, assets, accessibility, and genuine system gaps. Use after design direction exists; not for initial UX synthesis, design-system authoring, or application coding.
---

# Interface Design Handoff

## Purpose

Turn approved design intent into a traceable specification that developers can
implement with the project's real design system and verify without guessing.

## Activation

- Use when approved screens, flows, or prototypes must be mapped to existing
  components, tokens, assets, and implementation acceptance criteria.
- Use when reconciling design artifacts with a component library, documented
  design system, or code-backed UI inventory.
- Do not use for initial interface design, evaluative review, asset creation,
  design-system library authoring, or production code implementation.

## Scope

- Owns inspected-system inventory, component and token mapping, behavior and
  state specifications, gap classification, asset references, implementation
  acceptance criteria, and handoff completeness.
- Does not own proprietary tool writes, component-library implementation,
  framework conventions, repository changes, or approval of new public design
  system contracts.

## Required Inputs

- approved design artifact and version
- task flow and screen/state inventory
- accessible design intent and content source
- actual project tokens, components, variants, patterns, and usage guidance
- asset manifest and relevant platform or engineering constraints

Missing project artifacts are evidence gaps. Do not replace them with familiar
framework defaults.

## Process

1. **Freeze the handoff scope.** Record artifact versions, target platforms,
   included screens and states, intended breakpoints or layout transitions,
   owners, and known unresolved design decisions.
2. **Inspect the real system.** Retrieve the smallest sufficient set of project
   tokens, components, stories, examples, and constraints. Record source paths or
   artifact identifiers so mappings can be verified.
3. **Map before proposing.** For each UI region, identify an existing component,
   variant, composition pattern, and semantic token mapping. Prefer semantic
   roles such as text, surface, action, danger, focus, and spacing intent over
   copying raw visual values.
4. **Classify gaps.** Separate missing documentation, an unsupported composition,
   a missing component variant, a missing semantic token, and a truly new
   component. Provide evidence and downstream impact; do not silently create
   parallel components or tokens.
5. **Specify the contract.** Document component hierarchy, properties, variants,
   interaction and focus behavior, validation, asynchronous and error states,
   responsive changes, content rules, localization behavior, asset identifiers,
   and accessibility semantics.
6. **Produce implementation-neutral artifacts.** Use structured Markdown, JSON,
   diagrams, or project-native specifications. Runtime adapters may synchronize
   them with Figma, Storybook, code repositories, or other tools without changing
   the canonical design intent.
7. **Define acceptance evidence.** State functional, visual, responsive,
   accessibility, localization, and design-system checks. Identify what requires
   human review, automated comparison, assistive-technology testing, or user
   validation.

## Handoff Package

Include, as applicable:

- artifact scope, version, and decision log
- screen-to-component and state-to-variant matrix
- semantic token mapping with source references
- behavior, keyboard, focus, validation, loading, empty, error, and success specs
- responsive, content, localization, and motion behavior
- asset manifest references and accessible-use guidance
- evidenced design-system gaps with proposed owners
- acceptance criteria, verification methods, and unresolved blockers

## Constraints

- Never invent component names, token values, supported variants, breakpoints, or
  project conventions.
- Do not substitute screenshots or coordinates for semantic structure and
  behavior.
- Do not declare handoff complete when important interaction, responsive,
  accessibility, content, or failure-state behavior remains implicit.
- Keep Figma, Sketch, Storybook, API, export, storage, and framework mechanics in
  adapters, Instructions, or project context.
- Escalate design-system additions to the system's owning process; this Skill
  documents gaps but does not authorize public contract changes.

## Verification

- Trace every approved screen and state to project components, tokens, assets,
  behavior, and acceptance evidence.
- Validate mappings against inspected sources rather than names alone.
- Check that gaps do not duplicate an existing component, variant, token, or
  composition pattern.
- Walk the critical flow across responsive modes, keyboard and focus order,
  localized content, error recovery, and applicable user preferences.
- Review the package with the implementation owner and retain unresolved
  decisions explicitly.

## Exit Criteria

- An implementation owner can build and verify the approved experience without
  inventing design behavior or visual values.
- All system gaps, assumptions, ownership decisions, and blocked mappings are
  explicit.
- If the project design system or approved artifact cannot be inspected, report
  the handoff as partial rather than fabricating a complete mapping.

## References

- When deeper handoff guidance is needed, read [`interface-design-foundations.md`](../../../references/design/interface-design-foundations.md)
  for semantic tokens, accessibility, responsive rules, localization, and
  acceptance methods.

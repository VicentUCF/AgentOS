---
name: agent-ecosystem-design
description: Designs, extends, and reviews runtime-independent agent ecosystem capabilities. Use when creating or changing agents, skills, workflows, instructions, references, templates, schemas, evals, or adapters; reorganizing capability architecture; reducing duplication; improving discovery; or evolving capability contracts. Do not use for ordinary application development that does not change the agent ecosystem.
---

# Agent Ecosystem Design

## Purpose

Use this process to evolve an agent ecosystem without eroding ownership,
discoverability, context efficiency, or runtime independence. It governs changes
to ecosystem capabilities; it does not define a persona and does not apply merely
because an ordinary engineering task is performed by an agent.

## Authority

Before applying this skill, read the repository's root
[`AGENTS.md`](../../../AGENTS.md) and the relevant Core contracts. Treat
[`core/definitions.md`](../../../core/definitions.md) as the source of truth for
classification and load the other Core documents required by the task. Project
context and repository-controlled precedence remain authoritative.

Do not restate or weaken Core in a lower layer. Link to the canonical owner when
a rule already exists.

## Process

### 1. Inspect

- Inspect the target repository, requested scope, and current working tree.
- Read the root guidance, relevant Core contracts, applicable project
  instructions, and any non-empty templates or schemas.
- Inspect the existing ecosystem structure and the metadata of related
  capabilities. Load full capability bodies only when they are plausible matches.
- Identify the files permitted to change and the verification available for
  them.

Do not design a capability in isolation from the ecosystem it will join.

### 2. Classify

Apply the concept model and decision tree in
[`core/definitions.md`](../../../core/definitions.md). Record one primary
classification from:

```text
Core
Agent
Skill
Workflow
Instruction
Reference
Adapter
Eval
Project Context
```

State the responsibility included, responsibilities excluded, and adjacent
capabilities. If the proposal needs multiple primary responsibilities, split it
along the canonical boundaries instead of creating a hybrid artifact.

### 3. Search Before Creating

Search names, descriptions, responsibilities, and supporting knowledge for:

- equivalent capabilities
- overlapping triggers or responsibilities
- reusable processes and knowledge
- related references, templates, schemas, and evals

Compare behavior and ownership, not only names. Prefer extending the canonical
owner over creating a near-duplicate. Create a new capability only when the gap
has a distinct responsibility, activation boundary, or reusable outcome.

### 4. Research When Required

Research when repository evidence and existing ecosystem knowledge cannot support
the design. Prefer, in order:

1. official specifications and documentation
2. respected engineering repositories
3. established standards
4. high-quality domain implementations

Record the sources that materially affected the design. Separate portable
patterns from project- or runtime-specific conventions, and do not turn external
implementation details into canonical behavior without local justification.

### 5. Design the Minimum Capability

Define the smallest coherent capability by specifying:

- the concrete problem and intended outcome
- precise activation conditions and important exclusions
- owned and explicitly unowned responsibilities
- relationships to existing capabilities
- required inputs, evidence, outputs, and exit criteria
- the observable behavior an eval could exercise

Design context in layers:

```text
discovery metadata -> focused entrypoint -> on-demand supporting knowledge
```

Keep metadata discriminating and the entrypoint sufficient for the common path.
Move substantial conditional knowledge to references only when it is genuinely
needed. Do not create placeholder resources or speculative authoring layers.

Reject designs that require giant agents, giant skills, manual catalogs, hidden
routing, unnecessary orchestration, or abstractions justified only by possible
future use.

### 6. Place Knowledge Correctly

Use Core definitions as the authority and apply this placement rule:

```text
global contract  -> Core
perspective      -> Agent
process          -> Skill
orchestration    -> Workflow
constraint       -> Instruction
deep knowledge   -> Reference
runtime behavior -> Adapter
validation       -> Eval
local facts      -> Project Context
```

Assign each piece of guidance one canonical owner. Other layers may link to that
owner but should not copy it. In particular, keep complete methodologies out of
agents, persona instructions out of skills, and composition logic out of both.

### 7. Implement

- Follow existing, non-empty templates and schemas when they are authoritative.
- If no usable contract exists, derive the minimal structure from Core,
  repository conventions, and the researched patterns.
- Use only metadata required for discovery or by an existing schema. Without a
  repository contract, start with `name` and `description` rather than inventing
  fields.
- Make descriptions say what the capability does and when it applies. Include a
  concise exclusion when it prevents likely misactivation; do not summarize the
  whole process in metadata.
- Keep references direct, conditional, and discoverable from the entrypoint.
- Preserve unrelated work and create no infrastructure beyond the demonstrated
  need and requested scope.

### 8. Verify Architecture

Re-read every changed capability together with its adjacent capabilities. Verify
with repository evidence that:

- classification matches `core/definitions.md`
- responsibilities are cohesive and do not overlap unnecessarily
- existing capabilities and knowledge are reused where appropriate
- metadata supports accurate discovery and avoids unrelated activation
- progressive disclosure limits default context
- canonical layers contain no unnecessary runtime or project coupling
- Core boundaries and repository precedence are preserved
- links, metadata, templates, and schemas are valid where applicable
- the diff contains only the smallest coherent change

Do not use plausible wording as proof. Run the repository's meaningful validators
when they exist, inspect the final diff, and report unavailable checks.

### 9. Evaluate

Decide whether the capability needs an eval now, later, or not at all. Favor an
eval when the capability makes consequential classifications, choices, or
structured outputs that can regress.

Define the observable behavior and failure modes even when eval implementation is
out of scope. Do not create an eval that only checks headings, keywords, or the
existence of a file; validation must exercise the intended contract.

### 10. Report

Report concisely:

- capabilities created or modified
- classification and important boundary decisions
- existing capabilities or knowledge reused
- external references that materially informed the change
- verification performed and its results
- remaining architectural risks or deferred eval work

## Common Rationalizations

| Rationalization | Architectural reality |
|---|---|
| "Creating a new capability is faster than searching." | Near-duplicates make discovery ambiguous and create permanent maintenance cost. |
| "The agent should contain the workflow so it is self-contained." | Agents own perspective; embedding the process breaks composition and loads methodology whenever the perspective is used. |
| "We may need this abstraction later." | Hypothetical reuse is not evidence. Add the smallest capability required now. |
| "This runtime convention is the standard." | Runtime mechanics belong in adapters unless the canonical contract independently requires them. |
| "More context makes the capability safer." | Irrelevant context competes with applicable guidance; load depth on demand. |
| "We can add evaluation after the design stabilizes." | The eval file may wait, but the intended observable behavior must be clear before implementation. |
| "It is only Markdown, so verification is unnecessary." | These files control behavior. Re-reading, metadata checks, link checks, and diff review are meaningful verification. |

## Architectural Red Flags

- Every new problem becomes a new agent.
- A skill repeats an existing process with different terminology.
- An agent selects, invokes, or chains other agents for ordinary work.
- One entrypoint combines identity, workflow, deep knowledge, and runtime tools.
- Discovery metadata is vague enough to trigger on normal application work.
- All supporting references are loaded regardless of task relevance.
- Canonical capabilities name runtime commands or vendor mechanics without a
  portable reason.
- The same rule or knowledge is copied across multiple layers.
- A capability requires a manually maintained global catalog to be found.
- Completion is asserted without evidence, exit criteria, or a meaningful
  verification path.

## Exit Criteria

The ecosystem change is complete only when:

- [ ] The primary classification and canonical owner are explicit.
- [ ] Agent perspective and skill process remain separate where both exist.
- [ ] No equivalent capability or reusable knowledge was overlooked.
- [ ] Activation metadata is precise and excludes unrelated application work.
- [ ] The common path is lean and conditional detail is disclosed progressively.
- [ ] Runtime-specific and project-specific behavior remains in its owning layer.
- [ ] Core is referenced rather than duplicated or weakened.
- [ ] Verification evidence matches the changed artifact and all failures are
      resolved or reported.
- [ ] Eval need and observable behavior have been considered.
- [ ] Final status and diff show no unrelated changes.

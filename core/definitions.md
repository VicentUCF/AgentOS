# Definitions

Canonical vocabulary for the ecosystem. These definitions are the source of truth for where future guidance belongs.

## Concept Model

```text
Core        = GLOBAL CONTRACT
Agent       = WHO / PERSPECTIVE
Skill       = HOW / PROCESS
Workflow    = ORCHESTRATION
Instruction = CONSTRAINT
Reference   = DEEP KNOWLEDGE
Adapter     = RUNTIME INTEGRATION
Eval        = BEHAVIOR VALIDATION
Project     = PROJECT-SPECIFIC CONTEXT
```

## Core

- **Responsibility:** Defines ecosystem-wide rules that every capability must respect.
- **Belongs here:** Generic principles, safety boundaries, verification rules, Git defaults, coding standards, and canonical vocabulary.
- **Does not belong here:** Runtime behavior, framework guidance, language style, project commands, detailed procedures, templates, schemas, or domain knowledge.
- **Adjacent concepts:** Core constrains all other layers. Lower layers may specialize core but must not weaken it.
- **Canonical location:** `core/`

## Agent

- **Responsibility:** Provides a specialized engineering perspective.
- **Canonical identity:** AgentOS-provided agent names use
  `agent-os-<role>` in lowercase kebab-case so they remain distinguishable from
  agents created outside the library.
- **Belongs here:** Role, scope, review lens, decision posture, output expectations, and when the perspective is useful.
- **Does not belong here:** Step-by-step execution processes, tool-specific mechanics, broad orchestration, or reusable technical references.
- **Adjacent concepts:** Agents may use skills. Workflows may compose agents. Agents must not become routers for other agents by default.
- **Canonical location:** `agents/**/*.agent.md`

## Skill

- **Responsibility:** Defines a reusable execution process.
- **Belongs here:** Trigger conditions, ordered steps, decision points, evidence requirements, exit criteria, and optional process helpers.
- **Does not belong here:** General role identity, project policy, deep background knowledge, or runtime integration.
- **Adjacent concepts:** Agents and workflows invoke skills. Skills may reference instructions and load references only when needed.
- **Canonical location:** `skills/**/SKILL.md`

## Workflow

- **Responsibility:** Orchestrates multiple capabilities toward an outcome.
- **Belongs here:** Sequencing, parallelization rules, handoff points, merge/synthesis steps, and completion gates.
- **Does not belong here:** Single-role perspective, low-level technical guidance, or runtime-specific tool calls.
- **Adjacent concepts:** Workflows compose agents, skills, and instructions. They coordinate; they do not replace the responsibilities of the parts.
- **Canonical location:** `workflows/`

## Instruction

- **Responsibility:** Defines constraints for a technology, project class, repository area, or operating mode.
- **Belongs here:** Framework conventions, language rules, repository policies, command selection, compatibility constraints, and project-specific quality bars.
- **Does not belong here:** Generic ecosystem principles, reusable process steps, or long-form reference material.
- **Adjacent concepts:** Skills execute within applicable instructions. Project context overrides generic instructions when more specific.
- **Canonical location:** `instructions/`

## Reference

- **Responsibility:** Provides deep supporting knowledge loaded on demand.
- **Belongs here:** Standards, API notes, architecture background, checklists, examples, decision records, and detailed domain documentation.
- **Does not belong here:** Always-on rules, primary workflow steps, or capability discovery metadata.
- **Adjacent concepts:** Skills, agents, workflows, and instructions may link to references. References inform execution but do not override higher-precedence rules.
- **Canonical location:** `references/`

## Adapter

- **Responsibility:** Integrates the ecosystem with a specific runtime, agent host, tool protocol, or platform.
- **Belongs here:** Runtime commands, tool invocation formats, permission models, environment setup, and host-specific compatibility behavior.
- **Does not belong here:** Canonical engineering rules, project conventions, or generic process definitions.
- **Adjacent concepts:** Adapters translate core, agents, skills, workflows, and instructions into a runtime without changing their meaning.
- **Canonical location:** `adapters/`

## Eval

- **Responsibility:** Validates that ecosystem behavior matches the intended contract.
- **Belongs here:** Test cases, fixtures, scoring criteria, expected outputs, regression checks, and behavioral probes.
- **Does not belong here:** Production execution instructions, project implementation details, or general documentation.
- **Adjacent concepts:** Evals verify agents, skills, workflows, adapters, and core compliance.
- **Canonical location:** `evals/`

## Project Context

- **Responsibility:** Captures the target repository's actual rules, tools, architecture, and current state.
- **Belongs here:** Local commands, dependency policies, code ownership, generated-file rules, framework conventions, existing patterns, and active user changes.
- **Does not belong here:** Global ecosystem contracts or reusable capabilities unless they are copied into the project intentionally.
- **Adjacent concepts:** Project context has highest repository-controlled precedence. All generic guidance must adapt to it.
- **Canonical location:** The target project's own instructions, docs, configuration, and source tree.

## Classification Decision Tree

Use this before creating or expanding any capability:

```text
Is it a rule every engineering task must respect?
  -> Core

Is it a project, language, framework, platform, or repository constraint?
  -> Instruction or Project Context

Is it a reusable step-by-step method for doing work?
  -> Skill

Is it a specialized viewpoint or reviewer role?
  -> Agent

Does it coordinate multiple agents, skills, or phases?
  -> Workflow

Is it detailed background or source material loaded only when needed?
  -> Reference

Does it adapt the ecosystem to a specific runtime or tool host?
  -> Adapter

Does it test whether behavior meets the contract?
  -> Eval
```

## Common Classification Rules

- Technical methodology -> Skill.
- Engineering perspective -> Agent.
- Framework convention -> Instruction.
- Multi-step composition -> Workflow.
- Supporting documentation -> Reference.
- Tool-host behavior -> Adapter.
- Repository-specific command -> Project Context or Instruction.
- Behavioral regression check -> Eval.
- Rule that must survive every project and runtime -> Core.

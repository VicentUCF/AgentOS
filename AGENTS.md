# Agent Ecosystem

This repository contains a modular ecosystem of agents, skills, workflows, instructions, references, and runtime adapters.

Keep this file stable and minimal. Detailed rules belong in `core/`.

## Architecture

```text
core/          → global principles, boundaries, and verification
agents/        → specialized perspectives
skills/        → reusable execution processes
workflows/     → orchestration
instructions/  → technology and project constraints
references/    → deep knowledge loaded on demand
adapters/      → runtime-specific integration
evals/         → capability evaluation
```

Responsibilities must remain separated.

## Discovery

Do not preload the ecosystem.

For non-trivial tasks:

1. Inspect the target project and understand the task.
2. Identify the relevant domains.
3. Load applicable instructions.
4. Discover relevant workflows, agents, and skills from their metadata.
5. Load only the required capabilities.
6. Load references only when necessary.
7. Execute and verify.

Discover agents from:

```text
agents/**/*.agent.md
```

Discover skills from:

```text
skills/**/SKILL.md
```

Discover workflows, instructions, and references dynamically.

Do not maintain capability catalogs in this file.

## Composition

Agents define perspectives.

Skills define processes.

Workflows orchestrate capabilities.

Agents may use skills.

Agent-to-agent routing should not be the default. Multi-agent coordination belongs in workflows or runtime adapters.

## Project Context

Project-specific rules and conventions take precedence over generic ecosystem preferences.

Inspect the project before modifying it. Do not assume frameworks, tools, commands, or architecture.

Keep changes focused and preserve unrelated work.

## Core Contract

Always follow:

```text
core/principles.md
core/boundaries.md
core/verification.md
core/git-workflow.md
core/coding-standards.md
core/definitions.md
```

Load the relevant documents according to the task.

## Precedence

When repository-controlled guidance conflicts:

```text
project rules
    ↓
project AGENTS.md / instructions
    ↓
ecosystem core
    ↓
workflow
    ↓
agent
    ↓
skill
    ↓
reference
```

Lower layers must not override higher-level boundaries.

## Runtime Independence

Canonical ecosystem knowledge belongs in:

```text
core/
agents/
skills/# Agent Ecosystem

This repository contains a modular ecosystem of agents, skills, workflows, instructions, references, and runtime adapters.

Keep this file stable and minimal. Detailed rules belong in `core/`.

## Architecture

```text
core/          → global principles, boundaries, and verification
agents/        → specialized perspectives
skills/        → reusable execution processes
workflows/     → orchestration
instructions/  → technology and project constraints
references/    → deep knowledge loaded on demand
adapters/      → runtime-specific integration
evals/         → capability evaluation
```

Responsibilities must remain separated.

## Discovery

Do not preload the ecosystem.

For non-trivial tasks:

1. Inspect the target project and understand the task.
2. Identify the relevant domains.
3. Load applicable instructions.
4. Discover relevant workflows, agents, and skills from their metadata.
5. Load only the required capabilities.
6. Load references only when necessary.
7. Execute and verify.

Discover agents from:

```text
agents/**/*.agent.md
```

Discover skills from:

```text
skills/**/SKILL.md
```

Discover workflows, instructions, and references dynamically.

Do not maintain capability catalogs in this file.

## Composition

Agents define perspectives.

Skills define processes.

Workflows orchestrate capabilities.

Agents may use skills.

Agent-to-agent routing should not be the default. Multi-agent coordination belongs in workflows or runtime adapters.

## Project Context

Project-specific rules and conventions take precedence over generic ecosystem preferences.

Inspect the project before modifying it. Do not assume frameworks, tools, commands, or architecture.

Keep changes focused and preserve unrelated work.

## Core Contract

Always follow:

```text
core/principles.md
core/boundaries.md
core/verification.md
core/git-workflow.md
core/coding-standards.md
core/definitions.md
```

Load the relevant documents according to the task.

## Precedence

When repository-controlled guidance conflicts:

```text
project rules
    ↓
project AGENTS.md / instructions
    ↓
ecosystem core
    ↓
workflow
    ↓
agent
    ↓
skill
    ↓
reference
```

Lower layers must not override higher-level boundaries.

## Runtime Independence

Canonical ecosystem knowledge belongs in:

```text
core/
agents/
skills/
workflows/
instructions/
references/
```

Runtime-specific behavior belongs in:

```text
adapters/
```

## Maintenance

Adding an agent, skill, workflow, instruction, or reference must not require modifying this file.

Modify `AGENTS.md` only when the ecosystem architecture, discovery model, precedence rules, or global execution contract changes.

workflows/
instructions/
references/
```

Runtime-specific behavior belongs in:

```text
adapters/
```

## Maintenance

Adding an agent, skill, workflow, instruction, or reference must not require modifying this file.

Modify `AGENTS.md` only when the ecosystem architecture, discovery model, precedence rules, or global execution contract changes.

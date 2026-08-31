# Context Engineering

AgentOS optimizes for the minimum context required to complete a task correctly,
not the lowest possible token count. Context reduction must not bypass safety,
project conventions, required evidence, or verification.

## Progressive Disclosure

Load context in this order and expand only when the next correct action requires
it:

```text
metadata
   ↓
capability entrypoint
   ↓
targeted reference
```

Every loaded item must answer: “Why is this needed for the current task?” More
context is not automatically better context.

## Retrieval

Search before reading broadly:

```text
search → identify candidate → inspect targeted context → expand if necessary
```

Use this default escalation order:

1. known path
2. exact identifier
3. exact phrase
4. filesystem metadata
5. lexical search
6. targeted surrounding context

Prefer exact paths, symbols, headings, phrases, line ranges, and small contiguous
sections. A full-file read remains valid when the whole artifact is necessary.
Stop when sufficient evidence exists for the next action; do not retrieve
additional context just in case.

References are secondary context. Load one only when a capability calls for it,
deeper knowledge or verification requires it, or current context is insufficient.
Never preload a Reference directory.

Exclude irrelevant material before considering compression:

```text
filter → retrieve → select
```

Do not use lossy summarization when irrelevant context can be omitted.

## Discovery and Tool Output

Discover capabilities through filesystem structure and semantic metadata before
loading their bodies. Do not create a central registry or load every capability
to choose one.

Prefer tool filters, selectors, ranges, pagination, bounded results, and
structured output. Fetch narrowly and expand only when needed. Avoid repository
or log dumps, unbounded recursive output, excessive search matches, and generated
files that do not bear on the task.

## Context Stability

Keep reusable context ordered from stable to dynamic:

```text
stable global context
        ↓
stable capability context
        ↓
project context
        ↓
task-specific context
```

Do not place task-specific facts in stable global files. This principle is
provider-independent; runtime adapters may specialize caching without changing
canonical metadata.

## Multi-Agent Context

Use one suitable Agent by default. Fan out only when independent perspectives or
parallel work materially improve an important task enough to justify additional
model and context cost.

Give each participating Agent only its focused task, relevant constraints,
required artifacts, required evidence, and expected output. Return focused
findings, structured results, and artifact references rather than parent or child
transcripts. Merge at the owning Workflow or runtime boundary; do not create
recursive Agent-to-Agent routing.

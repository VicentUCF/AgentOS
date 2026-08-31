---
name: context-discovery
description: Finds the minimum sufficient repository and AgentOS context through metadata-first discovery and targeted retrieval. Use when relevant paths, capabilities, or supporting knowledge are unknown or distributed; not when the required context and evidence are already known.
---

# Context Discovery

## Purpose

Identify and load the smallest evidence set that supports the next correct
action, following [`core/context-engineering.md`](../../../core/context-engineering.md).

## Activation

- Use when required project context, capability ownership, symbols, or supporting
  knowledge must be located.
- Do not use to re-read known context or to justify skipping required evidence.

## Scope

- Owns efficient context discovery and retrieval escalation.
- Does not own domain decisions, task execution, orchestration, or deep knowledge.

## Process

1. State the task intent, next decision, and evidence needed for that decision.
2. Identify relevant domains, known paths, identifiers, phrases, and symbols.
3. Inspect applicable project instructions and known paths first.
4. Discover Agents, Skills, Workflows, and Instructions from filesystem metadata;
   select plausible candidates before loading any body.
5. Load only selected capability entrypoints.
6. Search by exact identifier or phrase, then filesystem metadata and bounded
   lexical search if exact retrieval is insufficient.
7. Inspect the smallest useful surrounding section or range.
8. Expand to adjacent context or a full file only when a named evidence gap
   remains.
9. Load a targeted Reference only when its entrypoint condition applies or the
   current evidence cannot support the next action.
10. Stop as soon as the required convention, owner, symbol, configuration, or
    verification path is established.

## Constraints

- Record why each expansion is necessary.
- Filter irrelevant candidates instead of summarizing them.
- Keep tool output bounded and preserve correctness, safety, and verification.
- Do not introduce registries, indexes, semantic retrieval, or automatic
  summarization merely to perform discovery.

## Verification

- Confirm the selected context directly supports the next action.
- Report selected capabilities and References when that selection affects the
  outcome, plus any unresolved evidence gap.

## Exit Criteria

- Sufficient evidence exists for the next correct action with no known required
  context omitted.
- If sufficient evidence cannot be found, report the exact gap and retrieval
  attempts instead of continuing unbounded discovery.

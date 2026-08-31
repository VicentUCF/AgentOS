---
name: context-efficiency-audit
description: Measures and optimizes AgentOS context size, retrieval efficiency, capability loading, and token cost from a captured baseline. Use only when the user explicitly requests an AgentOS context-efficiency audit, benchmark, regression analysis, or optimization session; not routine implementation or standing review.
---

# Context Efficiency Audit

## Purpose

Produce an evidence-based AgentOS context-efficiency decision using the existing
P0 measurement and eval infrastructure while preserving the
[`Context Engineering`](../../../core/context-engineering.md) contract.

## Activation

- Use only when the user explicitly requests an AgentOS context, token, cost,
  retrieval, or performance audit, optimization, benchmark, regression analysis,
  or P1/P2 readiness assessment.
- Do not activate merely because an Agent, Skill, Workflow, Instruction, or other
  context-bearing file changes.
- Do not use for application runtime performance, ordinary application work,
  normal AgentOS implementation, or an automatic development gate.

## Scope

- Owns the audit lifecycle: scope, baseline, measurement, findings,
  prioritization, authorized optimization, comparison, and decision report.
- Does not own the Context Engineer perspective, architectural classification,
  normal workflow orchestration, runtime internals, or the global Core contract.

## Process

1. **Establish the objective.** Confirm the explicitly requested audit target,
   such as general AgentOS context, one capability regression, retrieval
   precision, tool output, multi-Agent cost, Codex exposure, or P1 readiness.
   Choose report-only or optimization mode and exclude unrelated benchmarks.
2. **Capture a baseline.** Before changing context-bearing files, run the
   smallest relevant deterministic measurement. For repository-wide comparison,
   use `python3 evals/runners/context_report.py --compare-ref <reviewed-ref>` when
   that ref is a valid baseline. Otherwise save a pre-change JSON report and state
   its provenance. Never treat an unsuitable Git ref as the baseline.
3. **Select observable metrics.** Record only metrics the tooling or runtime
   exposes: context bytes; estimated or actual input, cached, output, and
   reasoning tokens; files and capabilities selected; full-file reads;
   References selected; tool-output bytes; Agents invoked; retrieval steps; task
   success; and cost when measurable. Label token estimates and leave unavailable
   runtime metrics unknown.
4. **Inspect targeted context.** Use the report's largest entrypoints and
   duplication findings, then inspect only relevant global context, capability
   entrypoints, conditional References, retrieval paths, tool outputs, and Agent
   handoffs. Use [`context-discovery`](../context-discovery/SKILL.md) when evidence
   locations are unknown.
5. **Analyze retrieval.** Apply that Skill's Core-governed retrieval escalation
   and measure whether it finds required evidence without excessive irrelevant
   loading. Do not assume a more advanced retriever would help.
6. **Classify and prioritize findings.** Rank demonstrated opportunities as P0
   (high impact, low complexity), P1 (meaningful, moderate complexity), or P2
   (advanced and evidence-dependent). Prefer excluding or relocating unnecessary
   context before adding infrastructure.
7. **Choose the action.** In report-only mode, stop at recommendations. In
   optimization mode, implement only changes the user explicitly placed in
   scope, such as shrinking entrypoints, moving deep material to References,
   removing duplication, narrowing activation, bounding output, improving
   lexical discovery, or reducing fan-out and handoff context.
8. **Verify quality.** Run focused static measurements and deterministic evals
   first. Run targeted live evals only when deterministic evidence cannot answer
   the audit question or the user explicitly requests them. Do not fan out to
   additional Agents by default.
9. **Compare before and after.** Use the same measurement method and task/eval
   success criteria. Report actual context, token, retrieval, selection, output,
   and success deltas without inventing percentages or unavailable data.
10. **Accept or reject.** Accept only lower context with equal or better task
    success, or another measured efficiency improvement with preserved quality.
    Treat lower context with lower success as a regression and revise or reject
    the optimization.
11. **Assess P1/P2 readiness.** Recommend repo maps, symbol/AST indexes,
    summarization, embeddings, hybrid retrieval, vector storage, or semantic
    caching only when repeatable eval evidence shows a limitation P0 methods
    cannot resolve.
12. **Report.** Return the baseline, findings, highest-impact waste,
    optimizations performed, before/after evidence, quality impact, remaining
    bottlenecks, and P1/P2 decision. Keep raw dumps out of the main report.

## Constraints

- The user controls invocation, audit scope, optimization authority, and whether
  a complete live benchmark is warranted.
- Prefer existing context reports, deterministic eval data, controlled fixtures,
  and focused checks; reuse valid measurements instead of repeating costly work.
- Do not attach this Skill to normal development workflows, trigger continuous
  model calls, or introduce an automatic optimization Workflow.
- Do not optimize solely for tokens, invent universal budgets, fabricate runtime
  metrics, or introduce speculative semantic infrastructure.
- Keep stable canonical context separate from dynamic audit data and store
  generated measurements outside capability frontmatter.

## Verification

- Baseline provenance, measurement method, commands, and unavailable metrics are
  explicit.
- Every accepted optimization has comparable after-data and passing correctness
  evidence.
- Trigger coverage still excludes normal AgentOS development and application
  performance work.
- Relevant static evals, deterministic retrieval fixtures, capability evals, and
  adapter diagnostics pass; any intentionally omitted live eval is reported.

## Exit Criteria

- The audit question is answered with measured findings, correctness impact, and
  an accept/reject or report-only decision.
- Remaining bottlenecks and the evidence required for any P1/P2 escalation are
  explicit.
- If a trustworthy baseline or success signal is unavailable, report that gap
  instead of claiming an efficiency improvement.

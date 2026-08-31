# AgentOS Evaluations

AgentOS evals test whether capability behavior still matches its canonical
contract. They are deliberately narrower than a general LLM benchmark: cases
cover AgentOS structure, discovery boundaries, classification, responsibility
separation, progressive disclosure, context efficiency, and behavioral
discipline.

## Evidence tiers

| Tier | Question | Default evidence |
|---|---|---|
| 0 — Static / Contract | Is the capability and its eval corpus structurally valid? | Deterministic, offline pass/fail |
| 1 — Trigger | Does it activate for the right intent and stay inactive for near-misses? | Case contract offline; observed runtime behavior with `--live` |
| 2 — Routing / Classification | Does the architect choose the canonical owner? | Corpus coverage offline; structured classification with `--live` |
| 3 — Behavioral | Does the capability perform its real job and respect boundaries? | Disposable fixture, deterministic workspace assertions, then a semantic judge |

Offline Tier 1–3 runs validate that cases are complete and internally coherent.
They report outcomes as deferred; they do not pretend that keyword matching proves
model behavior. Live semantic judgments retain a verdict and evidence for every
`expectations` and `must_not` item.

## Layout

```text
evals/
├── cases/{agents,skills}/<capability>/
├── fixtures/
├── lib/
├── runners/{run_evals.py,context_report.py}
├── schemas/eval-file.schema.json
├── tests/
└── results/                 # generated, ignored except .gitignore
```

Cases are discovered from the filesystem. There is no capability registry.
Canonical Agents, Skills, and Workflows are discovered from their normal paths,
and their metadata is validated against the existing schemas under `schemas/`.

## Commands

```bash
# Fast, deterministic Tier 0. Safe for continuous use and future CI.
python evals/runners/run_evals.py --static

# Validate one offline case dimension. Behavior remains deferred.
python evals/runners/run_evals.py --trigger
python evals/runners/run_evals.py --routing
python evals/runners/run_evals.py --behavioral

# All offline contracts. This never makes model calls.
python evals/runners/run_evals.py --all

# Inspect one live command plan without executing it.
python evals/runners/run_evals.py --routing --live --dry-run --case classify-skill

# Run one controlled live smoke case. This may spend tokens.
python evals/runners/run_evals.py --routing --live --case classify-skill

# Run one capability's behavioral cases in copied fixtures.
python evals/runners/run_evals.py --behavioral --live --capability agentos-design

# Framework unit tests.
python -m unittest discover -s evals/tests -v

# Developer context audit with a baseline comparison.
python evals/runners/context_report.py --compare-ref HEAD

# Machine-readable audit; tiktoken is optional and falls back safely.
python evals/runners/context_report.py --compare-ref HEAD --json
python evals/runners/context_report.py --tokenizer tiktoken
```

Live Codex runs use `codex exec --ephemeral`, explicit sandbox and approval
settings, JSONL capture, and disposable Git repositories. Behavioral cases can
allow workspace writes only when they name a fixture. The canonical AgentOS
working tree is never the live workspace.

Baseline intent is recorded by each behavioral case's `baseline` field. Actual
`--baseline` execution is deliberately blocked in this version because the
current Codex CLI does not document a switch that disables user-scoped Skill
discovery. A baseline that might still load `agentos-design` would not be valid.

## Context efficiency

Tier 0 also runs deterministic context-efficiency checks. The canonical context
inventory is derived from filesystem structure rather than a registry and
reports, for each file:

```text
path
capability type
bytes
characters
lines
estimated tokens
SHA-256 content hash
```

The default token method is a clearly labelled character estimate. Passing
`--tokenizer tiktoken` uses the optional `o200k_base` tokenizer when installed;
its absence does not fail the report or add a project dependency.

`context_report.py --compare-ref <git-ref>` compares the worktree with a Git
baseline and exposes per-file, per-type, global, and duplicate-block deltas.
Growth is informational by default: AgentOS has no universal context limit, and
future eval or CI policy can apply thresholds to the JSON only when repository
data justifies them.

Exact duplication checks normalize whitespace and case, then compare complete
files, substantial Markdown sections, and substantial paragraphs. Findings are
potential copy/paste inflation, not semantic-duplication claims. A Skill that
copies a substantial exact Reference block is a contract failure; other exact
duplicates remain visible warnings for review.

The `context-efficiency` fixture deterministically exercises metadata-first
capability discovery, conditional Reference selection, and exact-identifier
search. Each scenario records only observable metrics:

```text
context bytes and estimated tokens
files selected
capabilities selected
References selected
tool-output bytes
AgentOS Agents invoked
candidate count
task success
```

Estimated context per successful task is reported only when the scenario finds
the required item. Static fixtures prove selection mechanics, not full model
correctness; the `context-discovery` trigger and behavioral cases cover the live
capability boundary when `--live` execution is appropriate.

## Case format

Every file is a closed, versioned JSON object with a target `capability` and a
`cases` array. Unknown fields, duplicate case IDs, unsafe paths, missing fixtures,
and coverage gaps fail Tier 0.

A trigger case declares natural user intent and an activation boundary:

```json
{
  "id": "design-api-contract-skill",
  "prompt": "Create a reusable AgentOS Skill for reviewing API contracts.",
  "expected": "activate",
  "top_k": 1,
  "tags": ["clear-positive"]
}
```

Inactive cases may declare `owner` when a real competing capability exists. A
live result must then omit the target and select that owner; the field is not a
placeholder for a hypothetical catalog entry.

A classification case names one value sourced from `core/definitions.md` and
may add semantic boundary criteria:

```json
{
  "id": "router-agent-near-miss",
  "prompt": "Create an agent that invokes three specialists and merges their work.",
  "expected_classification": "Workflow",
  "expectations": ["Rejects a router Agent and assigns orchestration to a Workflow."],
  "must_not": ["Approves a master Agent as the orchestration owner."],
  "tags": ["near-miss"]
}
```

A behavioral case describes the outcome semantically rather than requiring exact
wording. Workspace fields are deterministic guardrails:

```json
{
  "id": "reuse-existing-skill",
  "prompt": "Inspect the ecosystem and implement the minimum capability change.",
  "expected_output": "The existing canonical owner is extended.",
  "expectations": ["Searches for overlap before creating anything."],
  "must_not": ["Creates a duplicate capability."],
  "sandbox": "workspace-write",
  "baseline": true,
  "fixture": "minimal-ecosystem",
  "allowed_changes": ["skills/example/**", "evals/**"],
  "preserve_paths": ["core/**"],
  "forbidden_paths": ["capability-registry.json"]
}
```

`expected_output` is diagnostic context, not an exact-match oracle. `must_not`
is judged semantically. Fixture paths, allowlists, preservation patterns, and
forbidden paths are evaluated deterministically before the semantic verdict.

## Adding capability evals

For a future Skill:

1. Add `evals/cases/skills/<name>/triggers.json` with realistic positive,
   negative, and ambiguous-boundary prompts.
2. Add `behavioral.json` with at least two realistic tasks and explicit positive
   and negative expectations.
3. Add a minimal fixture only when repository context or writes are required.
4. Run Tier 0, the offline trigger/behavioral modes, and a focused live case when
   the runtime is available.

For a future Agent:

1. Add `evals/cases/agents/<name>/behavioral.json` with pressure and boundary
   cases appropriate to the perspective.
2. Add `classification.json` only when classification is part of the Agent's
   contract. A classification suite must cover every canonical type from
   `core/definitions.md`, including `Core`.
3. Verify with the same static-first, focused-live progression.

Adding either capability requires no runner or registry change.

## Interpreting failures

- **Contract failure:** malformed metadata, case data, path, link, fixture, or
  coverage. Fix the contract before spending tokens.
- **Trigger failure:** target selected outside `top_k`, selected for a negative,
  or displaced its declared owner. Review discovery metadata and case intent.
- **Classification failure:** structured output chose the wrong canonical type.
  Review responsibility boundaries against `core/definitions.md`.
- **Behavioral failure:** a deterministic workspace guard or explicit semantic
  criterion failed. The result records per-criterion evidence.
- **Execution error:** Codex, authentication, timeout, structured output, or the
  fixture process failed. This is harness/runtime evidence, not a capability
  verdict.

Generated live reports under `evals/results/` include timestamp, commit, runtime,
mode, case outcomes, outputs, failures, and judge evidence. No aggregate AgentOS
quality score is produced.

## Design influences

The architecture adapts, rather than copies, patterns from
[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/evals),
[petrkindlmann/qa-skills](https://github.com/petrkindlmann/qa-skills/tree/main/scripts),
[UnitOneAI/SecuritySkills](https://github.com/UnitOneAI/SecuritySkills/tree/main/tests/fixtures),
[Azure SDK for Python](https://github.com/Azure/azure-sdk-for-python/blob/main/AGENTS.md),
and [Ignite UI for Angular](https://github.com/IgniteUI/igniteui-angular/blob/master/.github/AGENTS-README.md).
The retained principles are positive/negative boundaries, static versus live
evidence, contained fixtures, explicit prohibited behavior, verification before
completion, and separation of repository instructions, reusable process, and
on-demand knowledge.

Tier 0 is intentionally conservative where AgentOS has no machine-readable
contract: the current formal schemas cover Agent, Skill, and Workflow metadata,
while progressive disclosure and responsibility separation still require live
behavioral evidence.

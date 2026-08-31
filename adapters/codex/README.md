# Codex adapter

This adapter exposes the canonical AgentOS agents and skills in Codex's documented
user scope. Edit the canonical files in this repository; do not edit the files
installed under `$HOME`.

## Install

```bash
./adapters/codex/install.sh
```

Install discovers `agents/**/*.agent.md` and `skills/**/SKILL.md`, validates their
frontmatter, synchronizes the user-scoped artifacts, and runs diagnostics. It is
safe to run repeatedly and stops rather than replacing unrelated user files.

## Sync

```bash
./adapters/codex/sync.sh
```

Run sync after changing canonical agents or adding/removing capabilities. Skill
content is not copied: each canonical skill directory is linked into
`$HOME/.agents/skills/<skill-name>`. Codex officially supports symlinked skill
folders, so canonical skill edits are immediately visible. Sync also repairs a
stale adapter-managed link after this repository moves. During an AgentOS naming
upgrade, sync replaces legacy artifacts only when their generated markers or
ownership receipts verify that this adapter manages them; ambiguous paths are
left untouched and reported as conflicts.

The current design skill is installed at
`$HOME/.agents/skills/agentos-design`, and the architect is generated at
`$HOME/.codex/agents/agentos-architect.toml`.

Husky runs `install.sh` automatically before every commit, which synchronizes
the artifacts and runs diagnostics. A broken integration blocks the commit. Run
`npm install` once after cloning to install the versioned Git hook. Manual sync
remains available for changes that need to take effect before the next commit.

Agents are generated as `$HOME/.codex/agents/<agent-name>.toml`. Canonical `name`
and `description` become the same Codex fields, and the Markdown body (without
frontmatter) becomes `developer_instructions`. The adapter does not set a model,
reasoning effort, sandbox, MCP server, or skill override, so Codex inherits those
settings from the parent session. User-scoped skills remain available to the
custom-agent session.

The adapter enforces the canonical
[AgentOS agent naming contract](../../core/definitions.md#agent) during
discovery and rejects non-conforming agent names before writing any artifacts.

The adapter records one ownership receipt per skill link under
`$HOME/.codex/agentos-adapter/skill-links/`. These receipts exist only to
repair and safely remove links; discovery remains filesystem- and metadata-driven.

## Doctor

```bash
./adapters/codex/doctor.sh
```

Doctor reports `PASS`, `WARN`, and `FAIL` checks for the environment, canonical
metadata, installed links, ownership receipts, TOML validity, and generated
content. It exits non-zero when the integration is broken.

## Uninstall

```bash
./adapters/codex/uninstall.sh
```

Uninstall removes only generated agent files carrying the adapter marker and
skill links whose targets match their ownership receipts. It leaves the
`$HOME/.codex`, `$HOME/.codex/agents`, `$HOME/.agents`, and
`$HOME/.agents/skills` directories, all unrelated entries, and Codex
`config.toml` untouched. An ownership mismatch is left in place and reported.

## Add a future agent or skill

- Add an agent at `agents/<domain>/<name>.agent.md` with a canonical `name`, a
  `description`, and a non-empty instruction body.
- Add a skill directory at `skills/<domain>/<name>/` with a `SKILL.md` containing
  `name` and `description` frontmatter and a non-empty instruction body.
- Run `./adapters/codex/sync.sh` and `./adapters/codex/doctor.sh`.

No adapter registry needs updating. Canonical metadata is the installed identity,
and duplicate canonical names or user-scope collisions fail safely.

## Troubleshooting

Codex normally detects skill changes automatically. If a newly installed skill or
agent is not visible in an already-running session, restart Codex, use `/skills`
to inspect skills, and ask Codex to use the custom agent by its canonical name.
Run `doctor.sh` first to distinguish discovery caching from a broken installation.

Official behavior used by this adapter is documented in [Build skills](https://developers.openai.com/codex/skills)
and [Subagents](https://developers.openai.com/codex/multi-agent).

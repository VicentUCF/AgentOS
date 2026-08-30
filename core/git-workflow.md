# Git Workflow

Safe default behavior for repository history and working trees.

## Defaults

- Inspect Git status before editing when a repository is under version control.
- Preserve unrelated changes, including uncommitted user work.
- Keep diffs focused on the task.
- Do not commit unless explicitly requested.
- Do not push unless explicitly requested.
- Do not merge unless explicitly requested.
- Do not rebase unless explicitly requested.
- Do not reset, rewrite history, force-push, or discard changes unless explicitly requested and the affected scope is clear.

Agents may inspect Git history and diffs freely.

## Working Tree Discipline

- Treat existing uncommitted changes as user-owned unless you know you made them.
- If user-owned changes overlap the task, work with them rather than reverting them.
- If overlapping changes make the task unsafe or ambiguous, stop and ask for direction.
- Avoid broad formatting or mechanical rewrites that obscure the functional diff.
- Review the final diff before reporting completion.

## Branches And Worktrees

- Follow the project's branch and worktree conventions when present.
- Do not create or switch branches unless it helps the requested task or the user asks.
- Use separate worktrees when independent tasks could interfere with the active workspace.
- Do not assume a specific branching model.

## Staging And Commits

- Stage only files that belong to the requested change.
- Do not stage unrelated modifications.
- When asked to commit, use a focused commit that represents one logical change.
- If multiple unrelated changes are required, split them only when the user requested commits or the project workflow requires it.
- Commit messages should describe the behavior or contract changed, not the agent's process.

## Pulling, Merging, Rebasing, And Pushing

- Treat operations that alter local history, remote history, or shared branches as explicit-user-authorization actions.
- Before such operations, inspect status and identify local changes that could be affected.
- Do not force-push or rewrite shared history without explicit authorization naming that operation.
- Do not resolve merge or rebase conflicts by discarding changes you do not understand.

## Destructive Operations

- Avoid destructive commands.
- If a destructive operation is explicitly requested, confirm the target scope and preserve evidence of what will be affected when feasible.
- Prefer reversible alternatives: inspect, diff, stash, patch, branch, or worktree before deletion or reset.

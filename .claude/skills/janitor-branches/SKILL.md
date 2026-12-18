---
name: janitor-branches
description: Delete local git branches, and their worktrees, whose remote branch was deleted ([gone]). Local only. Dry-run first, delete only after approval.
disable-model-invocation: true
argument-hint: "[owner/name | name]"
allowed-tools: Bash(git -C * fetch --prune) Bash(git -C * branch -vv) Bash(git -C * status --porcelain) Bash(git -C * worktree remove *) Bash(git -C * branch -D *)
disallowed-tools: Bash(git push *) Bash(git -C * push *) Bash(git -C * worktree remove --force *) Bash(git -C * worktree remove -f *) Bash(gh *)
---

# Janitor: branches

Repository: `$ARGUMENTS`

## Hard rule

Everything is local. Nothing is ever changed on GitHub or on the remote. Only these 5 git commands are allowed, always with `git -C <path>`, and no other command touches the repository:

1. `git fetch --prune`: updates the remote state and marks branches deleted on GitHub as `[gone]`.
2. `git branch -vv`: lists local branches, their `[gone]` state and their worktree.
3. `git status --porcelain`: in the worktree of a `[gone]` branch, finds local changes.
4. `git worktree remove <path>`: removes the worktree, before the branch. Never with `--force`.
5. `git branch -D <branch>`: deletes the local branch. `-D` because a squash merge is not seen as merged.

## 1. Find the repository

The argument is `<owner>/<name>`, giving `~/Code/<owner>/<name>`, or `<name>` alone if exactly one `~/Code/*/<name>` exists. If there are several, or none, or no argument, ask which one.

## 2. Dry-run

Run commands 1 and 2 in the repository, then command 3 in the worktree of every `[gone]` branch.

Show a numbered list `{n}. {branch}`, with the worktree path when there is one, in two groups, in the language of the conversation:

- **To delete**: a `[gone]` branch whose worktree, if any, has no local changes.
- **Keep**: everything else. A `[gone]` branch with local changes stays here, marked with ⚠️ and the changed files.

Remind the user that `[gone]` means "deleted on GitHub", not necessarily "merged". Then ask for approval. Change nothing yet.

## 3. Delete

After the user agrees, delete only the "To delete" branches, minus the numbers the user takes out. For each one: command 4 on its worktree if it has one, then command 5. Nothing in "Keep" is ever deleted, even if the user names it: explain why, and say that cleaning its local changes then running the skill again moves it to "To delete".

If a command fails, stop for that branch, show the error and go on with the next one. Report each deleted branch with the commit it was on.

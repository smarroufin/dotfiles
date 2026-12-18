---
name: janitor-threads
description: Clean up Claude Code threads (session transcripts) in ~/.claude/projects and ~/.claude-az/projects. Dry-run first, delete only after approval.
disable-model-invocation: true
allowed-tools: Bash(python3 -I "${CLAUDE_SKILL_DIR}/scripts/threads.py" *)
---

# Janitor: threads

A thread is one `.jsonl` file in a folder per project. The script finds them, sorts them and deletes them. Never delete a thread any other way.

## 1. Dry-run

Run:

```
python3 -I "${CLAUDE_SKILL_DIR}/scripts/threads.py" list --current ${CLAUDE_SESSION_ID}
```

It prints every thread as `{n}. [{project}] {title}`, numbered across three groups:

- **To remove**: the title is exactly `to remove`.
- **Ended**: the transcript has an `ended-by-model` line.
- **Open**: everything else.

The title is the last custom title of the thread. The project is the last folder of the session's `cwd`.

Show the full list to the user, with the group names and every number, in the language of the conversation. Point out:

- the current session, marked `CURRENT SESSION`. It is never in "To remove". Deleting it means the session can't be resumed, and Claude Code may write the file again.
- titles that look like `to remove` without being exactly that, such as `[to remove] 1.4.0`. They stay in their group.

Then ask which numbers to delete. Change nothing yet.

## 2. Delete

Delete only after the user agrees, and only:

- the "To remove" threads, minus the numbers the user takes out,
- plus any other thread the user names by its number, "Ended" ones included.

Run:

```
python3 -I "${CLAUDE_SKILL_DIR}/scripts/threads.py" delete --current ${CLAUDE_SESSION_ID} <n> <n> ...
```

The script removes the `.jsonl` and the folder of the same name. It skips a thread whose file is gone or whose title changed since the list. Report what it deleted and what it skipped.

If the user asks again later in the session, run `list` again first: numbers are only valid for the last list.

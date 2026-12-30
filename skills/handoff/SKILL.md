---
name: handoff
description: Leave an analysis or branch in a state another agent can pick up. Updates lab_notebook.md with state, decisions, open questions and next steps, then checks that everything is committed and pushed and lists worktrees and outputs that exist nowhere else. Use when the user says "going to hand off to another agent", "make sure the lab_notebook.md is up to date", "is everything committed", "wrap this thread up", "close out", or "clean up the worktrees".
license: MIT
---

# Handoff

Adapted from Matt Pocock's `handoff` skill. The handoff goes in the lab notebook, not in a temporary file.

## 1. Update the lab notebook

Find the `lab_notebook.md` of each analysis this thread changed. Append a section to it, and never edit the user's own entries. If an analysis has no notebook, create one that holds only this section. For work outside an analysis folder, put the section in the PR description or the linked issue.

```markdown
## Handoff YYYY-MM-DD HH:MM

- **State.** What is done, what is running (job IDs, output paths), branch and PR.
- **Decisions.** Each choice, who made it, and why.
- **Open questions.** Who has to answer each one.
- **Next steps.** Ordered. The first one is a command or a file to open.
- **Skills to load.** For example `scientific-eda`.
```

- Keep it under 30 lines. Link to plans, issues, PRs and commits instead of copying them.
- Tell the next agent to check branches, PRs and jobs again, because they may have changed since the timestamp.
- Leave out passwords, tokens and patient identifiers.
- If the user says what the next session is for, write the next steps for that.

## 2. Check git

Run these in every repo the thread touched, including submodules:

```bash
git worktree list
git -C <worktree> status --short --branch
git -C <worktree> log --oneline @{upstream}..   # commits not pushed; an error means no upstream
git stash list
```

Commit your own changes. Push when the user has asked for a push or the branch already has an open PR. Otherwise list the unpushed commits and ask. Do not commit another agent's edits. Report them.

## 3. Find outputs that git does not hold

In each worktree, run `git status --short --ignored`. List every ignored or untracked result that exists only there, such as plots, tables and rendered HTML. For each one give the path, the size, and whether a script in the repo can regenerate it.

Do not remove a worktree until its branch is pushed and every file on that list is copied, regenerable, or released by the user.

## 4. Report

- the path of each notebook you updated
- one line per worktree: path, branch, clean or dirty, pushed or not
- files that exist only in a worktree
- jobs still running
- whether another agent can start now, and if not, what blocks it

---
name: interrogate
description: Independent review of a diff, PR, analysis or plan by reviewers on different models, who must prove each finding. Use when the user says "interrogate", "have another agent review the PR", "spawn another PR reviewer", "adversarial review", "second opinion", "find blind spots", "stress test this", or "do you think reviewers will critique this?".
license: MIT
---

# Interrogate

Adapted from the `interrogate` skill in Cursor's pstack. Reviewers try to break the change. Keep a finding only when you can reproduce it. Report the findings and do not fix anything until the user has seen them.

## 1. Set the scope

The scope is what the user names. Otherwise it is the branch diff from its merge base, including uncommitted edits. Write down the original brief: the user's request, the linked issue, and any decisions already made. If the intent is unclear, ask before you start reviewers.

## 2. Start the reviewers

Use two reviewers on different models, and at least one from a different vendor than the author's model when the host offers one. If the user names the models or the number of reviewers, use those. If only one model is available, say so in the report.

- In T3 Code, call `delegate_task` once per reviewer.
- In other hosts, use the subagent tool.

Give each reviewer the diff or PR link, the original brief, and the paths to read. Give each one its own worktree or a read-only checkout. Do not pass on the author's conclusions, your own suspicions, or another reviewer's findings.

Send this brief:

> Break this change. For each finding give the file, the line, the input or state that triggers it, the wrong result, and the command that shows it. For an analysis, recompute the number from the source table. Leave out style and anything you could not demonstrate. "No findings" is a valid result.

## 3. Check for private data

Do this for any change headed to a public repo, a website, or a supplement. Check the diff, the commit messages, the PR text, file names, notebook outputs and embedded data such as JSON inside HTML. Look for:

- patient names, medical record numbers, dates of birth, and dates of service
- sample or specimen IDs that link to a patient
- per-patient germline genotypes
- internal hostnames and URLs, absolute home or cluster paths, usernames
- tokens, client IDs and passwords

Any hit blocks the merge until the user decides. A later commit does not remove it from history, so say when history has to be rewritten. In the report, give the location and the kind of data, not the value.

## 4. Verify

Rerun the command for each finding yourself. Keep it when the output shows the failure and the failure breaks the brief. Merge findings with one root cause. When reviewers disagree, settle it with a run, not a vote.

## 5. Report

1. **Intent.** One or two sentences.
2. **Findings.** Worst first. Each has file and line, failure scenario, command and output, and which reviewers found it.
3. **Private data.** What you checked, and any hits.
4. **Dropped.** How many findings you dropped per reviewer, and why.

A human approves the merge. Do not merge, approve the PR, or enable auto-merge, even when there are no findings.

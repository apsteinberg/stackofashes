---
name: stackofashes
description: List every skill that the stackofashes repo installs, with where it came from and when to use it. Use when the user says "stackofashes", "what skills do I have", "which skill should I use for this", or "help" about this repo.
license: MIT
---

# stackofashes help

Print this table as it is. If the user described a task, name the one skill that fits it below the table. Do not start that skill until the user agrees.

| Skill | Origin | When to use it |
|---|---|---|
| `scientific-eda` | adapted from ericmjl/skills | Explore a data file step by step, with a lab notebook for each analysis. |
| `cohort-check` | own | Verify sample matching, denominators, exclusions and references before a plot or handoff. |
| `manuscript-figures` | own | Make or restyle a publication figure, export an editable SVG, or draft its caption. |
| `collaborator-reply` | own | Draft a Slack or email answer to a collaborator, PI or reviewer, with sources. |
| `weekly-lab-sync` | own | Copy the week's GitHub activity into an Obsidian lab notebook. |
| `nf-release` | own | Release an nf-core style pipeline and bump the matching Isabl app. |
| `handoff` | adapted from mattpocock/skills | Finish a thread so another agent can continue the work. |
| `interrogate` | adapted from cursor/plugins (pstack) | Get a diff, PR or plan reviewed by independent agents on different models. |
| `stackofashes` | own | List every skill in this repo. |
| `grilling` | upstream mattpocock/skills | Have the agent question you about a plan until it is clear. |
| `grill-me` | upstream mattpocock/skills | Start a `grilling` session with a slash command. |
| `diagnosing-bugs` | upstream mattpocock/skills | Find the cause of a hard bug or a slowdown. |
| `research` | upstream mattpocock/skills | Answer a question from primary sources and save the findings as Markdown. |
| `bro` | upstream cursor/plugins (pstack) | Restate the last message in plain language. |
| `unslop` | upstream cursor/plugins (pstack) | Remove AI writing patterns from prose. |

Some of these may not be installed, because `npx skills add` can install one skill at a time. Compare the table with the skills you can load, and name any that are missing. Install one with `npx skills add apsteinberg/stackofashes -g --skill <name>`.

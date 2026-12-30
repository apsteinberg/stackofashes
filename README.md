# stackofashes

Agent skills I use for computational biology: exploring data, making figures, releasing Nextflow pipelines, and handing work between agents. I am Asher, so this is Ash's stack, and it is built on the ashes of my old skills repo.

## Install

```bash
npx skills add apsteinberg/stackofashes -g
```

This installs every skill in the table. To install one:

```bash
npx skills add apsteinberg/stackofashes -g --skill scientific-eda
```

To see the list without installing, use `npx skills add apsteinberg/stackofashes --list`. After you install, ask your agent for `stackofashes` to print the table.

## Skills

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

Skills marked "own" or "adapted" are in `skills/`. Skills marked "upstream" are unchanged and come from the git submodules in `vendor/`.

## Add an upstream skill

1. If the source repo is not in `vendor/` yet, add it with `git submodule add <url> vendor/<name>`. Check its license first, and add its copyright notice to [THIRD_PARTY.md](THIRD_PARTY.md).
2. Add the path of the skill folder to `skills` in [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json). Only the paths listed there are installed.
3. Add the same row to the table above and to the table in [skills/stackofashes/SKILL.md](skills/stackofashes/SKILL.md).
4. Run `npx skills add . --list` and check that the skill appears.

If you cloned this repo without `--recurse-submodules`, run `git submodule update --init` first.

## Updates

Each submodule is pinned to one commit. Dependabot checks both every week and opens a PR that moves the pin. Read the upstream diff before you merge it, because the skill text goes straight to your agent. After the merge, run the install command again to get the new version.

Adapted skills do not update this way. [THIRD_PARTY.md](THIRD_PARTY.md) records the upstream commit each one was adapted from, so you can compare it with the current version.

## Credits

- [Eric Ma](https://github.com/ericmjl/skills) wrote the original `scientific-eda`.
- [Matt Pocock](https://github.com/mattpocock/skills) wrote `grilling`, `grill-me`, `diagnosing-bugs`, `research`, and the original `handoff`.
- [Cursor's pstack](https://github.com/cursor/plugins/tree/main/pstack), by Lauren Tan, has `bro`, `unslop`, and the original `interrogate`. This repo's name copies its style.

## License

[MIT](LICENSE). Third-party notices are in [THIRD_PARTY.md](THIRD_PARTY.md).

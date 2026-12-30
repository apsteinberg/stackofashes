---
name: nf-release
description: Release an nf-core style Nextflow pipeline. Covers the version bump, CHANGELOG, lint and nf-test, the dev to main PR, tag and release, fork sync, template sync, and the matching Isabl app version bump. Use when the user says "make a PR from dev to main", "make the release", "bump the version", "did you update the changelog?", "sync the fork", "nf-core lint is failing", or "template version comment is failing".
license: MIT
---

# Nextflow pipeline release

Show the user the plan first: the version, the PRs in order, which repo gets the release, and which Isabl apps change. Wait for a yes. Merging to `dev` or `main` and publishing a release each need the user's approval.

## 1. Choose the version

- Versions are plain numbers, `1.1.1`, never `v1.1.1`. Development versions end in `dev`, such as `1.2.0dev`.
- Patch for fixes, minor for new parameters or outputs, major when existing commands or output paths break.
- A tool or reference update that changes results is at least a minor release. Say so in the changelog.

## 2. Prepare `dev`

Run these in order. Write the `CHANGELOG.md` release heading before the last lint, because `lint --release` fails without it.

```bash
nf-core pipelines lint                      # fix failures before bumping
nf-core pipelines bump-version 1.1.1
# now add the dated 1.1.1 heading to CHANGELOG.md
nf-core pipelines lint --release
nf-test test --profile +docker --verbose    # or +singularity on a cluster
```

- `CHANGELOG.md` follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Give the release a dated heading, group entries as Added, Changed, Fixed and Removed, link the PRs, and list each tool version that changed.
- Search for the old version with `git grep -nF "<old version>"`. Update the README, docs and `CITATION.cff` where it is still there.
- Update modules with `nf-core modules update <tool>`. Do not edit files under `modules/nf-core/` by hand.
- Review a snapshot diff before you accept it with `--update-snapshot`. State why each output changed.
- Run the pipeline once on real data as well as the test profile. Record the command and the result in the PR.

## 3. PR from `dev` to `main`

- Follow the repo's PR template. Take sample IDs, patient IDs, cluster paths and internal links out of the title, body and logs.
- Ask for review from an agent that did not write the change. See `interrogate`.
- If the branch check rejects `dev` to `main`, compare the `org/repo` name hardcoded in `.github/workflows/branch.yml` with the real repo name. They differ after a rename or a transfer.
- When a check fails, read its log and fix the cause. Do not skip or delete the test.
- When all checks pass and the user approves, use a merge commit. A squash makes `dev` and `main` diverge.

## 4. Release

Confirm which repo publishes the release. When a fork publishes it, sync the fork first:

```bash
gh repo sync <fork-owner>/<repo> --source <owner>/<repo> --branch main
gh release create 1.1.1 --repo <release repo> --target main --title "1.1.1" --notes-file notes.md
```

- `notes.md` is this version's section of the changelog.
- Never add `--force` to the sync until the user has seen the commits it would discard.
- Check the tag with `nextflow run <release repo> -r 1.1.1 --help`.
- Bump `dev` to the next `dev` version and add an empty changelog section.

## 5. Template sync

Do this in its own PR into `dev`, not during a release. Run `nf-core pipelines sync`, merge the `TEMPLATE` branch, and resolve conflicts in favor of the pipeline's own code. The `template-version-comment.yml` check only posts a reminder. It fails outside the nf-core organization because it needs that organization's bot secret, so it does not block a release.

## 6. Isabl app

- Add a new app version that pins the pipeline to the new tag, never to a branch.
- Do not change the settings of a version that already has finished analyses. Their record has to match what ran.
- Bump the app version when parameters, references or memory defaults change, even if the pipeline tag did not.
- Run the app's tests and one real analysis before you open the PR. Link the pipeline release in it.

## Report

List the PR links, release URL, tag, check status, which forks are synced, the Isabl app name and version, and anything still waiting on the user.

# Obsidian lab notebook conventions

This reference documents the entry format and conventions used in the Obsidian lab notebook vault.

## Vault structure

```
lab_vault/
├── Experiments/              # Notebook entries (one .md per analysis)
│   ├── Project A/            # Subdirectory for project grouping
│   ├── Project B/            # Subdirectory for project grouping
│   └── *.md                  # Individual experiment entries
├── attachments/              # Images and other files
├── scripts/                  # Utility scripts
└── AGENTS.md                 # Agent conventions
```

## Entry format

Each experiment entry follows this structure:

```markdown
**Created:** YYYY-MM-DD

Goal(s):

- Primary question or objective

Background:

- Scientific rationale
- Hypotheses
- Relevant prior work and references to other notebook entries

Code/Data Storage:

- Links to research compendia, pipelines, data paths
- Numbered list of repos, output paths, reference files

Methods:

1. First method step
2. (YYYY-MM-DD) Timestamped method entry with details
   1. Sub-steps indented as nested list

Results:

Description of findings with embedded images.

![](../attachments/filename.png)

Conclusions:

- Key takeaways
```

## Notebook ID system

Entries are identified by a notebook ID that appears in the filename:

| Pattern | Meaning | Example |
|---|---|---|
| `INITIALS-NNN` | Analyst page | APS-001 |
| `PROJ-INITIALS-NNN` | Project page, with a project code of 1 to 4 letters | BIND-APS-001 |

The same ID appears in research compendium analysis folder names:
- `analyses/260115_BIND-APS-001_protein_binding/` maps to `BIND-APS-001 protein binding.md`

To find the matching Obsidian entry, search `Experiments/` for files containing the notebook ID (e.g., `BIND-APS-001`).

## Mapping research compendia to Obsidian entries

Each research compendium repo may contain multiple analyses. The mapping is:

1. **Research compendium** (GitHub repo) contains `analyses/` folders
2. Each **analysis folder** follows the naming convention `YYMMDD_[ID]_descriptive-slug/`
3. Each analysis folder may contain a `lab_notebook.md` with Methods, Results, etc.
4. The **notebook ID** in the folder name (e.g., `BIND-APS-001`) maps to an Obsidian entry

Keep the list of research compendia and supporting pipeline repos in the vault's `AGENTS.md`, one line per repo with the notebook ID prefix it uses. Read that list first. If it is missing, ask the user which repos to include.

## Attachment conventions

- Images saved to `attachments/` at the vault root
- Referenced in entries with: `![](../attachments/filename.png)`
- For images from subdirectories: `![](../../attachments/filename.png)`
- Prefer descriptive filenames: `260115_binding_curves.png`, not `plot1.png`
- When fetching from GitHub, use `gh api` to get download URL and `curl` to save

## Editing rules

- **Append only**: never overwrite or modify existing user text
- **Continue numbering**: when appending to Methods, continue the numbered list from the last item
- **Timestamp new entries**: prefix with `(YYYY-MM-DD)` for date context
- **Preserve heading style**: some entries use `#` headings, others use bold text — match what's there
- **Link between entries**: use Obsidian wiki-links `[display text](relative/path.md)` or standard markdown links
- **Section names vary slightly**: "Goal" vs "Goals", "Goal:" vs "# Goal" — match the existing entry's style

---
name: cohort-check
description: Verify the cohort before a plot, test or handoff. Matches sample IDs across assays, separates patient from sample denominators, lists exclusions, confirms reference genome and annotation versions, and reports counts before and after each filter. Use when the user asks "how many samples total?", "which samples are missing?", "why did we exclude these?", "what's the denominator?", or reports a sample ID or metadata mismatch.
license: MIT
---

# Cohort check

Run this before the first plot of an analysis, before a figure goes in a manuscript, and before a table goes to someone else. Compute every count from the files. Do not copy counts from an earlier message or caption.

## 1. Name the unit

Write down what one row is: patient, tumor, sample, library or run. Then count each level:

```python
df[["patient_id", "sample_id", "run_id"]].nunique(), len(df)
```

If a patient has more than one sample, say how the analysis handles it: one sample per patient, a grouped test, or cross-validation folds split by patient.

## 2. Match IDs across assays

- Compare the ID sets in both directions and list what is only in A and only in B. Matching counts do not prove matching samples.
- Join with `validate=` and `indicator=True`, so a duplicate key raises an error and unmatched rows are visible:

```python
m = a.merge(b, on="sample_id", how="outer", validate="one_to_one", indicator=True)
print(m["_merge"].value_counts())
```

- Look for case, whitespace, `-` against `_`, added suffixes, and leading zeros lost when an ID was read as a number.
- Map IDs with a table in the repo. Do not guess a match from similar names. Ask the user about each one that is left.
- Check that tumor and normal, and long-read and short-read, come from the same patient. When genotype data exist, use a sample-swap check.

## 3. Account for each filter

Report one row per step, in the order the code applies them:

| Step | Rule | Patients | Samples | Removed | Why |
|---|---|---|---|---|---|
| 0 | all samples in the metadata | | | | |
| 1 | has both assays | | | | |

- Name each removed sample and the reason in the private lab notebook.
- Missing is not zero. A sample that was not assayed leaves the denominator. A sample that was assayed with no calls stays in it.
- Check inner joins, `dropna` and minimum group sizes. They remove samples without a message.
- Compare against the last count recorded in `lab_notebook.md`. Explain any difference.

## 4. Check the denominator

- Write each percentage as count over total, and say what the total is.
- Groups in one comparison use the same denominator, or the figure states each one.
- Count subgroups after filtering. Flag any group with fewer than 5.

## 5. Check references

For each input, record the genome build and patch, the annotation release, the pipeline version, and the cohort build. Read them from file headers or run parameters, not from file names. Check for `chr` prefixes and for transcript IDs with and without a version suffix.

Stop when two inputs use different builds or annotation releases. Do not join them by coordinate or gene ID until the user picks lift-over, a rerun, or dropping one.

## Report

Start with pass or fail, then the final n for patients and samples. Follow with the filter table, unmatched IDs, references per input, and open questions. Add the table to `lab_notebook.md`. Use counts only, with no sample IDs, in anything public.

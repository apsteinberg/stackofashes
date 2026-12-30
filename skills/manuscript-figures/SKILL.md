---
name: manuscript-figures
description: Make or restyle publication figures and draft their captions. Covers exact panel sizes, Arial text of at least 6 pt, inward ticks, shared axes and palettes, and SVGs with text that stays editable in Illustrator. Use when the user says "main text figure", "supplemental figure", "do we have an svg for this?", "so I can edit in illustrator", "panel A", "composite", "minimum font size", "match the other figures", or "draft a caption".
license: MIT
---

# Manuscript figures

Read the analysis's `lab_notebook.md` and open the figures already in the manuscript folder first. Copy their palette, category names, category order and font sizes.

## Style

Set this after any `style.use` or `sns.set_theme` call, because both reset rcParams:

```python
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
    "font.size": 7, "axes.titlesize": 7, "axes.labelsize": 7,
    "xtick.labelsize": 6, "ytick.labelsize": 6, "legend.fontsize": 6,
    "svg.fonttype": "none", "pdf.fonttype": 42,
    "axes.grid": False, "axes.spines.top": False, "axes.spines.right": False,
    "xtick.direction": "in", "ytick.direction": "in",
    "figure.constrained_layout.use": True,
})
sns.set_palette("colorblind")
```

- No gridlines. Ticks point inward. Top and right spines are hidden.
- Scatter plots are the exception. Draw all four spines, with inward ticks on every side.
- No text is smaller than 6 pt at final size, including annotations, colorbar labels and heatmap cells.
- One category keeps one color, one name and one position in every panel, the supplement included. Put the mapping in one dictionary that all the scripts import.
- Panels that show the same quantity share an axis and its limits.
- Write log ticks as 10⁴, not 1e4. Do not stack bars on a log axis.
- Color meaning goes in a boxed legend, not only in the caption. The legend shows only categories that appear in the plot.

## Size

- The whole figure fits portrait A4: width at most 7.6 in, height at most 9.8 in.
- When the user gives a panel size, pass it as `figsize` and save without `bbox_inches="tight"`, which changes the size. Check the `width` and `height` in the SVG header. They are in points, and 72 pt is 1 in.

## Files

- Save each panel as WebP at 300 dpi for preview and as SVG for Illustrator, from the same figure object.
- Name files for what they show, such as `recall_long_vs_short.svg`, not `panel_b_v2.svg`.
- Keep axes and text as vectors. For scatter or coverage layers with more than about 10,000 marks, pass `rasterized=True` to that layer and save at 300 dpi or more. Report any SVG over 5 MB.
- Rebuild a missing SVG from the plotting code. Never wrap a WebP or PNG in an SVG.
- Commit the script, SVG, WebP and caption together. Report the path of each one.

## Caption

Write `caption.md` next to the figure, with one entry per panel:

- what is plotted, and the unit
- n, and whether it counts patients, samples, or something else
- what boxes, bars and error bars mean, with the replicate count for bootstrap intervals
- the test, its correction, and what the asterisks mean
- the filters and data version, so the figure can be traced to its input

Add a methods or results paragraph only when the user asks for one.

## Before you finish

1. `grep -c '<text' figure.svg` prints more than 0.
2. `grep -oE 'font-size: *[0-9.]+|font: *[0-9.]+' figure.svg | sort -u` shows nothing under 6. Exponents on log ticks are the exception, because matplotlib draws them at 70% of the tick label size.
3. Open the WebP and look for overlapping labels, clipped points, a legend over data, and missing axis lines.
4. Each n in the figure matches the plotted table and the caption. Use `cohort-check` when it does not.
5. When you restyle a figure, show the old and new versions side by side, and confirm that the data did not change.

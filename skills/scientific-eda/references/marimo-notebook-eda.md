# EDA in a Marimo notebook

When exploratory data analysis under this skill is done in a **marimo notebook** (rather than with scripts in `scripts/`), the notebook lives at the **analysis folder root** and the same workflow applies (context first, one step, lab notebook, ask why).

## Notebook placement

Marimo notebooks (`.py` files) are primary analytical artifacts and live at the root of the analysis folder, not inside `scripts/`. For example:

```text
analyses/260115_BIND-APS-001_protein_binding/
  lab_notebook.md
  plots/
  scripts/
  binding_curves.py         # marimo notebook
```

## Cell ordering convention

Marimo notebooks follow a consistent cell ordering at the top of the notebook:

1. **First cell: all package imports.** Every `import` statement goes here. When a new dependency is needed later, add it to this cell rather than importing inline elsewhere.
2. **Second cell (after the analysis goal markdown): paths and variables.** Define all file paths, directory locations, and key configuration variables in one place. This makes it easy to adapt the notebook to different data without hunting through cells. **All plot output paths must be defined here** so they are visible and easily editable at the top of the notebook.

This mirrors the convention used in Rmarkdown notebooks (packages block, then paths block) and keeps the notebook's dependencies and data sources immediately visible at the top.

## Code visibility: never hide code by default

Code cells must show their code. **Do not hide code** — an EDA notebook is a transparent record of exactly what was run, and collapsing the code defeats that purpose. When creating cells programmatically (e.g. via the marimo-pair `code_mode` API), `create_cell` defaults to `hide_code=True`; this convention overrides that default. Always create cells with `hide_code=False`, and if any cell ends up hidden, set it back to visible with `edit_cell(cell_id, hide_code=False)`.

The only acceptable exception is purely presentational markdown cells, and even those may be left visible — when in doubt, show the code.

## Variable reassignment — and duplicated per-cell loops

Marimo does **not** allow variable reassignment across cells. The correct way to handle this is to **wrap logic in functions** within the cell. Do **not** use underscore-prefixed variables (e.g., `_df`) to work around this restriction — that is an anti-pattern. Run `scripts/check_marimo.py` from this skill's folder on the notebook before finishing; it exits non-zero when a cell defines one. Instead:

```python
# GOOD: wrap in a function
@app.cell
def _(raw_df):
    def filter_data(df):
        df = df[df["quality"] > 30]
        df = df.drop_duplicates(subset=["sample_id"])
        return df

    filtered_df = filter_data(raw_df)
    return (filtered_df,)

# BAD: underscore prefix hack
@app.cell
def _(raw_df):
    _df = raw_df[raw_df["quality"] > 30]
    _df = _df.drop_duplicates(subset=["sample_id"])
    filtered_df = _df
    return (filtered_df,)
```

The same anti-pattern shows up in a second, easy-to-miss shape: **two or more cells independently looping over the same groups** (e.g. per-modality, per-sample-class) and hitting a multiple-definitions error on the loop variable, because each cell re-derives the per-group computation instead of sharing it. Reaching for `_`-prefixed loop variables in each cell papers over the collision but leaves the computation duplicated — if the grouping logic changes, every cell has to change with it. Compute the per-group result **once**, in one cell, and have downstream cells consume the result:

```python
# GOOD: compute once, consume everywhere
@app.cell
def _(df):
    def summarize_by_group(df, group_col, value_col):
        return {g: sub[value_col].agg(["mean", "std"]) for g, sub in df.groupby(group_col)}

    summary = summarize_by_group(df, "modality", "score")
    return (summary,)

@app.cell
def _(summary):
    for group, stats in summary.items():
        print(group, stats)
    return

# BAD: same loop re-derived in every consuming cell, colliding on loop-variable names
@app.cell
def _(df):
    for _group in df["modality"].unique():
        _sub = df[df["modality"] == _group]
        ...  # build a plot
    return

@app.cell
def _(df):
    for _group in df["modality"].unique():  # duplicated grouping logic
        _sub = df[df["modality"] == _group]
        ...  # print a summary table
    return
```

## Plots: save WebP artifact + emit `mo.image` for inline display

Every plot in a marimo notebook must:

1. **Save a WebP artifact** to the analysis `plots/` directory at **dpi ≥ 300** (publication resolution).
2. **Emit a self-contained `mo.image(png_bytes)`** as the cell output so it renders inline **and survives HTML export**.

**Do not just return the matplotlib `fig` object.** It renders in the live app but marimo's HTML export (`auto_download=["html"]` / `marimo export html`) **drops** the auto-rendered figure — the user opens the exported HTML and the images are missing. Instead, render the figure to in-memory PNG bytes and return `mo.image(...)`, which bakes the image into the HTML as base64.

Use two DPIs on purpose: **300** for the saved WebP artifact (publication), and a lighter **~120 view-dpi** for the inline PNG so the exported HTML does not balloon to hundreds of MB.

The plot output path must be defined in the **paths cell at the top** of the notebook (cell 2), not inline in the plotting cell.

```python
# In the imports cell (cell 1): import io, marimo as mo, matplotlib.pyplot as plt

# A shared render() helper (define once, return it for downstream plot cells):
@app.cell
def _(io, mo, plt):
    def render(fig, webp_path, save_dpi=300, view_dpi=120):
        fig.savefig(webp_path, format="webp", dpi=save_dpi, bbox_inches="tight")
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=view_dpi, bbox_inches="tight")
        plt.close(fig)
        return mo.image(buf.getvalue())
    return (render,)

# In the plotting cell — bare render(...) call is the cell's last expression:
@app.cell
def _(plt, render, binding_plot_path, data):
    def make_plot():
        fig, ax = plt.subplots(figsize=(10, 6))
        # ... plotting code ...
        return render(fig, binding_plot_path)
    make_plot()  # displayed inline AND embedded in exported HTML
    return
```

**Verify** after building: `uv run marimo export html nb.py -o /tmp/x.html`, then `grep -c 'data:image/png;base64' /tmp/x.html` should equal the number of figures.

## SVG exports: set `svg.fonttype = "none"` for Illustrator editing

If a notebook also exports an editable `.svg` (e.g. for hand-tweaking in Illustrator), set `matplotlib.rcParams["svg.fonttype"] = "none"` once in the imports cell, right after `matplotlib.style.use("default")`. Matplotlib's default (`"path"`) converts every text glyph into a `<path>` outline — no font-size property survives, so text is uneditable in Illustrator. `"none"` keeps text as real `<text>` elements with a `font-size`/`font-family` style, editable via Illustrator's Character panel (rendering then depends on the editing machine having a matching font, which is fine for local editing).

```python
# In the imports cell (cell 1), alongside matplotlib.style.use("default"):
matplotlib.rcParams["svg.fonttype"] = "none"
```

This is a one-time rcParam set — no per-plot changes needed. After changing it, re-run the notebook (`uv run marimo export html nb.py -o ...`) to regenerate existing `.svg` files with editable text.

### `render()` helper: optional `svg_path` param, `plots/svg_exports/` subdirectory

**Only add SVG export when the user explicitly asks for it** (e.g. "I want to include this in our publication") — never by default. WebP stays the default for every plot; SVGs are vector files that bloat the git repo, so don't wire up `svg_path` speculatively for figures no one asked to make Illustrator-editable yet.

Convention for the figures that *do* need it: only publication-bound figures get an SVG, so the shared `render()` helper takes an optional `svg_path=None` — pass it only for the figures that need Illustrator editing, leave it `None` for exploratory ones:

```python
def render(fig, webp_path, save_dpi=300, view_dpi=120, svg_path=None):
    fig.savefig(webp_path, format="webp", dpi=save_dpi, bbox_inches="tight")
    if svg_path is not None:
        fig.savefig(svg_path, format="svg", bbox_inches="tight")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=view_dpi, bbox_inches="tight")
    plt.close(fig)
    return mo.image(buf.getvalue())
```

SVGs go in a `plots/svg_exports/` subdirectory, separate from the WebP originals in `plots/`, both defined in the paths cell:

```python
SVG_DIR = PLOTS / "svg_exports"
SVG_DIR.mkdir(exist_ok=True)
FIG1_SVG = SVG_DIR / "fig1.svg"
```

## Markdown around code cells

Every code cell in the marimo notebook must have markdown that explains it:

- **Before** the code cell: add a markdown cell that states what the code is about to do (intent, question, or step).
- **After** the code cell: add a markdown cell that explains the results (what the output or plot shows, what it means for the analysis).

**Keep it short. Two or three sentences, or a few bullets — not paragraphs.** A
markdown cell is a caption, not a report:

- **Before**: one line of intent. "Binding affinity by protein class, hits only." That is
  enough. Do not restate the criteria, re-derive the design, or repeat caveats
  recorded elsewhere.
- **After**: the finding in a sentence or two, plus a small table only when the
  numbers *are* the finding. Interpretation, alternatives considered, and threats
  to validity belong in `lab_notebook.md`.

The lab notebook is the long-form record and the right place for depth. When a
passage would work in either, it goes in the lab notebook and the notebook cell
gets one line pointing at it — duplicating reasoning in both makes them drift, and
it is the notebook copy that goes stale.

Rules of thumb: no markdown cell longer than the code cell it describes; never a
caveat list longer than two items; a table only when the reader must compare
numbers to follow the point.

## Lab notebook integration

Even when using a marimo notebook, maintain the analysis's `lab_notebook.md`. The lab notebook should reference what was done in the notebook and capture key findings and interpretation. The marimo notebook contains the executable code; the lab notebook provides the narrative and decision record.

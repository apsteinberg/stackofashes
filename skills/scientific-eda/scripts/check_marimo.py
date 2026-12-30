# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Fail when a marimo notebook defines `_`-prefixed names at cell level.

Usage: uv run check_marimo.py notebook.py [more.py ...]
       uv run check_marimo.py --self-test

Exit codes: 0 clean, 1 `_`-prefixed names found, 2 a file could not be checked.
Names inside functions, classes, lambdas and comprehensions are allowed, and so is a bare `_`.
"""

import ast
import sys
from pathlib import Path

DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def bound_names(node, in_comp=False):
    """Yield (line, name) for each name the node binds in its own scope."""
    if isinstance(node, DEFS):
        yield node.lineno, node.name
        return
    if isinstance(node, ast.Lambda):
        return
    if isinstance(node, ast.NamedExpr):  # := inside a comprehension binds outside it
        yield node.lineno, node.target.id
        yield from bound_names(node.value, in_comp)
        return
    if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store) and not in_comp:
        yield node.lineno, node.id
    elif isinstance(node, ast.alias):
        yield node.lineno, node.asname or node.name.split(".")[0]
    elif isinstance(node, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar)) and node.name:
        yield node.lineno, node.name
    elif isinstance(node, ast.MatchMapping) and node.rest:
        yield node.lineno, node.rest
    in_comp = in_comp or isinstance(node, COMPREHENSIONS)
    for child in ast.iter_child_nodes(node):
        yield from bound_names(child, in_comp)


def app_attr(node):
    """Return "cell" for `app.cell` and `app.cell(...)`, and likewise for other app attributes."""
    if isinstance(node, ast.Call):
        node = node.func
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "app":
        return node.attr
    return None


def check(source):
    """Return sorted (line, name) hits. Raise ValueError when the source cannot be checked."""
    names, cells = [], 0
    for node in ast.parse(source).body:
        if isinstance(node, DEFS):
            kinds = {app_attr(d) for d in node.decorator_list}
            if "cell" in kinds:
                body = node.body
            elif kinds & {"function", "class_definition"}:
                body = [node]
            else:
                continue
        elif isinstance(node, ast.With) and any(app_attr(i.context_expr) == "setup" for i in node.items):
            body = node.body
        elif isinstance(node, ast.Expr) and app_attr(node.value) == "_unparsable_cell":
            raise ValueError(f"line {node.lineno}: cell has a syntax error")
        else:
            continue
        cells += 1
        for stmt in body:
            names.extend(bound_names(stmt))
    if not cells:
        raise ValueError("no marimo cells found")
    return sorted({(line, name) for line, name in names if name.startswith("_") and name != "_"})


def main(paths):
    status = 0
    for path in paths:
        try:
            hits = check(Path(path).read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError) as err:
            print(f"{path}: cannot check: {err}", file=sys.stderr)
            status = 2
            continue
        for line, name in hits:
            print(f"{path}:{line}: `{name}` is defined at cell level. Move the logic into a function.")
        if hits:
            status = max(status, 1)
    return status


def self_test():
    good = """
import marimo
__generated_with = "0.10"
app = marimo.App()

with app.setup:
    import numpy as np

@app.cell
def _(raw):
    def clean(df):
        _tmp = df.dropna()
        return _tmp
    fig, _ = make_axes()
    total = sum(_x for _x in raw)
    first = lambda _y: _y
    return clean, fig, total, first
"""
    bad = """
import marimo
app = marimo.App()

with app.setup:
    import numpy as _np

@app.cell(hide_code=True)
def _(rows):
    _df = rows
    for _i, row in enumerate(rows):
        with open(row) as _fh:
            pass
    _a, (_b, c) = 1, (2, 3)
    def _helper():
        _inner = 1
    [(_w := x) for x in rows]
    try:
        pass
    except ValueError as _err:
        pass
    return

@app.cell
async def named():
    _n: int = 1

@app.function
def _shared():
    pass
"""
    assert check(good) == [], check(good)
    assert {name for _, name in check(bad)} == {
        "_np", "_df", "_i", "_fh", "_a", "_b", "_helper", "_w", "_err", "_n", "_shared",
    }, check(bad)
    for source in ("x = 1", 'app._unparsable_cell("x = (", name="_")'):
        try:
            check(source)
        except ValueError:
            continue
        raise AssertionError(f"expected ValueError for {source!r}")
    print("self-test passed")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        self_test()
    elif not args or args[0].startswith("-"):
        sys.exit(__doc__)
    else:
        sys.exit(main(args))

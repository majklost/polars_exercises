"""Build the notebooks of exercise folders from their polars ``solutions.py``.

    uv run python tools/build.py "01_Getting_&_Knowing_Your_Data/Chipotle" ...
    uv run python tools/build.py --all

For every folder:

1. ``exercises.py`` is generated from ``solutions.py`` (only if it does not
   exist yet, or with ``--force-exercises``; it never overwrites your work):
   * markdown cells are copied,
   * a code cell assigning answer variables (``q5 = ...``) becomes
     ``q5 = ...`` + ``check("q5", q5)``,
   * a code cell whose first line is ``# exercise: keep`` is copied verbatim
     (the marker line is dropped),
   * any other code cell becomes an empty cell, unless it directly follows
     another code cell (alternative solutions are dropped).
2. ``exercises.ipynb`` is written (paired with ``exercises.py``, no outputs),
   again only when it does not exist yet / with ``--force-exercises``.
3. ``solutions.ipynb`` is written from ``solutions.py`` and executed, so the
   notebook shows the expected outputs (``--no-execute`` to skip).
"""

from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path

import jupytext
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

ROOT = Path(__file__).resolve().parents[1]
ANSWER = re.compile(r"^q\d[0-9a-z_]*$")
KEEP = "# exercise: keep"
KERNEL = {"display_name": "Python 3", "language": "python", "name": "python3"}

SETUP = """\
# Answer checker: check("q5", q5) compares your answer with the reference solution.
from checker import check"""


def answer_names(source: str) -> list[str]:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    names: list[str] = []
    for node in tree.body:
        targets = []
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
            targets = [node.target]
        for t in targets:
            if isinstance(t, ast.Name) and ANSWER.match(t.id) and t.id not in names:
                names.append(t.id)
    return names


def make_exercises(sol_nb):
    nb = nbformat.v4.new_notebook(metadata=dict(sol_nb.metadata))
    nb.cells.append(nbformat.v4.new_code_cell(SETUP))
    prev_code = False
    step_text = ""
    for cell in sol_nb.cells:
        if cell.cell_type != "code":
            nb.cells.append(cell)
            step_text = cell.source if prev_code else step_text + cell.source
            prev_code = False
            continue
        src = cell.source
        if src.lstrip().startswith(KEEP):
            body = src.lstrip()[len(KEEP):].lstrip("\n")
            nb.cells.append(nbformat.v4.new_code_cell(body))
        elif names := answer_names(src):
            lines = [f"{n} = ..." for n in names]
            opt = ", ordered=True" if "ordered=True" in step_text else ""
            lines += [f'check("{n}", {n}{opt})' for n in names]
            lines.append(names[-1])
            nb.cells.append(nbformat.v4.new_code_cell("\n".join(lines)))
        elif not prev_code:
            nb.cells.append(nbformat.v4.new_code_cell(""))
        prev_code = True
    return nb


def paired(nb):
    nb.metadata["kernelspec"] = KERNEL
    nb.metadata.setdefault("jupytext", {})["formats"] = "ipynb,py:percent"
    nb.metadata["jupytext"].pop("text_representation", None)
    nb.metadata["jupytext"].pop("notebook_metadata_filter", None)
    return nb


def build(folder: Path, force_exercises: bool, execute: bool, exercises_only: bool = False) -> None:
    sol_py = folder / "solutions.py"
    if not sol_py.exists():
        print(f"skip {folder}: no solutions.py")
        return
    sol_nb = paired(jupytext.read(sol_py))
    jupytext.write(sol_nb, sol_py, fmt="py:percent")  # normalise header

    ex_py, ex_ipynb = folder / "exercises.py", folder / "exercises.ipynb"
    if force_exercises or not (ex_py.exists() or ex_ipynb.exists()):
        ex_nb = paired(make_exercises(sol_nb))
        jupytext.write(ex_nb, ex_py, fmt="py:percent")
        jupytext.write(ex_nb, ex_ipynb)
        print(f"{folder}: wrote exercises.py / exercises.ipynb")
    else:
        print(f"{folder}: exercises exist, left untouched")
    if exercises_only:
        return

    out = jupytext.read(sol_py)
    out = paired(out)
    if execute:
        ExecutePreprocessor(timeout=1200, kernel_name="python3").preprocess(
            out, {"metadata": {"path": str(folder)}}
        )
    jupytext.write(out, folder / "solutions.ipynb")
    print(f"{folder}: wrote solutions.ipynb{' (executed)' if execute else ''}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("folders", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--force-exercises", action="store_true")
    ap.add_argument("--no-execute", action="store_true")
    ap.add_argument("--exercises-only", action="store_true", help="do not touch solutions.ipynb")
    a = ap.parse_args()
    folders = [Path(f) for f in a.folders]
    if a.all:
        folders = sorted(p.parent for p in ROOT.glob("*/*/solutions.py"))
    if not folders:
        sys.exit("nothing to build")
    for f in folders:
        build(f.resolve(), a.force_exercises, not a.no_execute, a.exercises_only)


if __name__ == "__main__":
    main()

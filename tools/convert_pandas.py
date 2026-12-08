"""Turn the original pandas notebooks of one exercise folder into the new layout.

    uv run python tools/convert_pandas.py "01_Getting_&_Knowing_Your_Data/Chipotle"

* the "with solutions" notebook  -> solutions_pandas.py   (reference, py:percent)
* every original *.ipynb is then removed with `git rm`

The polars `exercises.py` / `solutions.py` are written by hand afterwards and
paired with notebooks by tools/sync.sh.
"""

import re
import subprocess
import sys
from pathlib import Path

import jupytext

KERNEL = {"display_name": "Python 3", "language": "python", "name": "python3"}


def classify(nb: Path) -> str:
    n = nb.stem.lower()
    if n == "solutions":
        return "outputs_only"
    if "solution" in n:
        return "with_solutions"
    if re.fullmatch(r"exercises?", n):
        return "exercises"
    return "unknown"


def write_py(nb_path: Path, out: Path) -> None:
    nb = jupytext.read(nb_path)
    nb.metadata["kernelspec"] = KERNEL
    nb.metadata.pop("language_info", None)
    for cell in nb.cells:
        cell.outputs = [] if cell.cell_type == "code" else getattr(cell, "outputs", None)
    jupytext.write(nb, out, fmt="py:percent")


def main(folder: str) -> None:
    d = Path(folder)
    nbs = sorted(d.glob("*.ipynb"))
    kinds: dict[str, list[Path]] = {}
    for nb in nbs:
        kinds.setdefault(classify(nb), []).append(nb)
    if "unknown" in kinds:
        sys.exit(f"cannot classify {kinds['unknown']}")

    sols = kinds.get("with_solutions", [])
    # Getting_Financial_Data has two "solution" notebooks; prefer the one with code
    sol = max(sols, key=lambda p: ("code" in p.stem.lower(), p.stat().st_size)) if sols else None
    if sol:
        write_py(sol, d / "solutions_pandas.py")

    subprocess.run(["git", "rm", "-q", *map(str, nbs)], check=True)
    print(f"{d}: {[p.name for p in nbs]} -> solutions_pandas.py")


if __name__ == "__main__":
    for f in sys.argv[1:]:
        main(f)

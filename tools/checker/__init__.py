"""Answer checker for the polars exercises.

Usage inside an exercise notebook / ``exercises.py``::

    from checker import check

    q5 = chipo.height
    check("q5", q5)

The expected answers come from the ``solutions.py`` file in the same folder:
every top-level variable named like ``q5``, ``q13b`` or ``q4_2`` is an answer.
``solutions.py`` is executed once in a subprocess and its answers are cached in
``.answers_cache.pkl`` next to it (rebuilt automatically when it changes).

The comparison is deliberately forgiving about things that do not change the
meaning of the result, and tells you when it had to be forgiving:

* integer / float width (``UInt32`` vs ``Int64``, ``1`` vs ``1.0``),
* column names and column order of a DataFrame,
* row order (unless ``ordered=True`` is passed),
* a 1x1 DataFrame or 1-element Series vs a scalar,
* a single-column DataFrame vs a Series, a list vs a Series,
* a LazyFrame (it is collected).
"""

from __future__ import annotations

import inspect
import math
import os
import pickle
import subprocess
import sys
import textwrap
from datetime import date, datetime, time, timedelta
from pathlib import Path
from typing import Any

import polars as pl
from polars.testing import assert_frame_equal

__all__ = ["check", "expected", "rebuild"]

ANSWER_PREFIX = "q"
REL_TOL = 1e-9
ABS_TOL = 1e-9
CACHE_NAME = ".answers_cache.pkl"
SOLUTIONS_NAME = "solutions.py"

_memory: dict[Path, dict[str, Any]] = {}


# --------------------------------------------------------------------------- #
# Locating and loading the reference answers
# --------------------------------------------------------------------------- #
def _exercise_dir(depth: int = 2) -> Path:
    """Folder of the calling exercise: its ``__file__`` if it has one, else cwd."""
    frame = inspect.stack()[depth].frame
    file = frame.f_globals.get("__file__")
    if file and Path(file).exists():
        here = Path(file).resolve().parent
        if (here / SOLUTIONS_NAME).exists():
            return here
    return Path.cwd().resolve()


def _is_answer_name(name: str) -> bool:
    return (
        name.startswith(ANSWER_PREFIX)
        and len(name) > 1
        and name[1].isdigit()
        and name.replace("_", "").isalnum()
    )


_RUNNER = textwrap.dedent(
    """
    # Runs solutions.py cell by cell (jupytext "# %%" cells) and snapshots every
    # answer variable right after the cell that assigns it, so that later in-place
    # changes (df.columns = ..., df[...] = ...) cannot alter an earlier answer.
    import ast, copy, os, pickle, re, sys
    os.environ.setdefault("MPLBACKEND", "Agg")
    src, out = sys.argv[1], sys.argv[2]
    ANSWER = re.compile(r"^q\\d[0-9a-z_]*$")

    def assigned(tree):
        names = set()
        for node in tree.body:
            targets = []
            if isinstance(node, ast.Assign):
                targets = node.targets
            elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
                targets = [node.target]
            for t in targets:
                for n in ast.walk(t):
                    if isinstance(n, ast.Name) and ANSWER.match(n.id):
                        names.add(n.id)
        return names

    def snapshot(value):
        if hasattr(value, "collect") and hasattr(value, "explain"):
            value = value.collect()
        if hasattr(value, "clone"):
            return value.clone()
        try:
            return copy.deepcopy(value)
        except Exception:
            return value

    text = open(src, encoding="utf-8").read()
    cells = re.split(r"^# %%.*$", text, flags=re.M)
    ns = {"__name__": "__main__", "__file__": src}
    answers, skipped = {}, []
    for i, cell in enumerate(cells):
        if not cell.strip():
            continue
        tree = ast.parse(cell, filename=src)
        exec(compile(tree, f"{src} [cell {i}]", "exec"), ns)
        for name in assigned(tree):
            answers[name] = snapshot(ns[name])
    for name in list(answers):
        try:
            pickle.dumps(answers[name])
        except Exception:
            skipped.append(name)
            del answers[name]
    with open(out, "wb") as fh:
        pickle.dump({"answers": answers, "skipped": skipped}, fh)
    """
)


def _load(folder: Path, force: bool = False) -> dict[str, Any]:
    solutions = folder / SOLUTIONS_NAME
    cache = folder / CACHE_NAME
    if not solutions.exists():
        raise FileNotFoundError(
            f"No {SOLUTIONS_NAME} in {folder}. Run the exercise from its own folder."
        )

    if not force and folder in _memory:
        return _memory[folder]

    stale = (
        force
        or not cache.exists()
        or cache.stat().st_mtime < solutions.stat().st_mtime
        or cache.stat().st_mtime < Path(__file__).stat().st_mtime
    )
    if stale:
        print(f"[checker] computing reference answers from {SOLUTIONS_NAME} ...")
        env = {**os.environ, "MPLBACKEND": "Agg"}
        proc = subprocess.run(
            [sys.executable, "-c", _RUNNER, str(solutions), str(cache)],
            cwd=folder,
            env=env,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"Running {solutions} failed:\n{proc.stderr[-3000:]}"
            )

    with open(cache, "rb") as fh:
        data = pickle.load(fh)
    _memory[folder] = data["answers"]
    return _memory[folder]


def rebuild() -> None:
    """Force re-running ``solutions.py`` for the current exercise."""
    _load(_exercise_dir(), force=True)


def expected(name: str) -> Any:
    """Return the reference answer (spoiler!)."""
    return _load(_exercise_dir())[name]


# --------------------------------------------------------------------------- #
# Comparison
# --------------------------------------------------------------------------- #
class Mismatch(Exception):
    pass


_SCALAR_TYPES = (bool, int, float, str, bytes, date, datetime, time, timedelta, type(None))


def _to_python_scalar(x: Any) -> Any:
    """numpy scalars -> python scalars; leave everything else alone."""
    if hasattr(x, "item") and type(x).__module__ == "numpy" and getattr(x, "ndim", 1) == 0:
        return x.item()
    return x


def _is_scalar(x: Any) -> bool:
    return isinstance(_to_python_scalar(x), _SCALAR_TYPES)


def _normalize(x: Any, notes: list[str]) -> Any:
    if isinstance(x, pl.LazyFrame):
        notes.append("you returned a LazyFrame; it was collected for comparison")
        x = x.collect()
    if isinstance(x, tuple) and not hasattr(x, "_fields"):
        x = list(x)
    if type(x).__module__ == "numpy" and hasattr(x, "tolist"):
        x = x.tolist()
    return _to_python_scalar(x)


def _scalar_equal(got: Any, exp: Any) -> bool:
    if isinstance(exp, bool) or isinstance(got, bool):
        return got == exp
    if isinstance(exp, (int, float)) and isinstance(got, (int, float)):
        if isinstance(exp, float) and math.isnan(exp):
            return isinstance(got, float) and math.isnan(got)
        return math.isclose(got, exp, rel_tol=REL_TOL, abs_tol=ABS_TOL)
    return got == exp


def _decimals(x: float) -> int:
    text = repr(x)
    return len(text.split(".")[1]) if "." in text and "e" not in text else 0


def _rounded_match(got: Any, exp: Any) -> int | None:
    """If ``got`` is ``exp`` rounded to >= 2 decimals, return the number of decimals."""
    if isinstance(got, float) and isinstance(exp, float) and not isinstance(got, bool):
        k = _decimals(got)
        if 2 <= k < _decimals(exp) and math.isclose(round(exp, k), got, rel_tol=REL_TOL, abs_tol=ABS_TOL):
            return k
    return None


def _as_frame(x: Any, notes: list[str], what: str) -> pl.DataFrame:
    if isinstance(x, pl.DataFrame):
        return x
    if isinstance(x, pl.Series):
        return x.to_frame()
    if isinstance(x, list):
        return pl.Series("value", x, strict=False).to_frame()
    raise Mismatch(f"expected a table-like answer, got {type(x).__name__}")


def _compare_frames(
    got: pl.DataFrame, exp: pl.DataFrame, notes: list[str], ordered: bool
) -> None:
    if got.columns[:1] == exp.columns[:1] == ["statistic"] and got.shape != exp.shape:
        # describe() output: DataFrame.describe and Series.describe differ only in
        # statistics that are null for the column (mean of a string column, ...)
        def informative(df: pl.DataFrame) -> pl.DataFrame:
            if df.width == 1:
                return df
            return df.filter(~pl.all_horizontal(pl.exclude("statistic").is_null()))

        got, exp = informative(got), informative(exp)
        notes.append("describe() rows that are null for every column were ignored")

    if got.shape != exp.shape:
        raise Mismatch(f"shape differs: you have {got.shape}, expected {exp.shape}")

    got = _align_columns(got, exp, notes, ordered)
    _check_dtypes(got, exp, notes)

    kwargs = dict(check_dtypes=False, check_exact=False, rel_tol=REL_TOL, abs_tol=ABS_TOL)
    exp_rounded = _round_like(got, exp)
    candidates = [(exp, None)]
    if exp_rounded is not None:
        candidates.append(exp_rounded)

    error: Exception | None = None
    for reference, rounded_note in candidates:
        try:
            assert_frame_equal(got, reference, check_row_order=True, **kwargs)
        except AssertionError as err_ordered:
            if ordered:
                error = error or err_ordered
                continue
            try:
                assert_frame_equal(got, reference, check_row_order=False, **kwargs)
            except Exception as err_unordered:
                error = error or err_unordered
                continue
            notes.append("row order differs from the reference (fine unless the task asks for an order)")
        if rounded_note:
            notes.append(rounded_note)
        return
    raise Mismatch(_first_line(error))


def _align_columns(
    got: pl.DataFrame, exp: pl.DataFrame, notes: list[str], ordered: bool
) -> pl.DataFrame:
    """Rename / reorder ``got``'s columns to ``exp``'s.

    Columns present in both are matched by name, the remaining ones by position.
    With ``ordered=True`` the column order must match as well.
    """
    if got.columns == exp.columns:
        return got
    shared = set(got.columns) & set(exp.columns)
    got_rest = [c for c in got.columns if c not in shared]
    exp_rest = [c for c in exp.columns if c not in shared]
    mapping = dict(zip(got_rest, exp_rest))
    renamed = [mapping.get(c, c) for c in got.columns]

    if ordered and renamed != exp.columns:
        raise Mismatch(f"column order differs: you have {got.columns}")
    if mapping:
        pairs = ", ".join(f"{g!r} ~ {e!r}" for g, e in mapping.items())
        notes.append(f"column names differ from the reference ({pairs})")
    elif renamed != exp.columns:
        notes.append("column order differs from the reference")
    return got.rename(mapping).select(exp.columns)


def _dtype_family(dt: pl.DataType) -> Any:
    if dt.is_numeric():
        return "number"
    if dt == pl.String or isinstance(dt, (pl.Categorical, pl.Enum)) or dt in (pl.Categorical, pl.Enum):
        return "text"
    return dt.base_type()


def _check_dtypes(got: pl.DataFrame, exp: pl.DataFrame, notes: list[str]) -> None:
    """Numeric width, int vs float and String vs Categorical are fine; other kinds must match."""
    for col in exp.columns:
        g, e = got.schema[col], exp.schema[col]
        if g == e or pl.Null in (g, e):
            continue
        gf, ef = _dtype_family(g), _dtype_family(e)
        if gf != ef:
            raise Mismatch(f"column {col!r} has dtype {g}, which is not the expected kind of data")
        if gf not in ("number",):
            notes.append(f"column {col!r} has dtype {g}, reference has {e}")


def _round_like(got: pl.DataFrame, exp: pl.DataFrame) -> tuple[pl.DataFrame, str] | None:
    """If float columns of ``got`` are rounded (>= 2 decimals) but the reference is not,
    return the reference rounded the same way (plus a note)."""
    changes: dict[str, int] = {}
    for col in exp.columns:
        if not (exp.schema[col].is_float() and got.schema[col].is_numeric()):
            continue
        g = got[col].cast(pl.Float64).fill_nan(None)
        e = exp[col].fill_nan(None)
        for k in range(2, 10):
            off = (g - g.round(k)).abs().max()
            if off is None or off < 1e-12:
                diff = (e - e.round(k)).abs().max()
                if diff is not None and diff >= 1e-12:
                    changes[col] = k
                break
    if not changes:
        return None
    rounded = exp.with_columns(pl.col(c).round(k) for c, k in changes.items())
    desc = ", ".join(f"{c!r} to {k} decimals" for c, k in changes.items())
    return rounded, f"matches the reference rounded ({desc})"


def _first_line(err: Exception) -> str:
    """Only the headline of a polars assertion error: the rest shows the reference values."""
    return str(err).strip().splitlines()[0]


def _compare(got: Any, exp: Any, notes: list[str], ordered: bool) -> None:
    got = _normalize(got, notes)
    exp = _normalize(exp, [])

    # --- scalar reference -------------------------------------------------- #
    if _is_scalar(exp):
        if isinstance(got, pl.DataFrame) and got.shape == (1, 1):
            notes.append("you returned a 1x1 DataFrame; .item() gives the plain value")
            got = got.item()
        elif isinstance(got, pl.Series) and got.len() == 1:
            notes.append("you returned a 1-element Series; .item() gives the plain value")
            got = got.item()
        elif isinstance(got, list) and len(got) == 1:
            got = got[0]
        got = _to_python_scalar(got)
        if not _is_scalar(got):
            raise Mismatch(f"expected a single value, got {type(got).__name__}")
        if isinstance(exp, str) and isinstance(got, str) and got.strip() != got:
            got = got.strip()
        if _scalar_equal(got, exp):
            return
        if (k := _rounded_match(got, exp)) is not None:
            notes.append(f"matches the reference rounded to {k} decimals")
            return
        raise Mismatch(f"value differs: you have {got!r}")

    # --- polars dtypes / schemas ------------------------------------------ #
    if isinstance(exp, (pl.DataType, type)) and not isinstance(exp, list):
        if not isinstance(got, (pl.DataType, type)):
            raise Mismatch(f"expected a data type (e.g. pl.Int64), got {type(got).__name__}")
        if got != exp:
            raise Mismatch(f"you have {got!r}")
        return
    if isinstance(exp, (pl.Schema, dict)):
        if isinstance(got, (pl.Schema, dict)) and dict(got) == dict(exp):
            return
        if isinstance(got, (pl.Schema, dict)) and set(dict(got).items()) == set(dict(exp).items()):
            return
        if not isinstance(got, (pl.Schema, dict)):
            raise Mismatch(f"expected a mapping, got {type(got).__name__}")
        raise Mismatch("mapping differs")

    # --- list reference (e.g. column names) ------------------------------- #
    if isinstance(exp, list) and not isinstance(got, (pl.DataFrame,)):
        if isinstance(got, pl.Series):
            got = got.to_list()
        if not isinstance(got, list):
            raise Mismatch(f"expected a list, got {type(got).__name__}")
        if len(got) != len(exp):
            raise Mismatch(f"length differs: you have {len(got)}, expected {len(exp)}")
        if all(_scalar_equal(g, e) for g, e in zip(got, exp)):
            return
        if not ordered:
            try:
                if sorted(got) == sorted(exp):
                    notes.append("same elements, different order")
                    return
            except TypeError:
                pass
        raise Mismatch("list contents differ")

    # --- Series / DataFrame reference ------------------------------------- #
    if isinstance(exp, pl.Series):
        if isinstance(got, pl.DataFrame) and got.width == 1:
            notes.append("you returned a single-column DataFrame, reference is a Series")
        elif isinstance(got, pl.DataFrame):
            raise Mismatch(f"expected a Series, got a DataFrame with {got.width} columns")
        if isinstance(got, pl.Series) and got.name != exp.name:
            got = got.rename(exp.name)
        _compare_frames(_as_frame(got, notes, "yours"), exp.to_frame(), notes, ordered)
        return

    if isinstance(exp, pl.DataFrame):
        if isinstance(got, pl.Series):
            notes.append("you returned a Series, reference is a DataFrame")
        _compare_frames(_as_frame(got, notes, "yours"), exp, notes, ordered)
        return

    # --- anything else ----------------------------------------------------- #
    if got != exp:
        raise Mismatch(f"you have {got!r}")


def check(name: str, answer: Any, *, ordered: bool = False, reveal: bool = False) -> bool:
    """Compare ``answer`` with the reference answer ``name`` (e.g. ``"q5"``).

    ordered: require the same row / element order as the reference.
    reveal:  print the reference answer when yours does not match.
    """
    if answer is Ellipsis:
        print(f"⏳ {name}: not answered yet")
        return False
    answers = _load(_exercise_dir())
    if name not in answers:
        print(f"⚠️  {name}: no reference answer (open question, or the solution is not checkable)")
        return False

    exp = answers[name]
    notes: list[str] = []
    try:
        _compare(answer, exp, notes, ordered)
    except Mismatch as err:
        print(f"❌ {name}: {err}")
        if reveal:
            print("   reference answer:")
            print(textwrap.indent(repr(exp), "   "))
        else:
            print("   (pass reveal=True to see the reference answer)")
        return False

    print(f"✅ {name}: correct")
    for note in dict.fromkeys(notes):
        print(f"   note: {note}")
    return True

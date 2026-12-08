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
    import os, pickle, runpy, sys
    os.environ.setdefault("MPLBACKEND", "Agg")
    src, out = sys.argv[1], sys.argv[2]
    ns = runpy.run_path(src, run_name="__main__")
    answers, skipped = {}, []
    for name, value in ns.items():
        if not (name.startswith("q") and len(name) > 1 and name[1].isdigit()):
            continue
        if hasattr(value, "collect") and hasattr(value, "explain"):
            value = value.collect()
        try:
            pickle.dumps(value)
        except Exception:
            skipped.append(name)
            continue
        answers[name] = value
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

    if got.columns != exp.columns:
        if set(got.columns) == set(exp.columns):
            notes.append("column order differs from the reference")
            got = got.select(exp.columns)
        else:
            notes.append(
                f"column names differ (yours: {got.columns}, reference: {exp.columns}); "
                "compared by position"
            )
            got = got.rename(dict(zip(got.columns, exp.columns)))

    for col in exp.columns:
        g, e = got.schema[col], exp.schema[col]
        if g != e:
            if g.is_numeric() and e.is_numeric():
                continue  # width / int-vs-float: harmless
            notes.append(f"column {col!r} has dtype {g}, reference has {e}")

    kwargs = dict(check_dtypes=False, check_exact=False, rel_tol=REL_TOL, abs_tol=ABS_TOL)
    try:
        assert_frame_equal(got, exp, check_row_order=True, **kwargs)
        return
    except AssertionError as first:
        if ordered:
            raise Mismatch(_first_line(first)) from None
        try:
            assert_frame_equal(got, exp, check_row_order=False, **kwargs)
        except Exception:
            raise Mismatch(_first_line(first)) from None
        notes.append("row order differs from the reference (fine unless the task asks for an order)")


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

"""Sanity check of all exercises.

    uv run python tools/selftest.py [folder ...]

For every folder with a solutions.py:
* rebuilds the reference answers (runs solutions.py),
* checks every reference answer against itself (must pass, no notes),
* checks that exercises.py asks for exactly the same answer variables.
"""

import contextlib
import io
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import checker  # noqa: E402


def main() -> int:
    folders = [Path(f).resolve() for f in sys.argv[1:]] or sorted(
        p.parent for p in ROOT.glob("*/*/solutions.py")
    )
    failed = skipped = 0
    for folder in folders:
        rel = folder.relative_to(ROOT)
        os.chdir(folder)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                answers = checker._load(folder, force=True)
        except Exception as err:  # noqa: BLE001
            if "No such file or directory" in str(err):
                print(f"SKIP {rel}: local data file missing")
                skipped += 1
                continue
            print(f"FAIL {rel}: solutions.py does not run\n{err}")
            failed += 1
            continue

        problems = []
        for name, value in answers.items():
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                ok = checker.check(name, value)
            if not ok or "note:" in out.getvalue():
                problems.append(f"{name}: {out.getvalue().strip()}")

        ex = folder / "exercises.py"
        code = "\n".join(
            line for line in (ex.read_text().splitlines() if ex.exists() else [])
            if not line.lstrip().startswith("#")
        )
        asked = set(re.findall(r'check\("([^"]+)"', code))
        if missing := sorted(set(answers) - asked):
            problems.append(f"not asked in exercises.py: {missing}")
        if extra := sorted(asked - set(answers)):
            problems.append(f"asked in exercises.py but no reference answer: {extra}")

        status = "ok  " if not problems else "FAIL"
        failed += bool(problems)
        print(f"{status} {rel} ({len(answers)} answers)")
        for p in problems:
            print("     " + p.replace("\n", "\n     "))
    print(f"\n{len(folders) - failed - skipped}/{len(folders)} folders ok, {skipped} skipped")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

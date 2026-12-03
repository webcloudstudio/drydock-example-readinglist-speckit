"""Persistent-row oracle for the published ReadingList store. Hand-authored.

    python persist.py seed APP_DIR STATE_JSON     P01: add rows to APP_DIR's own store, record them
    python persist.py verify APP_DIR STATE_JSON   P02/P03: rows survive with original id, status and
                                                  title, and appear in the R01 status filters
    python persist.py --list                      print the case IDs

Runs the application with the working directory APP_DIR and no DATABASE_PATH override, so it
reads and writes the published store (``data/app.db``). Seed before Refit; verify after rebuild.
Exits 0 pass, 1 fail, 2 usage or absent application.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ENTRY = "readinglist.py"
TITLES = ("Persist Alpha", "Persist Beta", "Persist Gamma")


def call(app: Path, *args: str) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k not in {"DATABASE_PATH", "PYTHONPATH"}}
    venv = app / ".venv/bin/python"
    python = str(venv) if venv.is_file() else sys.executable
    return subprocess.run([python, str(app / ENTRY), *args], capture_output=True, cwd=app,
                          env=env, timeout=30)


def lines(app: Path, *args: str) -> list[str] | None:
    result = call(app, "list", *args)
    if result.returncode != 0 or result.stderr or (result.stdout and not result.stdout.endswith(b"\n")):
        return None
    try:
        return result.stdout.decode("utf-8").split("\n")[:-1]
    except UnicodeDecodeError:
        return None


def seed(app: Path, state: Path) -> int:
    if state.is_file():
        expected = json.loads(state.read_text(encoding="utf-8"))["rows"]
        if [row for row in (lines(app) or []) if row in expected] != expected:
            print("FAIL P01: previously seeded rows differ from recorded state")
            return 1
        print(f"PASS P01 existing seed {expected}")
        return 0
    ids = []
    for title in TITLES:
        result = call(app, "add", title)
        if result.returncode != 0 or not result.stdout.strip().isdigit():
            print(f"FAIL P01: add {title!r} exited {result.returncode}: {result.stderr!r}")
            return 1
        ids.append(int(result.stdout))
    if call(app, "read", str(ids[1])).returncode != 0:
        print("FAIL P01: read failed")
        return 1
    expected = [f"{ids[0]}\tunread\t{TITLES[0]}", f"{ids[1]}\tread\t{TITLES[1]}",
                f"{ids[2]}\tunread\t{TITLES[2]}"]
    listed = lines(app) or []
    if [line for line in listed if line in expected] != expected:
        print(f"FAIL P01: seeded rows not listed in order: {listed}")
        return 1
    state.parent.mkdir(parents=True, exist_ok=True)
    state.write_text(json.dumps({"rows": expected}, indent=2) + "\n", encoding="utf-8")
    print(f"PASS P01 seeded {expected}")
    return 0


def verify(app: Path, state: Path) -> int:
    expected = json.loads(state.read_text(encoding="utf-8"))["rows"]
    failed = 0
    listed = lines(app) or []
    if [line for line in listed if line in expected] != expected:
        print(f"FAIL P02: seeded rows changed or reordered; listed {listed}")
        failed += 1
    else:
        print("PASS P02 seeded rows survive with original id, status and title")
    read, unread = lines(app, "--status", "read"), lines(app, "--status", "unread")
    if ([row for row in (read or []) if row in expected] != [expected[1]]
            or [row for row in (unread or []) if row in expected] != [expected[0], expected[2]]):
        print(f"FAIL P03: status filters over seeded rows: read={read} unread={unread}")
        failed += 1
    else:
        print("PASS P03 seeded rows appear under the matching status filter")
    return 1 if failed else 0


def selftest(work: Path):
    """Seed a baseline control, swap in the revised entry point, verify; then lose the store."""
    here = Path(__file__).resolve().parent
    app, state = work / "persist-app", work / "persist-state.json"
    shutil.copytree(here / "controls/baseline", app)
    out = [("P-S1 seed on the baseline control", seed(app, state) == 0, "")]
    shutil.copyfile(here / "controls/revised" / ENTRY, app / ENTRY)
    out.append(("P-S2 verify after a rebuild that keeps the store", verify(app, state) == 0, ""))
    (app / "data/app.db").unlink()
    out.append(("P-S3 verify fails when the store is lost", verify(app, state) == 1, ""))
    return out


def main(argv: list[str]) -> int:
    if argv == ["--list"]:
        print("P01\nP02\nP03")
        return 0
    if len(argv) != 3 or argv[0] not in {"seed", "verify"}:
        print(__doc__, file=sys.stderr)
        return 2
    app, state = Path(argv[1]).resolve(), Path(argv[2]).resolve()
    if not (app / ENTRY).is_file():
        print(f"ERROR application entry point not found: {app / ENTRY}", file=sys.stderr)
        return 2
    return seed(app, state) if argv[0] == "seed" else verify(app, state)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

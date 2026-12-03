"""Black-box CLI oracle harness for a Drydock Spec Kit UAT kit. Hand-authored.

Each kit carries its own copy of this file; no kit imports from a sibling at execution time.

Entry points (``baseline.py`` / ``delta.py``) call :func:`main` with a suite function that
registers cases on an :class:`Oracle`. Grader exit codes:

* ``0`` every case passed (or, with ``--against-baseline``, the delta failed for its intended
  reason while every preserved case passed);
* ``1`` at least one case failed;
* ``2`` usage error, or the application entry point is absent. An absent or unrunnable
  application is never a pass and never satisfies ``--against-baseline``.

Case kinds steer ``--against-baseline``: every ``new`` case must produce the specified baseline rejection, every
``preserve`` case must pass, and ``neutral`` cases are ignored.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TIMEOUT_SECONDS = 30
#: new: must fail on the baseline; preserve: must pass on it; neutral: either (not discriminating)
NEW, PRESERVE, NEUTRAL = "new", "preserve", "neutral"


class AppMissing(Exception):
    pass


class Oracle:
    def __init__(self, app_dir: Path, entry: str, *, listing: bool = False, against_baseline: bool = False,
                 rejection_codes: tuple[int, ...] = ()) -> None:
        self.app = Path(app_dir).resolve()
        self.entry = self.app / entry
        self.listing = listing
        self.against_baseline = against_baseline
        self.rejection_codes = rejection_codes
        if not listing and not self.entry.is_file():
            raise AppMissing(f"application entry point not found: {self.entry}")
        venv = self.app / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        self.python = str(venv) if venv.is_file() else sys.executable
        self.results: list[tuple[str, str, bool]] = []
        self._work = Path(tempfile.mkdtemp(prefix="ddk-oracle-"))

    def close(self) -> None:
        shutil.rmtree(self._work, ignore_errors=True)

    def scratch(self, name: str) -> Path:
        path = self._work / name
        path.mkdir(parents=True, exist_ok=False)
        return path

    def run(self, args, *, cwd: Path, stdin: bytes = b"", env: dict | None = None):
        full_env = {**os.environ, "PYTHONIOENCODING": "utf-8", **(env or {})}
        full_env.pop("PYTHONPATH", None)
        try:
            return subprocess.run(
                [self.python, str(self.entry), *map(str, args)],
                input=stdin,
                capture_output=True,
                cwd=cwd,
                env=full_env,
                timeout=TIMEOUT_SECONDS,
            )
        except subprocess.TimeoutExpired as exc:
            return subprocess.CompletedProcess(exc.cmd, -9, exc.stdout or b"", b"TIMEOUT")

    def record(self, case_id: str, ok: bool, detail: str, *, kind: str = NEW) -> None:
        self.results.append((case_id, kind, ok))
        print(f"{'PASS' if ok else 'FAIL'} {case_id}{'' if ok else ': ' + detail}")

    def expect(self, case_id: str, args, *, cwd: Path, code: int, stdout: bytes,
               stdin: bytes = b"", env: dict | None = None, kind: str = NEW) -> None:
        """Exit code and stdout bytes must match. On success stderr must be empty."""
        if self.listing:
            self.results.append((case_id, kind, True))
            return
        result = self.run(args, cwd=cwd, stdin=stdin, env=env)
        ok = (
            result.returncode == code
            and result.stdout == stdout
            and (code != 0 or result.stderr == b"")
        )
        crashed = b"Traceback (most recent call last)" in result.stderr or result.returncode < 0
        expected = f"exit {code}, stdout {stdout!r}"
        if self.against_baseline and kind == NEW:
            ok = result.returncode in self.rejection_codes and result.stdout == b""
            expected = f"baseline rejection exit {self.rejection_codes}, empty stdout"
        detail = (
            f"argv={list(map(str, args))} exit={result.returncode} stdout={result.stdout!r} "
            f"stderr={result.stderr[-300:]!r}; expected {expected}"
        )
        self.record(case_id, ok and not crashed, detail, kind=kind)


def _usage(prog: str) -> int:
    print(f"usage: python {prog} [--list | --against-baseline] APP_DIR", file=sys.stderr)
    return 2


def main(suite, entry: str, *, rejection_codes: tuple[int, ...] = ()) -> int:
    prog = Path(sys.argv[0]).name
    args = sys.argv[1:]
    if args == ["--list"]:
        oracle = Oracle(Path("."), entry, listing=True)
        try:
            suite(oracle)
        finally:
            oracle.close()
        for case_id, *_ in oracle.results:
            print(case_id)
        return 0
    against = False
    if rejection_codes and args[:1] == ["--against-baseline"]:
        against, args = True, args[1:]
    if len(args) != 1:
        return _usage(prog)
    try:
        oracle = Oracle(Path(args[0]), entry, against_baseline=against, rejection_codes=rejection_codes)
    except AppMissing as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 2
    try:
        suite(oracle)
    finally:
        oracle.close()
    results = oracle.results
    if against:
        new = [r for r in results if r[1] == NEW]
        preserved = [r for r in results if r[1] == PRESERVE]
        wrong = [r[0] for r in new if not r[2]]
        broken = [r[0] for r in preserved if not r[2]]
        ok = bool(new) and not wrong and not broken
        print(
            f"against-baseline: {len(new)} new cases, {len(wrong)} wrong rejection {wrong}; "
            f"{len(preserved)} preserved, {len(broken)} broken {broken}"
        )
        print("BASELINE REJECTS DELTA AS INTENDED" if ok else "BASELINE CHECK FAILED")
        return 0 if ok else 1
    failed = [r[0] for r in results if not r[2]]
    print(f"{len(results) - len(failed)} passed, {len(failed)} failed")
    return 1 if failed else 0

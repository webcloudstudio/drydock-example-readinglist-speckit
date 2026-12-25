"""Fixtures for behavior tests: run the real command-line tool against an isolated store."""

from __future__ import annotations

import os
import sqlite3
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import pytest

APP_ROOT = Path(__file__).resolve().parent.parent
ENTRY = APP_ROOT / "readinglist.py"


@dataclass(frozen=True)
class Run:
    returncode: int
    stdout: bytes
    stderr: bytes


@pytest.fixture
def store(tmp_path: Path) -> Path:
    """A database path inside a fresh temporary directory; the file does not exist yet."""
    return tmp_path / "app.db"


@pytest.fixture
def run(store: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[..., Run]:
    """Invoke ``python readinglist.py`` with DATABASE_PATH pointing at the temporary store."""
    monkeypatch.delenv("DATABASE_URL", raising=False)

    def _run(*args: str, database: Path | None = None, env_extra: dict[str, str] | None = None) -> Run:
        env = dict(os.environ)
        env["DATABASE_PATH"] = str(database if database is not None else store)
        if env_extra:
            env.update(env_extra)
        completed = subprocess.run(
            [sys.executable, str(ENTRY), *args],
            cwd=str(tmp_path_of(store)),
            env=env,
            capture_output=True,
            timeout=60,
        )
        return Run(completed.returncode, completed.stdout, completed.stderr)

    return _run


def tmp_path_of(store: Path) -> Path:
    return store.parent


@pytest.fixture
def read_rows(store: Path) -> Callable[[], list[tuple[int, str, str]]]:
    """Read every stored entry back directly from the database file, ordered by id."""

    def _read(database: Path | None = None) -> list[tuple[int, str, str]]:
        path = database if database is not None else store
        connection = sqlite3.connect(str(path))
        try:
            return connection.execute(
                "SELECT id, title, status FROM entries ORDER BY id"
            ).fetchall()
        finally:
            connection.close()

    return _read

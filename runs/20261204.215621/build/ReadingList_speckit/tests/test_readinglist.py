import os
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest


ENTRY = Path(__file__).resolve().parents[1] / "readinglist.py"


def run_cli(database: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    env = os.environ.copy()
    env["DATABASE_PATH"] = str(database)
    env.pop("DATABASE_URL", None)
    return subprocess.run(
        [sys.executable, str(ENTRY), *args], capture_output=True, env=env, cwd=database.parent
    )


def test_add_returns_id_and_strips_title(tmp_path: Path) -> None:
    store = tmp_path / "reading.db"
    assert run_cli(store, "add", "Dune").stdout == b"1\n"
    second = run_cli(store, "add", "  Emma  ")
    assert (second.returncode, second.stdout, second.stderr) == (0, b"2\n", b"")
    with sqlite3.connect(store) as db:
        assert db.execute("SELECT title, status FROM entries ORDER BY id").fetchall() == [
            ("Dune", "unread"), ("Emma", "unread")
        ]


@pytest.mark.parametrize("title", ["   ", "A\tB", "A\nB", "A\rB"])
def test_add_rejects_invalid_title_without_insert(tmp_path: Path, title: str) -> None:
    store = tmp_path / "reading.db"
    result = run_cli(store, "add", title)
    assert result.returncode == 3
    assert result.stdout == b""
    with sqlite3.connect(store) as db:
        assert db.execute("SELECT COUNT(*) FROM entries").fetchone() == (0,)


def test_add_keeps_ids_after_deletion_and_list_is_utf8_lf(tmp_path: Path) -> None:
    store = tmp_path / "reading.db"
    assert run_cli(store, "add", "first").stdout == b"1\n"
    assert run_cli(store, "add", "second").stdout == b"2\n"
    with sqlite3.connect(store) as db:
        db.execute("DELETE FROM entries WHERE id = 2")
    title = "Café — 東京"
    assert run_cli(store, "add", title).stdout == b"3\n"
    listed = run_cli(store, "list")
    assert (listed.returncode, listed.stdout) == (
        0, f"1\tunread\tfirst\n3\tunread\t{title}\n".encode("utf-8")
    )
    assert b"\r\n" not in listed.stdout


@pytest.mark.parametrize(
    "args", [(), ("unknown",), ("add",), ("add", "a", "b"), ("read",), ("read", "1", "extra")]
)
def test_invalid_command_or_arity_exits_two(tmp_path: Path, args: tuple[str, ...]) -> None:
    result = run_cli(tmp_path / "reading.db", *args)
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr


def test_list_empty_store_is_empty_output(tmp_path: Path) -> None:
    result = run_cli(tmp_path / "reading.db", "list")
    assert (result.returncode, result.stdout) == (0, b"")


def test_read_marks_existing_entry_and_persists_for_list(tmp_path: Path) -> None:
    store = tmp_path / "reading.db"
    assert run_cli(store, "add", "Dune").returncode == 0
    assert run_cli(store, "add", "Emma").returncode == 0
    marked = run_cli(store, "read", "2")
    assert (marked.returncode, marked.stdout, marked.stderr) == (0, b"", b"")
    listed = run_cli(store, "list")
    assert (listed.returncode, listed.stdout) == (
        0, b"1\tunread\tDune\n2\tread\tEmma\n"
    )


def test_read_missing_entry_returns_four_without_output(tmp_path: Path) -> None:
    result = run_cli(tmp_path / "reading.db", "read", "9")
    assert result.returncode == 4
    assert result.stdout == b""


@pytest.mark.parametrize("identifier", ["1x", "1_0", "+1", " 1"])
def test_read_invalid_id_returns_two_without_output(tmp_path: Path, identifier: str) -> None:
    result = run_cli(tmp_path / "reading.db", "read", identifier)
    assert result.returncode == 2
    assert result.stdout == b""


def test_read_already_read_entry_is_idempotent(tmp_path: Path) -> None:
    store = tmp_path / "reading.db"
    assert run_cli(store, "add", "Emma").returncode == 0
    assert run_cli(store, "read", "1").returncode == 0
    repeated = run_cli(store, "read", "1")
    assert (repeated.returncode, repeated.stdout) == (0, b"")
    assert run_cli(store, "list").stdout == b"1\tread\tEmma\n"

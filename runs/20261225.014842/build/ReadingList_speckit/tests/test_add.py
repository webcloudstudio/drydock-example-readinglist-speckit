"""User Story 1: add titles to the reading list.

Each test acts through the command line, then reads the stored state back from the database file.
"""

from __future__ import annotations

import os
import sqlite3
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

import pytest

from conftest import ENTRY, Run


# --- Acceptance scenarios (001-reading-list-us1-s1 .. s3) -------------------------------------

def test_first_add_to_empty_store_writes_id_one(run: Callable[..., Run]) -> None:
    result = run("add", "Dune")

    assert result.stdout == b"1\n"
    assert result.stderr == b""
    assert result.returncode == 0


def test_add_strips_surrounding_whitespace_and_writes_next_id(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    run("add", "Dune")

    result = run("add", "  Emma  ")

    assert result.returncode == 0
    assert result.stdout == b"2\n"
    assert read_rows() == [(1, "Dune", "unread"), (2, "Emma", "unread")]


def test_whitespace_only_title_exits_3_and_stores_nothing(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    run("add", "Dune")

    result = run("add", "   ")

    assert result.returncode == 3
    assert result.stdout == b""
    assert read_rows() == [(1, "Dune", "unread")]


# --- Title rules (FR-001) ----------------------------------------------------------------------

@pytest.mark.parametrize("bad", ["Dune\tMessiah", "Dune\nMessiah", "Dune\rMessiah"])
def test_title_with_interior_control_character_is_rejected_without_output(
    run: Callable[..., Run], bad: str
) -> None:
    result = run("add", bad)

    assert result.returncode == 3
    assert result.stdout == b""


def test_rejected_titles_consume_no_id(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    for bad in ("Dune\tMessiah", "Dune\nMessiah", "   "):
        assert run("add", bad).returncode == 3

    result = run("add", "Dune")

    assert result.stdout == b"1\n"
    assert read_rows() == [(1, "Dune", "unread")]


def test_rejected_title_does_not_create_the_store(run: Callable[..., Run], store: Path) -> None:
    result = run("add", "")

    assert result.returncode == 3
    assert not store.exists()


def test_interior_whitespace_is_kept(run: Callable[..., Run], read_rows: Callable[[], list]) -> None:
    result = run("add", "  Dune  Messiah  ")

    assert result.returncode == 0
    assert result.stdout == b"1\n"
    assert read_rows() == [(1, "Dune  Messiah", "unread")]


def test_non_ascii_title_round_trips_as_exact_utf8_bytes(
    run: Callable[..., Run], store: Path
) -> None:
    title = "Caf\u00e9 \u8aad\u66f8"

    result = run("add", title)

    assert result.returncode == 0
    assert result.stdout == b"1\n"
    connection = sqlite3.connect(str(store))
    try:
        stored = connection.execute("SELECT CAST(title AS BLOB) FROM entries WHERE id = 1").fetchone()[0]
    finally:
        connection.close()
    assert stored == title.encode("utf-8")


def test_add_output_uses_lf_line_endings(run: Callable[..., Run]) -> None:
    result = run("add", "Dune")

    assert result.stdout == b"1\n"
    assert b"\r" not in result.stdout


# --- Identity and status (FR-002, data-model) --------------------------------------------------

def test_ids_ascend_from_one_in_insertion_order(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    titles = ["Dune", "Emma", "Ulysses"]

    outputs = [run("add", title).stdout for title in titles]

    assert outputs == [b"1\n", b"2\n", b"3\n"]
    assert read_rows() == [(1, "Dune", "unread"), (2, "Emma", "unread"), (3, "Ulysses", "unread")]


def test_new_entry_has_unread_status(run: Callable[..., Run], read_rows: Callable[[], list]) -> None:
    run("add", "Dune")

    assert read_rows() == [(1, "Dune", "unread")]


def test_title_of_exactly_one_character_is_accepted(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    result = run("add", "x")

    assert result.returncode == 0
    assert read_rows() == [(1, "x", "unread")]


# --- Persistence across invocations (FR-007) ---------------------------------------------------

def test_entry_added_by_one_process_is_visible_to_the_next(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    run("add", "Dune")

    result = run("add", "Emma")

    assert result.stdout == b"2\n"
    assert read_rows() == [(1, "Dune", "unread"), (2, "Emma", "unread")]


def test_missing_parent_directories_of_database_path_are_created(
    run: Callable[..., Run], tmp_path: Path, read_rows: Callable[..., list]
) -> None:
    database = tmp_path / "nested" / "dir" / "app.db"

    result = run("add", "Dune", database=database)

    assert result.returncode == 0
    assert database.is_file()
    assert read_rows(database) == [(1, "Dune", "unread")]


# --- Store location (plan) ---------------------------------------------------------------------

def test_without_database_path_the_store_is_data_app_db_under_cwd(tmp_path: Path) -> None:
    env = {key: value for key, value in os.environ.items() if key not in ("DATABASE_PATH", "DATABASE_URL")}

    completed = subprocess.run(
        [sys.executable, str(ENTRY), "add", "Dune"],
        cwd=str(tmp_path),
        env=env,
        capture_output=True,
        timeout=60,
    )

    assert completed.returncode == 0
    assert completed.stdout == b"1\n"
    assert (tmp_path / "data" / "app.db").is_file()


# --- Usage errors (FR-006) ---------------------------------------------------------------------

@pytest.mark.parametrize(
    "args",
    [
        [],
        ["add"],
        ["add", "a", "b"],
        ["bogus", "Dune"],
    ],
    ids=["no-command", "add-without-title", "add-with-extra-argument", "unknown-command"],
)
def test_usage_errors_exit_2_with_empty_stdout(run: Callable[..., Run], args: list[str]) -> None:
    result = run(*args)

    assert result.returncode == 2
    assert result.stdout == b""


def test_usage_error_stores_nothing(run: Callable[..., Run], store: Path) -> None:
    assert run("add").returncode == 2

    assert not store.exists()

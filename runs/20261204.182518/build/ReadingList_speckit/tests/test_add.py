"""User Story 1: ``readinglist.py add TITLE``.

Each test runs the application as a separate process against an isolated store in a temporary
directory, then reads the stored rows back through the shipped persistence interface.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from persistence import open_database

APP = Path(__file__).resolve().parent.parent / "readinglist.py"


def run_app(args: list[str], database: Path | None, cwd: Path | None = None) -> subprocess.CompletedProcess:
    env = {key: value for key, value in os.environ.items() if key != "DATABASE_PATH"}
    if database is not None:
        env["DATABASE_PATH"] = str(database)
    return subprocess.run(
        [sys.executable, str(APP), *args],
        capture_output=True,
        env=env,
        cwd=cwd,
        check=False,
    )


def stored_rows(database: Path) -> list[tuple[int, str, str]]:
    if not database.exists():
        return []  # a rejected add on a fresh path never creates the store file
    with open_database(str(database)) as store:
        return [(row.id, row.title, row.status) for row in store.entries.list()]


@pytest.fixture
def database(tmp_path: Path) -> Path:
    return tmp_path / "nested" / "dir" / "app.db"


def test_add_to_empty_store_writes_id_one_and_stores_unread_entry(database: Path) -> None:
    result = run_app(["add", "Dune"], database)

    assert result.stdout == b"1\n"
    assert result.stderr == b""
    assert result.returncode == 0
    assert stored_rows(database) == [(1, "Dune", "unread")]


def test_add_strips_surrounding_whitespace_before_storing(database: Path) -> None:
    assert run_app(["add", "Dune"], database).returncode == 0

    result = run_app(["add", "  Emma  "], database)

    assert result.stdout == b"2\n"
    assert result.returncode == 0
    assert stored_rows(database) == [(1, "Dune", "unread"), (2, "Emma", "unread")]


def test_add_strips_leading_and_trailing_tabs_before_checking(database: Path) -> None:
    result = run_app(["add", "\tDune\t"], database)

    assert result.returncode == 0
    assert result.stdout == b"1\n"
    assert stored_rows(database) == [(1, "Dune", "unread")]


def test_ids_ascend_one_per_accepted_add(database: Path) -> None:
    ids = [run_app(["add", title], database).stdout for title in ("A", "B", "C")]

    assert ids == [b"1\n", b"2\n", b"3\n"]


def test_blank_title_exits_3_with_empty_stdout_and_stores_nothing(database: Path) -> None:
    assert run_app(["add", "Dune"], database).returncode == 0

    result = run_app(["add", "   "], database)

    assert result.returncode == 3
    assert result.stdout == b""
    assert result.stderr != b""
    assert stored_rows(database) == [(1, "Dune", "unread")]


def test_blank_title_on_empty_store_stores_nothing(database: Path) -> None:
    result = run_app(["add", ""], database)

    assert result.returncode == 3
    assert result.stdout == b""
    assert stored_rows(database) == []


@pytest.mark.parametrize("bad", ["Di\tune", "Di\nune", "Di\rune"], ids=["tab", "newline", "carriage-return"])
def test_title_containing_tab_or_line_break_is_rejected_and_not_stored(database: Path, bad: str) -> None:
    assert run_app(["add", "Seed"], database).returncode == 0

    result = run_app(["add", bad], database)

    assert result.returncode == 3
    assert result.stdout == b""
    assert stored_rows(database) == [(1, "Seed", "unread")]


def test_rejected_add_does_not_consume_an_id(database: Path) -> None:
    assert run_app(["add", "A"], database).stdout == b"1\n"
    assert run_app(["add", "   "], database).returncode == 3

    result = run_app(["add", "B"], database)

    assert result.stdout == b"2\n"
    assert stored_rows(database) == [(1, "A", "unread"), (2, "B", "unread")]


def test_non_breaking_space_inside_title_is_accepted_and_kept(database: Path) -> None:
    title = "Ta le"

    result = run_app(["add", title], database)

    assert result.returncode == 0
    assert result.stdout == b"1\n"
    assert stored_rows(database) == [(1, title, "unread")]


def test_unicode_title_round_trips_byte_exactly_with_lf_output(database: Path) -> None:
    title = "Crème 読書"

    result = run_app(["add", title], database)

    assert result.returncode == 0
    assert result.stdout == b"1\n"
    assert b"\r" not in result.stdout
    assert stored_rows(database) == [(1, title, "unread")]
    assert stored_rows(database)[0][1].encode("utf-8") == title.encode("utf-8")


def test_entry_added_by_one_process_is_visible_to_the_next(database: Path) -> None:
    assert run_app(["add", "Dune"], database).returncode == 0

    second = run_app(["add", "Emma"], database)

    assert second.returncode == 0
    assert second.stdout == b"2\n"
    assert stored_rows(database) == [(1, "Dune", "unread"), (2, "Emma", "unread")]


def test_missing_database_parent_directories_are_created(database: Path) -> None:
    assert not database.parent.exists()

    result = run_app(["add", "Dune"], database)

    assert result.returncode == 0
    assert database.is_file()


def test_default_database_is_data_app_db_in_working_directory(tmp_path: Path) -> None:
    result = run_app(["add", "Dune"], None, cwd=tmp_path)

    assert result.returncode == 0
    assert result.stdout == b"1\n"
    assert (tmp_path / "data" / "app.db").is_file()
    assert stored_rows(tmp_path / "data" / "app.db") == [(1, "Dune", "unread")]


@pytest.mark.parametrize(
    "args",
    [[], ["add"], ["add", "A", "B"], ["bogus"]],
    ids=["no-subcommand", "missing-title", "extra-argument", "unknown-subcommand"],
)
def test_usage_errors_exit_2_with_empty_stdout(database: Path, args: list[str]) -> None:
    result = run_app(args, database)

    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""

"""User Story 2: ``readinglist.py read ID`` and ``readinglist.py list``.

Each test runs the application as a separate process against an isolated store in a temporary
directory, then reads the stored rows back through the shipped persistence interface.
"""

from __future__ import annotations

import os
import sqlite3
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
        return []
    with open_database(str(database)) as store:
        return [(row.id, row.title, row.status) for row in store.entries.list()]


@pytest.fixture
def database(tmp_path: Path) -> Path:
    return tmp_path / "nested" / "dir" / "app.db"


@pytest.fixture
def seeded(database: Path) -> Path:
    """A store holding entry 1 ``Dune`` and entry 2 ``Emma``, both unread, added by earlier processes."""
    assert run_app(["add", "Dune"], database).returncode == 0
    assert run_app(["add", "Emma"], database).returncode == 0
    return database


# --- read ----------------------------------------------------------------------------------------


def test_read_marks_entry_read_and_list_shows_it_in_a_new_process(seeded: Path) -> None:
    result = run_app(["read", "2"], seeded)

    assert result.returncode == 0
    assert result.stdout == b""
    listing = run_app(["list"], seeded)
    assert listing.returncode == 0
    assert listing.stdout == b"1\tunread\tDune\n2\tread\tEmma\n"


def test_read_changes_only_the_named_entry_status_in_the_store(seeded: Path) -> None:
    assert run_app(["read", "2"], seeded).returncode == 0

    assert stored_rows(seeded) == [(1, "Dune", "unread"), (2, "Emma", "read")]


def test_read_persists_status_to_sqlite_file_at_database_path(database: Path) -> None:
    assert run_app(["add", "Dune"], database).returncode == 0
    assert run_app(["read", "1"], database).returncode == 0

    con = sqlite3.connect(database)
    try:
        rows = con.execute("SELECT id, title, status FROM entries ORDER BY id").fetchall()
    finally:
        con.close()
    assert rows == [(1, "Dune", "read")]


def test_reading_an_already_read_entry_again_exits_0_and_leaves_it_read(database: Path) -> None:
    assert run_app(["add", "Dune"], database).returncode == 0

    first = run_app(["read", "1"], database)
    second = run_app(["read", "1"], database)

    assert first.returncode == 0
    assert second.returncode == 0
    assert first.stdout == b""
    assert second.stdout == b""
    assert stored_rows(database) == [(1, "Dune", "read")]


def test_read_of_missing_entry_exits_4_with_empty_stdout_and_changes_nothing(seeded: Path) -> None:
    result = run_app(["read", "9"], seeded)

    assert result.returncode == 4
    assert result.stdout == b""
    assert result.stderr != b""
    assert stored_rows(seeded) == [(1, "Dune", "unread"), (2, "Emma", "unread")]


def test_read_on_empty_store_exits_4_and_stores_nothing(database: Path) -> None:
    result = run_app(["read", "1"], database)

    assert result.returncode == 4
    assert result.stdout == b""
    assert stored_rows(database) == []


def test_read_of_id_zero_exits_4_because_ids_start_at_one(seeded: Path) -> None:
    result = run_app(["read", "0"], seeded)

    assert result.returncode == 4
    assert result.stdout == b""
    assert stored_rows(seeded) == [(1, "Dune", "unread"), (2, "Emma", "unread")]


def test_read_of_negative_id_exits_4_because_no_entry_has_it(seeded: Path) -> None:
    result = run_app(["read", "-1"], seeded)

    assert result.returncode == 4
    assert result.stdout == b""


def test_read_of_id_beyond_sqlite_integer_range_exits_4(seeded: Path) -> None:
    result = run_app(["read", str(2**63)], seeded)

    assert result.returncode == 4
    assert result.stdout == b""
    assert stored_rows(seeded) == [(1, "Dune", "unread"), (2, "Emma", "unread")]


@pytest.mark.parametrize("bad", ["abc", "1.5", "0x1", "", " 1", "1 ", "1e3", "١"])
def test_read_of_non_integer_id_exits_2_with_empty_stdout_and_changes_nothing(seeded: Path, bad: str) -> None:
    result = run_app(["read", bad], seeded)

    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""
    assert stored_rows(seeded) == [(1, "Dune", "unread"), (2, "Emma", "unread")]


def test_read_accepts_plus_signed_base_10_integer_literal(seeded: Path) -> None:
    assert run_app(["read", "+2"], seeded).returncode == 0
    assert stored_rows(seeded) == [(1, "Dune", "unread"), (2, "Emma", "read")]


def test_read_of_valid_id_after_bad_id_on_same_store_still_exits_0(seeded: Path) -> None:
    assert run_app(["read", "abc"], seeded).returncode == 2

    assert run_app(["read", "1"], seeded).returncode == 0


@pytest.mark.parametrize("args", [["read"], ["read", "1", "2"]], ids=["missing-id", "extra-argument"])
def test_read_with_wrong_argument_count_exits_2_with_empty_stdout(seeded: Path, args: list[str]) -> None:
    result = run_app(args, seeded)

    assert result.returncode == 2
    assert result.stdout == b""
    assert stored_rows(seeded) == [(1, "Dune", "unread"), (2, "Emma", "unread")]


# --- list ----------------------------------------------------------------------------------------


def test_list_on_empty_store_writes_nothing_and_exits_0(database: Path) -> None:
    result = run_app(["list"], database)

    assert result.returncode == 0
    assert result.stdout == b""


def test_list_with_one_entry_writes_its_tab_separated_line(database: Path) -> None:
    assert run_app(["add", "Dune"], database).returncode == 0

    result = run_app(["list"], database)

    assert result.returncode == 0
    assert result.stdout == b"1\tunread\tDune\n"


def test_list_orders_by_id_ascending_regardless_of_read_status(database: Path) -> None:
    for title in ("A", "B", "C"):
        assert run_app(["add", title], database).returncode == 0
    assert run_app(["read", "3"], database).returncode == 0
    assert run_app(["read", "1"], database).returncode == 0

    result = run_app(["list"], database)

    assert result.returncode == 0
    assert result.stdout == b"1\tread\tA\n2\tunread\tB\n3\tread\tC\n"


def test_list_does_not_change_the_store(seeded: Path) -> None:
    assert run_app(["read", "2"], seeded).returncode == 0
    before = stored_rows(seeded)

    assert run_app(["list"], seeded).returncode == 0

    assert stored_rows(seeded) == before


def test_list_round_trips_non_ascii_titles_byte_exactly_as_utf8_with_lf(database: Path) -> None:
    title = "Café 漢字"
    assert run_app(["add", title], database).returncode == 0
    assert run_app(["read", "1"], database).returncode == 0

    result = run_app(["list"], database)

    assert result.returncode == 0
    assert result.stdout == "1\tread\tCafé 漢字\n".encode("utf-8")
    assert b"\r" not in result.stdout


def test_list_sees_entries_added_by_earlier_invocations_with_original_ids(database: Path) -> None:
    for title in ("Dune", "Emma", "Ulysses"):
        assert run_app(["add", title], database).returncode == 0

    result = run_app(["list"], database)

    assert result.stdout == b"1\tunread\tDune\n2\tunread\tEmma\n3\tunread\tUlysses\n"


@pytest.mark.parametrize("args", [["list", "extra"], ["list", "1"]], ids=["one-extra", "id-argument"])
def test_list_with_extra_argument_exits_2_with_empty_stdout(seeded: Path, args: list[str]) -> None:
    result = run_app(args, seeded)

    assert result.returncode == 2
    assert result.stdout == b""


# --- usage ---------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "args",
    [[], ["bogus"], ["READ", "1"], ["List"]],
    ids=["no-subcommand", "unknown-subcommand", "uppercase-read", "uppercase-list"],
)
def test_missing_or_unknown_subcommand_exits_2_with_empty_stdout(seeded: Path, args: list[str]) -> None:
    result = run_app(args, seeded)

    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""
    assert stored_rows(seeded) == [(1, "Dune", "unread"), (2, "Emma", "unread")]


def test_add_still_works_after_read_and_list_are_added(seeded: Path) -> None:
    assert run_app(["read", "1"], seeded).returncode == 0

    result = run_app(["add", "Ulysses"], seeded)

    assert result.returncode == 0
    assert result.stdout == b"3\n"
    assert stored_rows(seeded) == [(1, "Dune", "read"), (2, "Emma", "unread"), (3, "Ulysses", "unread")]

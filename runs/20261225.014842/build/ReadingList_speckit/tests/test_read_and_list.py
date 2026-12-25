"""User Story 2: mark entries read and list them.

Each test acts through the command line, then reads the stored state back from the database file
(or, for ``list``, parses the declared output contract byte for byte).
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from conftest import Run


def _seed(run: Callable[..., Run], *titles: str) -> None:
    for title in titles:
        assert run("add", title).returncode == 0


# --- Acceptance scenarios (001-reading-list-us2-s1 .. s3) -------------------------------------

def test_read_then_list_in_new_process_shows_entry_status_changed(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    _seed(run, "Dune", "Emma")

    marked = run("read", "2")
    listed = run("list")

    assert marked.returncode == 0
    assert marked.stdout == b""
    assert listed.returncode == 0
    assert listed.stdout == b"1\tunread\tDune\n2\tread\tEmma\n"
    assert read_rows() == [(1, "Dune", "unread"), (2, "Emma", "read")]


def test_list_of_empty_store_writes_nothing_and_exits_0(run: Callable[..., Run]) -> None:
    result = run("list")

    assert result.returncode == 0
    assert result.stdout == b""


def test_read_of_absent_id_exits_4_with_empty_stdout(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    _seed(run, "Dune")

    result = run("read", "9")

    assert result.returncode == 4
    assert result.stdout == b""
    assert read_rows() == [(1, "Dune", "unread")]


# --- read ID (FR-003) --------------------------------------------------------------------------

def test_read_on_empty_store_exits_4(run: Callable[..., Run], read_rows: Callable[..., list]) -> None:
    result = run("read", "1")

    assert result.returncode == 4
    assert result.stdout == b""
    assert read_rows() == []


def test_read_marks_only_the_named_entry(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    _seed(run, "A", "B", "C")

    for target in ("3", "1"):
        result = run("read", target)
        assert result.returncode == 0, target
        assert result.stdout == b""

    assert read_rows() == [(1, "A", "read"), (2, "B", "unread"), (3, "C", "read")]


def test_reading_an_entry_twice_exits_0_and_keeps_it_read(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    _seed(run, "X")
    assert run("read", "1").returncode == 0

    second = run("read", "1")

    assert second.returncode == 0
    assert second.stdout == b""
    assert read_rows() == [(1, "X", "read")]


def test_reading_an_entry_does_not_change_its_title(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    _seed(run, "  Dune  Messiah  ")

    assert run("read", "1").returncode == 0

    assert read_rows() == [(1, "Dune  Messiah", "read")]


def test_reading_an_absent_id_leaves_the_store_unchanged(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    _seed(run, "A", "B")

    assert run("read", "3").returncode == 4

    assert read_rows() == [(1, "A", "unread"), (2, "B", "unread")]


@pytest.mark.parametrize("absent", ["0", "-1", "-7", str(2**63), str(10**30)])
def test_ids_that_cannot_name_an_entry_exit_4(
    run: Callable[..., Run], read_rows: Callable[[], list], absent: str
) -> None:
    _seed(run, "X")

    result = run("read", absent)

    assert result.returncode == 4
    assert result.stdout == b""
    assert read_rows() == [(1, "X", "unread")]


@pytest.mark.parametrize("bad", ["abc", "1.5", "", "1e3", "0x1", "1 2"])
def test_id_that_is_not_a_base_10_integer_exits_2_and_changes_nothing(
    run: Callable[..., Run], read_rows: Callable[[], list], bad: str
) -> None:
    _seed(run, "X")

    result = run("read", bad)

    assert result.returncode == 2
    assert result.stdout == b""
    assert read_rows() == [(1, "X", "unread")]


def test_read_store_is_created_on_first_use_when_missing(
    run: Callable[..., Run], store: Path
) -> None:
    result = run("read", "1")

    assert result.returncode == 4
    assert result.stdout == b""
    assert store.is_file()


# --- list (FR-004) -----------------------------------------------------------------------------

def test_list_writes_one_line_per_entry_in_ascending_id_order(
    run: Callable[..., Run]
) -> None:
    _seed(run, "Ulysses", "Dune", "Emma")
    assert run("read", "2").returncode == 0

    result = run("list")

    assert result.returncode == 0
    assert result.stdout == b"1\tunread\tUlysses\n2\tread\tDune\n3\tunread\tEmma\n"


def test_list_with_one_entry_writes_one_line(run: Callable[..., Run]) -> None:
    _seed(run, "Dune")

    result = run("list")

    assert result.returncode == 0
    assert result.stdout == b"1\tunread\tDune\n"


def test_list_does_not_change_stored_statuses(
    run: Callable[..., Run], read_rows: Callable[[], list]
) -> None:
    _seed(run, "Dune")
    assert run("read", "1").returncode == 0

    assert run("list").stdout == b"1\tread\tDune\n"
    assert run("list").stdout == b"1\tread\tDune\n"

    assert read_rows() == [(1, "Dune", "read")]


def test_list_reports_each_entry_with_its_id_status_and_title_after_reread(
    run: Callable[..., Run]
) -> None:
    _seed(run, "A", "B", "C")
    assert run("read", "3").returncode == 0

    # A later process sees the same entries as the earlier ones, with their original ids.
    assert run("list").stdout == b"1\tunread\tA\n2\tunread\tB\n3\tread\tC\n"


def test_list_output_is_utf8_with_lf_endings_and_titles_round_trip_exactly(
    run: Callable[..., Run]
) -> None:
    title = "\u00dcn\u00efcode \u66f8\u540d"
    _seed(run, title)
    assert run("read", "1").returncode == 0

    result = run("list")

    assert result.returncode == 0
    assert result.stdout == ("1\tread\t" + title + "\n").encode("utf-8")
    assert b"\r" not in result.stdout


# --- Usage errors (FR-006) ---------------------------------------------------------------------

@pytest.mark.parametrize(
    "args",
    [
        ["read"],
        ["read", "1", "2"],
        ["list", "extra"],
    ],
    ids=["read-without-id", "read-with-two-ids", "list-with-extra-argument"],
)
def test_wrong_argument_count_exits_2_with_empty_stdout(
    run: Callable[..., Run], read_rows: Callable[[], list], args: list[str]
) -> None:
    _seed(run, "X")

    result = run(*args)

    assert result.returncode == 2
    assert result.stdout == b""
    assert read_rows() == [(1, "X", "unread")]

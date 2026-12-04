"""Reading list command-line application.

Run as ``python readinglist.py``. Subcommands:

- ``add TITLE`` stores a new ``unread`` entry and writes its id (User Story 1).
- ``read ID`` marks an entry ``read`` and writes nothing (User Story 2).
- ``list`` writes every entry as ``id<TAB>status<TAB>title`` ordered by id (User Story 2).

The database file is ``DATABASE_PATH`` when set, otherwise ``data/app.db`` relative to the current
working directory.

Exit codes: 0 success, 1 store failure, 2 usage error, 3 invalid title, 4 no such entry.
"""

from __future__ import annotations

import os
import re
import sqlite3
import sys
from collections.abc import Sequence

from check_environment import require_environment
from persistence import PersistenceError, initialize_database

__all__ = [
    "DEFAULT_DATABASE_PATH",
    "EXIT_FAILURE",
    "EXIT_INVALID_TITLE",
    "EXIT_NOT_FOUND",
    "EXIT_OK",
    "EXIT_USAGE",
    "main",
]

DEFAULT_DATABASE_PATH = "data/app.db"
EXIT_OK = 0
EXIT_FAILURE = 1
EXIT_USAGE = 2
EXIT_INVALID_TITLE = 3
EXIT_NOT_FOUND = 4

USAGE = "usage: python readinglist.py add TITLE | read ID | list"

# Base-10 integer literal: optional sign, ASCII digits only. Anything else is a usage error.
_INTEGER = re.compile(r"[+-]?[0-9]+")
# Inclusive bounds of a SQLite INTEGER. An id outside them cannot name an entry.
_MIN_ID = -(2**63)
_MAX_ID = 2**63 - 1


def database_path() -> str:
    """The store named by ``DATABASE_PATH``, else the default relative path."""
    return os.environ.get("DATABASE_PATH") or DEFAULT_DATABASE_PATH


def normalise_title(raw: str) -> str | None:
    """Strip surrounding whitespace; ``None`` when the result is empty or holds a tab or line break."""
    title = raw.strip()
    if not title or any(character in title for character in ("\t", "\n", "\r")):
        return None
    return title


def parse_id(raw: str) -> int | None:
    """Return the id named by ``raw``, or ``None`` when it is not a base-10 integer."""
    if _INTEGER.fullmatch(raw) is None:
        return None
    return int(raw)


def add_title(raw: str, path: str) -> int:
    """Store ``raw`` as an unread entry in the store at ``path`` and return its id.

    Raises ``ValueError`` for a rejected title and nothing is stored.
    """
    title = normalise_title(raw)
    if title is None:
        raise ValueError("title must not be empty and must not contain a tab or newline")
    database = initialize_database(path)
    try:
        created = database.entries.create(title=title)
    finally:
        database.close()
    return created.id


def mark_read(entry_id: int, path: str) -> bool:
    """Mark entry ``entry_id`` read in the store at ``path``; ``False`` when no such entry exists.

    Marking an entry that is already read succeeds and leaves it read.
    """
    database = initialize_database(path)
    try:
        updated = database.entries.update(id=entry_id, status="read")
    finally:
        database.close()
    return updated is not None


def list_entries(path: str) -> str:
    """Render every entry in the store at ``path``, one ``id<TAB>status<TAB>title`` line each, by id."""
    database = initialize_database(path)
    try:
        entries = database.entries.list()
    finally:
        database.close()
    return "".join(f"{entry.id}\t{entry.status}\t{entry.title}\n" for entry in entries)


def _write_stdout(text: str) -> None:
    """Write ``text`` to standard output as UTF-8 with LF line endings, whatever the platform."""
    sys.stdout.buffer.write(text.encode("utf-8"))
    sys.stdout.buffer.flush()


def _store_failure(action: str, exc: BaseException) -> int:
    print(f"{action}: cannot store entry: {exc}", file=sys.stderr)
    return EXIT_FAILURE


def main(argv: Sequence[str]) -> int:
    if not require_environment():
        return EXIT_FAILURE
    arguments = list(argv)
    command = arguments[0] if arguments else None
    if command == "add" and len(arguments) == 2:
        try:
            entry_id = add_title(arguments[1], database_path())
        except ValueError as exc:
            print(f"add: {exc}", file=sys.stderr)
            return EXIT_INVALID_TITLE
        except (PersistenceError, sqlite3.Error, OSError) as exc:
            return _store_failure("add", exc)
        _write_stdout(f"{entry_id}\n")
        return EXIT_OK
    if command == "read" and len(arguments) == 2:
        entry_id = parse_id(arguments[1])
        if entry_id is None:
            print(f"read: not an entry id: {arguments[1]!r}", file=sys.stderr)
            return EXIT_USAGE
        if not (_MIN_ID <= entry_id <= _MAX_ID):
            print(f"read: no entry {arguments[1]}", file=sys.stderr)
            return EXIT_NOT_FOUND
        try:
            found = mark_read(entry_id, database_path())
        except (PersistenceError, sqlite3.Error, OSError) as exc:
            return _store_failure("read", exc)
        if not found:
            print(f"read: no entry {entry_id}", file=sys.stderr)
            return EXIT_NOT_FOUND
        return EXIT_OK
    if command == "list" and len(arguments) == 1:
        try:
            text = list_entries(database_path())
        except (PersistenceError, sqlite3.Error, OSError) as exc:
            return _store_failure("list", exc)
        _write_stdout(text)
        return EXIT_OK
    print(USAGE, file=sys.stderr)
    return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

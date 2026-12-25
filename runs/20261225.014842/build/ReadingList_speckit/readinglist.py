"""Reading list command-line tool.

User Story 1: ``add TITLE`` stores a new unread entry and writes its id.
User Story 2: ``read ID`` marks an entry read; ``list`` writes every entry in id order.

Run as ``python readinglist.py``. The database file is the value of ``DATABASE_PATH`` when set,
otherwise ``data/app.db`` relative to the current working directory.

Exit codes: 0 success, 1 storage failure, 2 usage error (argparse), 3 rejected title,
4 no entry with the given id.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from collections.abc import Sequence

from check_environment import require_environment

EXIT_OK = 0
EXIT_STORAGE = 1
EXIT_USAGE = 2
EXIT_INVALID_TITLE = 3
EXIT_NOT_FOUND = 4

DEFAULT_DATABASE_PATH = "data/app.db"
FORBIDDEN_TITLE_CHARACTERS = ("\t", "\n", "\r")
ENTRY_ID_PATTERN = re.compile(r"[+-]?[0-9]+")
# Ids are assigned from 1 and stored as SQLite INTEGER (signed 64-bit); anything outside
# this range cannot name a stored entry.
MIN_ENTRY_ID = 1
MAX_ENTRY_ID = 2**63 - 1


def database_path() -> str:
    """Return the configured store path: ``DATABASE_PATH`` when set, else the default."""
    return os.environ.get("DATABASE_PATH") or DEFAULT_DATABASE_PATH


def normalize_title(raw: str) -> str | None:
    """Strip surrounding whitespace; return None when the title is empty or has a tab or line break."""
    title = raw.strip()
    if not title:
        return None
    if any(character in title for character in FORBIDDEN_TITLE_CHARACTERS):
        return None
    return title


def parse_entry_id(raw: str) -> int:
    """Parse a base-10 integer id (FR-003); anything else is a usage error."""
    if not ENTRY_ID_PATTERN.fullmatch(raw):
        raise argparse.ArgumentTypeError(f"entry ID must be a base-10 integer, not {raw!r}")
    return int(raw)


def _write_stdout(text: str) -> None:
    # Bytes, not text mode: output is UTF-8 with LF line endings on every platform (FR-005).
    sys.stdout.buffer.write(text.encode("utf-8"))
    sys.stdout.buffer.flush()


def _error(message: str) -> None:
    print(message, file=sys.stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="readinglist.py", description="Manage a reading list.")
    commands = parser.add_subparsers(dest="command", metavar="COMMAND", required=True)
    add = commands.add_parser("add", help="add a title as an unread entry")
    add.add_argument("title", help="book title to add")
    read = commands.add_parser("read", help="mark an entry read")
    read.add_argument("id", type=parse_entry_id, help="id of the entry to mark read")
    commands.add_parser("list", help="list every entry in id order")
    return parser


def _open_store():
    """Open the configured store, creating any missing table; None after reporting a failure."""
    # Imported after the environment check so a broken interpreter reports its own diagnostic.
    from persistence import PersistenceError, initialize_database

    try:
        return initialize_database(database_path())
    except (PersistenceError, OSError) as exc:
        _error(f"error: cannot open reading list store: {exc}")
        return None


def add_title(raw_title: str) -> int:
    """Validate and store one title; return the exit code."""
    title = normalize_title(raw_title)
    if title is None:
        _error("error: title must not be empty and must not contain a tab or line break")
        return EXIT_INVALID_TITLE

    from persistence import PersistenceError

    db = _open_store()
    if db is None:
        return EXIT_STORAGE
    try:
        entry = db.entries.create(title=title)
    except (PersistenceError, OSError) as exc:
        _error(f"error: cannot store title: {exc}")
        return EXIT_STORAGE
    finally:
        db.close()

    _write_stdout(f"{entry.id}\n")
    return EXIT_OK


def mark_read(entry_id: int) -> int:
    """Mark one entry read; return the exit code. Writes nothing to standard output."""
    if not MIN_ENTRY_ID <= entry_id <= MAX_ENTRY_ID:
        _error(f"error: no entry with id {entry_id}")
        return EXIT_NOT_FOUND

    from persistence import PersistenceError

    db = _open_store()
    if db is None:
        return EXIT_STORAGE
    try:
        entry = db.entries.mark_read(id=entry_id, status="read")
    except (PersistenceError, OSError) as exc:
        _error(f"error: cannot update entry {entry_id}: {exc}")
        return EXIT_STORAGE
    finally:
        db.close()

    if entry is None:
        _error(f"error: no entry with id {entry_id}")
        return EXIT_NOT_FOUND
    return EXIT_OK


def list_entries() -> int:
    """Write every entry as ``id<TAB>status<TAB>title`` ordered by id; return the exit code."""
    from persistence import PersistenceError

    db = _open_store()
    if db is None:
        return EXIT_STORAGE
    try:
        entries = db.entries.list()
    except (PersistenceError, OSError) as exc:
        _error(f"error: cannot read reading list: {exc}")
        return EXIT_STORAGE
    finally:
        db.close()

    _write_stdout("".join(f"{entry.id}\t{entry.status}\t{entry.title}\n" for entry in entries))
    return EXIT_OK


def main(argv: Sequence[str] | None = None) -> int:
    if not require_environment():
        return EXIT_STORAGE
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "add":
        return add_title(args.title)
    if args.command == "read":
        return mark_read(args.id)
    if args.command == "list":
        return list_entries()
    parser.error(f"unknown command {args.command!r}")  # pragma: no cover - argparse rejects these
    return EXIT_USAGE  # pragma: no cover


if __name__ == "__main__":
    sys.exit(main())

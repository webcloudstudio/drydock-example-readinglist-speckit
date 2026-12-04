"""Command line interface for a durable reading list."""

from __future__ import annotations

import os
import re
import sys
from collections.abc import Sequence

from persistence import initialize_database


def _usage() -> str:
    return "usage: readinglist.py add TITLE | read ID | list"


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(_usage(), file=sys.stderr)
        return 2
    command, *values = args
    if command == "add" and len(values) == 1:
        dsn = os.environ.get("DATABASE_URL") or os.environ.get("DATABASE_PATH") or "data/app.db"
        db = initialize_database(dsn)
        title = values[0].strip()
        if not title or "\t" in title or "\n" in title or "\r" in title:
            db.close()
            print("title must be non-empty and contain no tabs or newlines", file=sys.stderr)
            return 3
        try:
            entry = db.entries.create(title=title)
        finally:
            db.close()
        sys.stdout.buffer.write(f"{entry.id}\n".encode("ascii"))
        return 0
    if command == "list" and not values:
        dsn = os.environ.get("DATABASE_URL") or os.environ.get("DATABASE_PATH") or "data/app.db"
        db = initialize_database(dsn)
        try:
            entries = db.entries.list()
        finally:
            db.close()
        output = "".join(f"{row.id}\t{row.status}\t{row.title}\n" for row in entries)
        sys.stdout.buffer.write(output.encode("utf-8"))
        return 0
    if command == "read" and len(values) == 1:
        identifier = values[0]
        if re.fullmatch(r"[0-9]+", identifier) is None:
            print("ID must be a base-10 integer", file=sys.stderr)
            return 2
        dsn = os.environ.get("DATABASE_URL") or os.environ.get("DATABASE_PATH") or "data/app.db"
        db = initialize_database(dsn)
        try:
            entry = db.entries.update(id=int(identifier), status="read")
        finally:
            db.close()
        if entry is None:
            print(f"entry {identifier} does not exist", file=sys.stderr)
            return 4
        return 0
    print(_usage(), file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

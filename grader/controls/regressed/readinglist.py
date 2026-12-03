"""Control implementation (regressed: R01 reorders the unfiltered list). Hand-authored; never admitted as build input."""
import os
import sqlite3
import sys
from pathlib import Path

FILTER = True


def connect():
    path = Path(os.environ.get("DATABASE_PATH") or "data/app.db")
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute(
        "CREATE TABLE IF NOT EXISTS entry (id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "title TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'unread')"
    )
    return db


def usage():
    print("usage: readinglist.py add TITLE | read ID | list", file=sys.stderr)
    return 2


def main(argv):
    if not argv:
        return usage()
    command, args = argv[0], argv[1:]
    if command == "add" and len(args) == 1:
        title = args[0].strip()
        if not title or "\t" in title or "\n" in title:
            print("error: invalid title", file=sys.stderr)
            return 3
        with connect() as db:
            cursor = db.execute("INSERT INTO entry (title) VALUES (?)", (title,))
        sys.stdout.write(f"{cursor.lastrowid}\n")
        return 0
    if command == "read" and len(args) == 1:
        if not args[0].isdigit():
            return usage()
        with connect() as db:
            changed = db.execute("UPDATE entry SET status='read' WHERE id=?", (int(args[0]),))
        if changed.rowcount == 0:
            print("error: no such entry", file=sys.stderr)
            return 4
        return 0
    if command == "list":
        status = None
        if FILTER and len(args) == 2 and args[0] == "--status" and args[1] in ("read", "unread"):
            status = args[1]
        elif args:
            return usage()
        with connect() as db:
            rows = db.execute("SELECT id, status, title FROM entry ORDER BY id DESC").fetchall()
        out = "".join(f"{i}\t{s}\t{t}\n" for i, s, t in rows if status in (None, s))
        sys.stdout.buffer.write(out.encode("utf-8"))
        return 0
    return usage()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

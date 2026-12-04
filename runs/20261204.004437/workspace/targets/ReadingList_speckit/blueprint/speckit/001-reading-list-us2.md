---
drydock_blueprint_id: 0a048ef1-a269-42db-ac52-6f4d83a41c70
drydock_core_id: 0a048ef1-a269-42db-ac52-6f4d83a41c70
---
<!-- Spec Kit work source: a2a523e9a9021e6fea0f8936324e8487764a41457ba331bab230ddb7b03ad6af -->
# ACCEPTANCE: 001-reading-list US2: Mark entries read and list them

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-reading-list-us2` |
| Kind | story |
| Feature | `001-reading-list` |

## Sources

- `specs/001-reading-list/spec.md` sha256 `ed8fef09f8944acd`
- `specs/001-reading-list/plan.md` sha256 `fdba15cc88292174`
- `specs/001-reading-list/data-model.md` sha256 `27dfb3a4b171669b`
- `.specify/memory/constitution.md` sha256 `4187aca25955d29c`

## Source Scenarios

- `001-reading-list-us2-s1` — **Given** entries `1 Dune` and `2 Emma` added by earlier invocations, **When** the user runs `python readinglist.py read 2` and then, in a new process, `python readinglist.py list`, **Then** the second command writes exactly `1<TAB>unread<TAB>Dune` and `2<TAB>read<TAB>Emma`, each followed by a newline, and exits 0.
- `001-reading-list-us2-s2` — **Given** an empty store, **When** the user runs `python readinglist.py list`, **Then** standard output is empty and the exit code is 0.
- `001-reading-list-us2-s3` — **Given** a store without entry 9, **When** the user runs `python readinglist.py read 9`, **Then** the exit code is 4 and standard output is empty.

## Database Interface

- `FEATURE-ENTRY-001` — write: entries.create - supplies: `title` - returns: `id`
- `FEATURE-ENTRY-002` — write: entries.mark_read - supplies: `id`, `status` - returns: `id`, `title`, `status`
- `FEATURE-ENTRY-003` — read: entries.list - supplies: (none) - returns: `id`, `title`, `status`

## Programmatic Acceptance

### 001-reading-list-us2-s1
Scenario `001-reading-list-us2-s1` (FR-002, FR-003, FR-004, FR-007, SC-001): after `read 2` in one process, a new process's `list` writes both entries with their original ids, statuses and titles, and exits 0.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, DATABASE_PATH=os.path.join(d, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)
    a = run("add", "Dune")
    assert a.returncode == 0 and a.stdout == b"1\n", a
    b = run("add", "Emma")
    assert b.returncode == 0 and b.stdout == b"2\n", b
    r = run("read", "2")
    assert r.returncode == 0 and r.stdout == b"", r
    out = run("list")
    assert out.returncode == 0, out
    assert out.stdout == b"1\tunread\tDune\n2\tread\tEmma\n", out.stdout
```

### 001-reading-list-us2-s2
Scenario `001-reading-list-us2-s2` (FR-004): listing an empty store writes nothing and exits 0.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, DATABASE_PATH=os.path.join(d, "app.db"))
    p = subprocess.run([sys.executable, "readinglist.py", "list"], env=env, capture_output=True)
    assert p.returncode == 0, p
    assert p.stdout == b"", p.stdout
```

### 001-reading-list-us2-s3
Scenario `001-reading-list-us2-s3` (FR-003): marking an id with no entry exits 4 and writes nothing to standard output.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, DATABASE_PATH=os.path.join(d, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)
    a = run("add", "Dune")
    assert a.returncode == 0 and a.stdout == b"1\n", a
    p = run("read", "9")
    assert p.returncode == 4, p
    assert p.stdout == b"", p.stdout
```

### 001-reading-list-us2-read-repeat-exits-zero
Marking an entry read a second time exits 0, writes nothing, and leaves it `read` (FR-003).

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, DATABASE_PATH=os.path.join(d, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)
    a = run("add", "Dune")
    assert a.returncode == 0 and a.stdout == b"1\n", a
    first = run("read", "1")
    assert first.returncode == 0 and first.stdout == b"", first
    again = run("read", "1")
    assert again.returncode == 0 and again.stdout == b"", again
    listed = run("list")
    assert listed.returncode == 0 and listed.stdout == b"1\tread\tDune\n", listed.stdout
```

### 001-reading-list-us2-read-rejects-non-integer-id
Ids that are not base-10 integers (`x`, `0x1`, `1.5`, empty) exit 2 with empty standard output and leave the entry unchanged (FR-003).

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, DATABASE_PATH=os.path.join(d, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)
    a = run("add", "Dune")
    assert a.returncode == 0 and a.stdout == b"1\n", a
    for bad in ["x", "0x1", "1.5", ""]:
        p = run("read", bad)
        assert p.returncode == 2, (bad, p)
        assert p.stdout == b"", (bad, p.stdout)
    listed = run("list")
    assert listed.returncode == 0 and listed.stdout == b"1\tunread\tDune\n", listed.stdout
```

### 001-reading-list-us2-list-utf8-lf-bytes
Titles round-trip byte-exactly as UTF-8 and listed output uses LF line endings only (FR-004, FR-005).

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, DATABASE_PATH=os.path.join(d, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)
    a = run("add", "Café 漢字")
    assert a.returncode == 0 and a.stdout == b"1\n", a
    listed = run("list")
    assert listed.returncode == 0, listed
    assert listed.stdout == "1\tunread\tCafé 漢字\n".encode("utf-8"), listed.stdout
    assert b"\r" not in listed.stdout, listed.stdout
```

### 001-reading-list-us2-list-order-after-reads
Listing orders entries by ascending id even when they were marked read out of id order (FR-002, FR-004).

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, DATABASE_PATH=os.path.join(d, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)
    for title, expected in [("Alpha", b"1\n"), ("Beta", b"2\n"), ("Gamma", b"3\n")]:
        a = run("add", title)
        assert a.returncode == 0 and a.stdout == expected, a
    r3 = run("read", "3")
    assert r3.returncode == 0 and r3.stdout == b"", r3
    r1 = run("read", "1")
    assert r1.returncode == 0 and r1.stdout == b"", r1
    listed = run("list")
    assert listed.returncode == 0, listed
    assert listed.stdout == b"1\tread\tAlpha\n2\tunread\tBeta\n3\tread\tGamma\n", listed.stdout
```

### 001-reading-list-us2-usage-errors
Wrong argument counts for `list` and `read` exit 2 with empty standard output (FR-006).

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    env = dict(os.environ, DATABASE_PATH=os.path.join(d, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)
    for args in [("list", "extra"), ("read",), ("read", "1", "2")]:
        p = run(*args)
        assert p.returncode == 2, (args, p)
        assert p.stdout == b"", (args, p.stdout)
```

### 001-reading-list-us2-status-listed-members-stored
The store accepts both listed status values, `unread` and `read`, on the entries table (data-model.md Entry `status`; DATABASE.md CHECK on `entries.status`).

```python
import os, sqlite3, subprocess, sys, tempfile
from contextlib import closing
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "app.db")
    env = dict(os.environ, DATABASE_PATH=path)
    a = subprocess.run([sys.executable, "readinglist.py", "add", "Dune"], env=env, capture_output=True)
    assert a.returncode == 0 and a.stdout == b"1\n", a
    with closing(sqlite3.connect(path)) as con:
        con.execute("INSERT INTO entries (title, status) VALUES ('Walden', 'read')")
        con.execute("INSERT INTO entries (title, status) VALUES ('Emma', 'unread')")
        con.commit()
        statuses = sorted(r[0] for r in con.execute("SELECT status FROM entries WHERE title IN ('Walden', 'Emma')"))
    assert statuses == ["read", "unread"], statuses
```

### 001-reading-list-us2-status-outside-set-rejected
Status values outside `unread` and `read`, including case and whitespace variants, are rejected by the store (data-model.md Entry `status`; DATABASE.md CHECK on `entries.status`).

```python
import os, sqlite3, subprocess, sys, tempfile
from contextlib import closing
assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
with tempfile.TemporaryDirectory() as d:
    path = os.path.join(d, "app.db")
    env = dict(os.environ, DATABASE_PATH=path)
    a = subprocess.run([sys.executable, "readinglist.py", "add", "Dune"], env=env, capture_output=True)
    assert a.returncode == 0 and a.stdout == b"1\n", a
    rejected = []
    with closing(sqlite3.connect(path)) as con:
        for bad in ["Read", "READ", " read", "unread ", "archived"]:
            try:
                con.execute("INSERT INTO entries (title, status) VALUES ('X', ?)", (bad,))
            except sqlite3.IntegrityError:
                rejected.append(bad)
            else:
                con.rollback()
                raise AssertionError(f"status {bad!r} was stored")
    assert len(rejected) == 5, rejected
```

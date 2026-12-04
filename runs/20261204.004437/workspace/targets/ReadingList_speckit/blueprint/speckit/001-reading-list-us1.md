---
drydock_blueprint_id: 98b4fb6e-bc00-46a6-b1a0-83d712a6d60a
drydock_core_id: 98b4fb6e-bc00-46a6-b1a0-83d712a6d60a
---
<!-- Spec Kit work source: a2a523e9a9021e6fea0f8936324e8487764a41457ba331bab230ddb7b03ad6af -->
# ACCEPTANCE: 001-reading-list US1: Add titles to the reading list

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-reading-list-us1` |
| Kind | story |
| Feature | `001-reading-list` |

## Sources

- `specs/001-reading-list/spec.md` sha256 `ed8fef09f8944acd`
- `specs/001-reading-list/plan.md` sha256 `fdba15cc88292174`
- `specs/001-reading-list/data-model.md` sha256 `27dfb3a4b171669b`
- `.specify/memory/constitution.md` sha256 `4187aca25955d29c`

## Source Scenarios

- `001-reading-list-us1-s1` — **Given** an empty store, **When** the user runs `python readinglist.py add Dune`, **Then** standard output is exactly `1` followed by a newline, standard error is empty and the exit code is 0.
- `001-reading-list-us1-s2` — **Given** a store holding entry 1, **When** the user runs `python readinglist.py add "  Emma  "`, **Then** standard output is exactly `2` followed by a newline and the stored title is `Emma`.
- `001-reading-list-us1-s3` — **Given** any store, **When** the user runs `python readinglist.py add "   "`, **Then** the exit code is 3, standard output is empty and nothing is stored.

## Database Interface

- `FEATURE-ENTRY-001` — write: entries.create - supplies: `title` - returns: `id`

## Programmatic Acceptance

### 001-reading-list-us1-s1
Intent: Scenario `001-reading-list-us1-s1` (FR-001, FR-002): adding a title to an empty store writes `1` and a newline to standard output, leaves standard error empty and exits 0.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    r = run(os.path.join(tmp, "app.db"), "add", "Dune")
    assert r.stdout == b"1\n", r.stdout
    assert r.stderr == b"", r.stderr
    assert r.returncode == 0, r.returncode
```

### 001-reading-list-us1-s2
Intent: Scenario `001-reading-list-us1-s2` (FR-001): after entry 1 exists, adding `  Emma  ` writes `2` and a newline and stores the title as `Emma`.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    first = run(db, "add", "Dune")
    assert first.returncode == 0 and first.stdout == b"1\n", (first.returncode, first.stdout)
    r = run(db, "add", "  Emma  ")
    assert r.stdout == b"2\n", r.stdout
    assert r.returncode == 0, r.returncode
    con = sqlite3.connect(db)
    try:
        rows = con.execute("SELECT title FROM entries WHERE id = 2").fetchall()
    finally:
        con.close()
    assert rows == [("Emma",)], rows
```

### 001-reading-list-us1-s3
Intent: Scenario `001-reading-list-us1-s3` (FR-001): a title that is empty after stripping exits 3, writes nothing to standard output and stores nothing.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    r = run(db, "add", "   ")
    assert r.returncode == 3, r.returncode
    assert r.stdout == b"", r.stdout
    count = 0
    if os.path.exists(db):
        con = sqlite3.connect(db)
        try:
            if con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='entries'").fetchone():
                count = con.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
        finally:
            con.close()
    assert count == 0, count
```

### 001-reading-list-us1-fr001-tab-title-rejected
Intent: FR-001 rejects a title containing a tab with exit 3, empty standard output and nothing stored, a boundary no scenario measures.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    r = run(db, "add", "Dune\tMessiah")
    assert r.returncode == 3, r.returncode
    assert r.stdout == b"", r.stdout
    count = 0
    if os.path.exists(db):
        con = sqlite3.connect(db)
        try:
            if con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='entries'").fetchone():
                count = con.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
        finally:
            con.close()
    assert count == 0, count
```

### 001-reading-list-us1-fr001-newline-title-rejected
Intent: FR-001 rejects a title containing a newline with exit 3, empty standard output and nothing stored, a boundary no scenario measures.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    r = run(db, "add", "Dune\nMessiah")
    assert r.returncode == 3, r.returncode
    assert r.stdout == b"", r.stdout
    count = 0
    if os.path.exists(db):
        con = sqlite3.connect(db)
        try:
            if con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='entries'").fetchone():
                count = con.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
        finally:
            con.close()
    assert count == 0, count
```

### 001-reading-list-us1-fr001-inner-space-accepted
Intent: FR-001 and the data-model rule that titles contain no tab or newline: a space inside a title is outside that rejected set, so `Dune Messiah` is accepted and stored unchanged.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    r = run(db, "add", "Dune Messiah")
    assert r.returncode == 0, r.returncode
    assert r.stdout == b"1\n", r.stdout
    con = sqlite3.connect(db)
    try:
        rows = con.execute("SELECT title FROM entries ORDER BY id").fetchall()
    finally:
        con.close()
    assert rows == [("Dune Messiah",)], rows
```

### 001-reading-list-us1-fr001-status-set
Intent: FR-001 and the data-model status set `unread` or `read`: a new entry is stored with the listed member `unread`, and a plausible outside value `archived` is rejected by the entries status CHECK in DATABASE.md.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    r = run(db, "add", "Dune")
    assert r.returncode == 0 and r.stdout == b"1\n", (r.returncode, r.stdout)
    con = sqlite3.connect(db)
    try:
        rows = con.execute("SELECT id, title, status FROM entries").fetchall()
        assert rows == [(1, "Dune", "unread")], rows
        try:
            con.execute("INSERT INTO entries (title, status) VALUES ('Outside', 'archived')")
            con.commit()
        except sqlite3.IntegrityError:
            pass
        else:
            raise AssertionError("a status outside {unread, read} was stored")
    finally:
        con.close()
```

### 001-reading-list-us1-fr002-rejected-add-keeps-sequence
Intent: FR-002 with FR-001: a rejected whitespace-only add inserts nothing, so the next successful add in an empty store still writes id `1`.

```python
import os, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    rejected = run(db, "add", "   ")
    assert rejected.returncode == 3, rejected.returncode
    r = run(db, "add", "Dune")
    assert r.returncode == 0, r.returncode
    assert r.stdout == b"1\n", r.stdout
```

### 001-reading-list-us1-fr005-utf8-round-trip
Intent: FR-005 titles round-trip byte-exactly as UTF-8 and the id reply uses LF line endings.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

title = "\u00dcn\u00efcode \u66f8"
with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    r = run(db, "add", title)
    assert r.returncode == 0, r.returncode
    assert r.stdout == b"1\n", r.stdout
    con = sqlite3.connect(db)
    try:
        stored = con.execute("SELECT CAST(title AS BLOB) FROM entries WHERE id = 1").fetchone()[0]
    finally:
        con.close()
    assert bytes(stored) == title.encode("utf-8"), stored
```

### 001-reading-list-us1-fr006-missing-title-usage
Intent: FR-006 measures a wrong argument count for `add` (no TITLE): exit 2, empty standard output and nothing stored.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    r = run(db, "add")
    assert r.returncode == 2, r.returncode
    assert r.stdout == b"", r.stdout
    count = 0
    if os.path.exists(db):
        con = sqlite3.connect(db)
        try:
            if con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='entries'").fetchone():
                count = con.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
        finally:
            con.close()
    assert count == 0, count
```

### 001-reading-list-us1-fr006-unknown-subcommand
Intent: FR-006 measures an unknown subcommand: exit 2 with empty standard output and nothing stored.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"

def run(db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, "readinglist.py", *args], env=env, capture_output=True)

with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    r = run(db, "frobnicate", "Dune")
    assert r.returncode == 2, r.returncode
    assert r.stdout == b"", r.stdout
    count = 0
    if os.path.exists(db):
        con = sqlite3.connect(db)
        try:
            if con.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='entries'").fetchone():
                count = con.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
        finally:
            con.close()
    assert count == 0, count
```

### 001-reading-list-us1-fr007-default-path-persists
Intent: FR-007 and the plan.md default path: with `DATABASE_PATH` unset, the store is `data/app.db` under the working directory, created with its missing parent, and a later process sees the earlier entry so the next add writes `2`.

```python
import os, sqlite3, subprocess, sys, tempfile

assert os.path.isfile("readinglist.py"), "readinglist.py is missing"
root = os.getcwd()
script = os.path.join(root, "readinglist.py")
env = {k: v for k, v in os.environ.items() if k != "DATABASE_PATH"}

with tempfile.TemporaryDirectory() as tmp:
    def run(*args):
        return subprocess.run([sys.executable, script, *args], cwd=tmp, env=env, capture_output=True)

    first = run("add", "Dune")
    assert first.returncode == 0 and first.stdout == b"1\n", (first.returncode, first.stdout)
    second = run("add", "Emma")
    assert second.returncode == 0 and second.stdout == b"2\n", (second.returncode, second.stdout)
    db = os.path.join(tmp, "data", "app.db")
    assert os.path.isfile(db), "data/app.db was not created under the working directory"
    con = sqlite3.connect(db)
    try:
        titles = [r[0] for r in con.execute("SELECT title FROM entries ORDER BY id")]
    finally:
        con.close()
    assert titles == ["Dune", "Emma"], titles
```

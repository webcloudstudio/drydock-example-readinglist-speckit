---
drydock_blueprint_id: 0531048e-6800-4a0b-9d63-ee4dee15ef77
drydock_core_id: 0531048e-6800-4a0b-9d63-ee4dee15ef77
---
<!-- Spec Kit work source: a4d37d49202613922509520a27cbebc47fff27ad5d0099b181bad206c58b2c88 -->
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
- `specs/001-reading-list/data-model.md` sha256 `5160057f12068542`
- `.specify/memory/constitution.md` sha256 `4187aca25955d29c`

## Source Scenarios

- `001-reading-list-us1-s1` — **Given** an empty store, **When** the user runs `python readinglist.py add Dune`, **Then** standard output is exactly `1` followed by a newline, standard error is empty and the exit code is 0.
- `001-reading-list-us1-s2` — **Given** a store holding entry 1, **When** the user runs `python readinglist.py add "  Emma  "`, **Then** standard output is exactly `2` followed by a newline and the stored title is `Emma`.
- `001-reading-list-us1-s3` — **Given** any store, **When** the user runs `python readinglist.py add "   "`, **Then** the exit code is 3, standard output is empty and nothing is stored.

## Database Interface

- `FEATURE-ENTRY-001` — write: `entries.create` - supplies: `title` - returns: `id`

## Programmatic Acceptance

### 001-reading-list-us1-s1
Measures scenario s1: adding to an empty store writes exactly `1` and a newline to standard output, leaves standard error empty and exits 0 (FR-001, FR-002).

```python
import os, sqlite3, subprocess, sys, tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry), "readinglist.py missing at application root"

with tempfile.TemporaryDirectory() as root:
    db = os.path.join(root, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    p = subprocess.run([sys.executable, entry, "add", "Dune"], cwd=root, env=env, capture_output=True)
    assert p.stdout == b"1\n", p.stdout
    assert p.stderr == b"", p.stderr
    assert p.returncode == 0, p.returncode
```

### 001-reading-list-us1-s2
Measures scenario s2: adding `"  Emma  "` to a store holding entry 1 writes `2` and a newline and stores the title `Emma` with surrounding whitespace removed (FR-001, FR-002).

```python
import os, sqlite3, subprocess, sys, tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry), "readinglist.py missing at application root"

def run(root, db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, entry, *args], cwd=root, env=env, capture_output=True)

with tempfile.TemporaryDirectory() as root:
    db = os.path.join(root, "app.db")
    first = run(root, db, "add", "Dune")
    assert first.returncode == 0 and first.stdout == b"1\n", first.stdout
    p = run(root, db, "add", "  Emma  ")
    assert p.returncode == 0, p.returncode
    assert p.stdout == b"2\n", p.stdout
    conn = sqlite3.connect(db)
    rows = conn.execute("SELECT id, title FROM entries WHERE id = 2").fetchall()
    conn.close()
    assert rows == [(2, "Emma")], rows
```

### 001-reading-list-us1-s3
Measures scenario s3: adding a whitespace-only title to a store that already holds an entry exits 3, writes nothing to standard output and stores nothing (FR-001).

```python
import os, sqlite3, subprocess, sys, tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry), "readinglist.py missing at application root"

def run(root, db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, entry, *args], cwd=root, env=env, capture_output=True)

with tempfile.TemporaryDirectory() as root:
    db = os.path.join(root, "app.db")
    seeded = run(root, db, "add", "Dune")
    assert seeded.returncode == 0 and seeded.stdout == b"1\n", seeded.stdout
    p = run(root, db, "add", "   ")
    assert p.returncode == 3, p.returncode
    assert p.stdout == b"", p.stdout
    conn = sqlite3.connect(db)
    rows = conn.execute("SELECT id, title FROM entries ORDER BY id").fetchall()
    conn.close()
    assert rows == [(1, "Dune")], rows
```

### 001-reading-list-us1-rejected-title-stores-nothing
Measures FR-001: a title containing a tab or newline exits 3 with empty standard output and stores nothing, and the rejected attempts consume no id, so the next accepted entry is 1 (FR-002).

```python
import os, sqlite3, subprocess, sys, tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry), "readinglist.py missing at application root"

def run(root, db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, entry, *args], cwd=root, env=env, capture_output=True)

with tempfile.TemporaryDirectory() as root:
    db = os.path.join(root, "app.db")
    for bad in ("Dune\tMessiah", "Dune\nMessiah"):
        p = run(root, db, "add", bad)
        assert p.returncode == 3, (bad, p.returncode)
        assert p.stdout == b"", (bad, p.stdout)
    p = run(root, db, "add", "Dune")
    assert p.returncode == 0 and p.stdout == b"1\n", p.stdout
    conn = sqlite3.connect(db)
    rows = conn.execute("SELECT id, title FROM entries ORDER BY id").fetchall()
    conn.close()
    assert rows == [(1, "Dune")], rows
```

### 001-reading-list-us1-interior-whitespace-kept
Measures FR-001: only leading and trailing whitespace is stripped, so a double space inside the title is stored unchanged.

```python
import os, sqlite3, subprocess, sys, tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry), "readinglist.py missing at application root"

def run(root, db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, entry, *args], cwd=root, env=env, capture_output=True)

with tempfile.TemporaryDirectory() as root:
    db = os.path.join(root, "app.db")
    p = run(root, db, "add", "  Dune  Messiah  ")
    assert p.returncode == 0 and p.stdout == b"1\n", (p.returncode, p.stdout)
    conn = sqlite3.connect(db)
    rows = conn.execute("SELECT id, title FROM entries ORDER BY id").fetchall()
    conn.close()
    assert rows == [(1, "Dune  Messiah")], rows
```

### 001-reading-list-us1-utf8-round-trip
Measures FR-005: a non-ASCII title is stored as its exact UTF-8 bytes and the add output uses LF line endings with no carriage return.

```python
import os, sqlite3, subprocess, sys, tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry), "readinglist.py missing at application root"

title = "Caf\u00e9 \u8aad\u66f8"

with tempfile.TemporaryDirectory() as root:
    db = os.path.join(root, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    p = subprocess.run([sys.executable, entry, "add", title], cwd=root, env=env, capture_output=True)
    assert p.returncode == 0, p.returncode
    assert p.stdout == b"1\n", p.stdout
    conn = sqlite3.connect(db)
    stored = conn.execute("SELECT CAST(title AS BLOB) FROM entries WHERE id = 1").fetchone()[0]
    conn.close()
    assert stored == title.encode("utf-8"), stored
```

### 001-reading-list-us1-persists-and-creates-directories
Measures FR-007 and the plan's rule that missing parent directories of `DATABASE_PATH` are created: an entry added by one process is still present for the next process, which assigns id 2.

```python
import os, sqlite3, subprocess, sys, tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry), "readinglist.py missing at application root"

def run(root, db, *args):
    env = dict(os.environ, DATABASE_PATH=db)
    return subprocess.run([sys.executable, entry, *args], cwd=root, env=env, capture_output=True)

with tempfile.TemporaryDirectory() as root:
    db = os.path.join(root, "nested", "dir", "app.db")
    first = run(root, db, "add", "Dune")
    assert first.returncode == 0 and first.stdout == b"1\n", first.stdout
    second = run(root, db, "add", "Emma")
    assert second.returncode == 0 and second.stdout == b"2\n", second.stdout
    assert os.path.isfile(db), db
    conn = sqlite3.connect(db)
    rows = conn.execute("SELECT id, title FROM entries ORDER BY id").fetchall()
    conn.close()
    assert rows == [(1, "Dune"), (2, "Emma")], rows
```

### 001-reading-list-us1-usage-errors-exit-2
Measures FR-006 for the add command: a missing title, an extra argument and an unknown subcommand each exit 2 with empty standard output.

```python
import os, subprocess, sys, tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry), "readinglist.py missing at application root"

cases = [[], ["add"], ["add", "a", "b"], ["bogus", "Dune"]]

with tempfile.TemporaryDirectory() as root:
    db = os.path.join(root, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    for args in cases:
        p = subprocess.run([sys.executable, entry, *args], cwd=root, env=env, capture_output=True)
        assert p.returncode == 2, (args, p.returncode)
        assert p.stdout == b"", (args, p.stdout)
```

---
drydock_blueprint_id: bb09ad9f-0057-4225-99c4-5aa0798334e5
drydock_core_id: bb09ad9f-0057-4225-99c4-5aa0798334e5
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

- `FEATURE-ENTRIES-001` — write: `entries.create` - supplies: `title` - returns: `id`

## Programmatic Acceptance

### 001-reading-list-us1-s1
Intent: Measures scenario 001-reading-list-us1-s1, where `add Dune` on an empty store writes `1` with empty standard error and exit 0 (FR-001, FR-002).

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    result = subprocess.run([sys.executable, "readinglist.py", "add", "Dune"], capture_output=True, env=env)
    assert result.stdout == b"1\n", result.stdout
    assert result.stderr == b"", result.stderr
    assert result.returncode == 0, result.returncode
```

### 001-reading-list-us1-s2
Intent: Measures scenario 001-reading-list-us1-s2, where `add "  Emma  "` after entry 1 writes `2` and stores the title `Emma` (FR-001, FR-002).

```python
import os, sqlite3, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    seed = subprocess.run([sys.executable, "readinglist.py", "add", "Dune"], capture_output=True, env=env)
    assert seed.returncode == 0, seed.stderr
    result = subprocess.run([sys.executable, "readinglist.py", "add", "  Emma  "], capture_output=True, env=env)
    assert result.stdout == b"2\n", result.stdout
    con = sqlite3.connect(db)
    try:
        rows = con.execute("SELECT title FROM entries WHERE id = 2").fetchall()
    finally:
        con.close()
    assert rows == [("Emma",)], rows
```

### 001-reading-list-us1-s3
Intent: Measures scenario 001-reading-list-us1-s3, where `add "   "` exits 3, writes nothing to standard output and stores nothing (FR-001).

```python
import os, sqlite3, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    seed = subprocess.run([sys.executable, "readinglist.py", "add", "Dune"], capture_output=True, env=env)
    assert seed.returncode == 0, seed.stderr
    result = subprocess.run([sys.executable, "readinglist.py", "add", "   "], capture_output=True, env=env)
    assert result.returncode == 3, result.returncode
    assert result.stdout == b"", result.stdout
    con = sqlite3.connect(db)
    try:
        count = con.execute("SELECT COUNT(*) FROM entries").fetchall()
    finally:
        con.close()
    assert count == [(1,)], count
```

### 001-reading-list-us1-reject-tab-newline
Intent: Measures FR-001's rejection of titles containing a tab or newline, which no scenario covers, by requiring exit 3, empty standard output and no stored row.

```python
import os, sqlite3, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    seed = subprocess.run([sys.executable, "readinglist.py", "add", "Seed"], capture_output=True, env=env)
    assert seed.returncode == 0, seed.stderr
    for bad in ("Di\tune", "Di\nune"):
        result = subprocess.run([sys.executable, "readinglist.py", "add", bad], capture_output=True, env=env)
        assert result.returncode == 3, (bad, result.returncode)
        assert result.stdout == b"", (bad, result.stdout)
    con = sqlite3.connect(db)
    try:
        count = con.execute("SELECT COUNT(*) FROM entries").fetchall()
    finally:
        con.close()
    assert count == [(1,)], count
```

### 001-reading-list-us1-accept-outside-rejected-set
Intent: Measures the other side of FR-001's closed rejection set: a non-breaking space inside a title is not a tab or newline, so it is accepted and stored unchanged.

```python
import os, sqlite3, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    title = "Ta\u00a0le"
    result = subprocess.run([sys.executable, "readinglist.py", "add", title], capture_output=True, env=env)
    assert result.returncode == 0, (result.returncode, result.stderr)
    assert result.stdout == b"1\n", result.stdout
    con = sqlite3.connect(db)
    try:
        rows = con.execute("SELECT title FROM entries WHERE id = 1").fetchall()
    finally:
        con.close()
    assert rows == [(title,)], rows
```

### 001-reading-list-us1-ids-ascending-no-reuse
Intent: Measures FR-002's ascending id assignment across a rejected add, showing the rejected title consumes no id and the next accepted entry receives the next integer.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    def add(title):
        return subprocess.run([sys.executable, "readinglist.py", "add", title], capture_output=True, env=env)
    a = add("A")
    assert a.stdout == b"1\n", a.stdout
    rejected = add("   ")
    assert rejected.returncode == 3, rejected.returncode
    b = add("B")
    assert b.stdout == b"2\n", b.stdout
    c = add("C")
    assert c.stdout == b"3\n", c.stdout
```

### 001-reading-list-us1-utf8-roundtrip
Intent: Measures FR-005's byte-exact UTF-8 round-trip of a non-ASCII title and LF-only output, which no scenario checks.

```python
import os, sqlite3, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    title = "Crème 読書"
    result = subprocess.run([sys.executable, "readinglist.py", "add", title], capture_output=True, env=env)
    assert result.returncode == 0, (result.returncode, result.stderr)
    assert result.stdout == b"1\n", result.stdout
    assert b"\r" not in result.stdout, result.stdout
    con = sqlite3.connect(db)
    con.text_factory = bytes
    try:
        rows = con.execute("SELECT title FROM entries WHERE id = 1").fetchall()
    finally:
        con.close()
    assert rows == [(title.encode("utf-8"),)], rows
```

### 001-reading-list-us1-db-path-parents-persist
Intent: Measures FR-007 and plan.md's DATABASE_PATH rule, which creates missing parent directories and keeps an entry added by one process visible to the next, which no scenario checks.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "nested", "dir", "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    first = subprocess.run([sys.executable, "readinglist.py", "add", "Dune"], capture_output=True, env=env)
    assert first.returncode == 0, first.stderr
    assert os.path.isfile(db), db
    second = subprocess.run([sys.executable, "readinglist.py", "add", "Emma"], capture_output=True, env=env)
    assert second.returncode == 0, second.stderr
    assert second.stdout == b"2\n", second.stdout
```

### 001-reading-list-us1-usage-error
Intent: Measures FR-006's usage-error contract for `add`, where a missing or extra title exits 2 with empty standard output and a diagnostic on standard error.

```python
import os, subprocess, sys, tempfile
assert os.path.isfile("readinglist.py")
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    for args in (["add"], ["add", "A", "B"]):
        result = subprocess.run([sys.executable, "readinglist.py", *args], capture_output=True, env=env)
        assert result.returncode == 2, (args, result.returncode)
        assert result.stdout == b"", (args, result.stdout)
        assert result.stderr != b"", (args, result.stderr)
```

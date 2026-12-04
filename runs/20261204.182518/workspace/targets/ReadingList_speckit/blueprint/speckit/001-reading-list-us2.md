---
drydock_blueprint_id: 83128ff5-e424-451f-aca0-87944283a083
drydock_core_id: 83128ff5-e424-451f-aca0-87944283a083
---
<!-- Spec Kit work source: a4d37d49202613922509520a27cbebc47fff27ad5d0099b181bad206c58b2c88 -->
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
- `specs/001-reading-list/data-model.md` sha256 `5160057f12068542`
- `.specify/memory/constitution.md` sha256 `4187aca25955d29c`

## Source Scenarios

- `001-reading-list-us2-s1` — **Given** entries `1 Dune` and `2 Emma` added by earlier invocations, **When** the user runs `python readinglist.py read 2` and then, in a new process, `python readinglist.py list`, **Then** the second command writes exactly `1<TAB>unread<TAB>Dune` and `2<TAB>read<TAB>Emma`, each followed by a newline, and exits 0.
- `001-reading-list-us2-s2` — **Given** an empty store, **When** the user runs `python readinglist.py list`, **Then** standard output is empty and the exit code is 0.
- `001-reading-list-us2-s3` — **Given** a store without entry 9, **When** the user runs `python readinglist.py read 9`, **Then** the exit code is 4 and standard output is empty.

## Database Interface
- `FEATURE-ENTRIES-002` — write: `entries.update` - supplies: `id`, `status` - returns: `id`, `title`, `status`
- `FEATURE-ENTRIES-003` — read: `entries.list` - supplies: none - returns: `id`, `title`, `status`

## Programmatic Acceptance

### 001-reading-list-us2-s1
Intent: Scenario 001-reading-list-us2-s1 (US2 AS1, FR-004, SC-001): after `read 2`, a new `list` process writes exactly the two expected lines and exits 0.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True)
    assert run("add", "Dune").returncode == 0
    assert run("add", "Emma").returncode == 0
    assert run("read", "2").returncode == 0
    out = run("list")
    assert out.returncode == 0, out.stderr
    assert out.stdout == b"1\tunread\tDune\n2\tread\tEmma\n", out.stdout
```

### 001-reading-list-us2-s2
Intent: Scenario 001-reading-list-us2-s2 (FR-004): `list` on an empty store writes nothing to standard output and exits 0.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    r = subprocess.run([sys.executable, entry, "list"], cwd=tmp, env=env, capture_output=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout == b"", r.stdout
```

### 001-reading-list-us2-s3
Intent: Scenario 001-reading-list-us2-s3 (FR-003): `read 9` on a store that holds only entry 1 exits 4 with empty standard output.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True)
    assert run("add", "Dune").returncode == 0
    r = run("read", "9")
    assert r.returncode == 4, r.returncode
    assert r.stdout == b"", r.stdout
```

### 001-reading-list-us2-reread-read-entry
Intent: FR-003 requires that marking an already-read entry again exits 0, writes nothing, and leaves the status `read`.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True)
    assert run("add", "Dune").returncode == 0
    first = run("read", "1")
    second = run("read", "1")
    assert first.returncode == 0 and second.returncode == 0, (first.returncode, second.returncode)
    assert first.stdout == b"" and second.stdout == b"", (first.stdout, second.stdout)
    out = run("list")
    assert out.returncode == 0, out.stderr
    assert out.stdout == b"1\tread\tDune\n", out.stdout
```

### 001-reading-list-us2-read-non-integer-id
Intent: FR-003 requires an ID that is not a base-10 integer to exit 2 with empty standard output, while a valid integer ID on the same store still exits 0.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True)
    assert run("add", "Dune").returncode == 0
    assert run("read", "1").returncode == 0
    for bad in ["abc", "1.5", "0x1"]:
        r = run("read", bad)
        assert r.returncode == 2, (bad, r.returncode)
        assert r.stdout == b"", (bad, r.stdout)
```

### 001-reading-list-us2-usage-errors
Intent: FR-006 requires a missing or unknown subcommand, or a wrong argument count for `read` or `list`, to exit 2 with empty standard output, while a correct `list` on the same store exits 0.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True)
    assert run("add", "Dune").returncode == 0
    assert run("list").returncode == 0
    for args in [(), ("bogus",), ("read",), ("read", "1", "2"), ("list", "extra")]:
        r = run(*args)
        assert r.returncode == 2, (args, r.returncode)
        assert r.stdout == b"", (args, r.stdout)
```

### 001-reading-list-us2-utf8-titles-round-trip
Intent: FR-005 requires a non-ASCII title to appear in `list` output byte-exactly as UTF-8 with LF line endings after the entry is marked read.

```python
import os, subprocess, sys, tempfile
entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    def run(*args):
        return subprocess.run([sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True)
    assert run("add", "Café 漢字").returncode == 0
    assert run("read", "1").returncode == 0
    out = run("list")
    assert out.returncode == 0, out.stderr
    assert out.stdout == "1\tread\tCafé 漢字\n".encode("utf-8"), out.stdout
```

### 001-reading-list-us2-read-persisted-to-sqlite
Intent: FR-007 and SC-001 require the status written by `read` to be stored in the SQLite file at DATABASE_PATH, verified by reading that file directly.

```python
import os, sqlite3, subprocess, sys, tempfile
entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)
with tempfile.TemporaryDirectory() as tmp:
    db = os.path.join(tmp, "app.db")
    env = dict(os.environ, DATABASE_PATH=db)
    def run(*args):
        return subprocess.run([sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True)
    assert run("add", "Dune").returncode == 0
    assert run("read", "1").returncode == 0
    assert os.path.isfile(db)
    con = sqlite3.connect(db)
    rows = con.execute("SELECT id, title, status FROM entries ORDER BY id").fetchall()
    con.close()
    assert rows == [(1, "Dune", "read")], rows
```

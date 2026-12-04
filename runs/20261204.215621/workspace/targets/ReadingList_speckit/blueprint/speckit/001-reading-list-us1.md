---
drydock_blueprint_id: 389a4a7d-cb70-45c3-a35b-4a5ef740f354
drydock_core_id: 389a4a7d-cb70-45c3-a35b-4a5ef740f354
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

- `FEATURE-READING-001` — write: `entries.create` - supplies: `title` - returns: `id`, `title`, `status`
- `FEATURE-READING-003` — read: `entries.list` - supplies: none - returns: `id`, `title`, `status`

## Programmatic Acceptance

### 001-reading-list-us1-s1
<Intent: Measures scenario `001-reading-list-us1-s1`: adding a title to an empty store prints its new id, with no diagnostics and exit code 0.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(tmp, "app.db")
    result = subprocess.run(
        [sys.executable, entry, "add", "Dune"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert result.stdout == b"1\n"
    assert result.stderr == b""
    assert result.returncode == 0
```

### 001-reading-list-us1-s2
<Intent: Measures scenario `001-reading-list-us1-s2`: leading and trailing spaces are stripped, the next id is returned, and the stored title is `Emma`.>

```python
import os
import subprocess
import sys
import tempfile
import sqlite3

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(tmp, "app.db")
    first = subprocess.run(
        [sys.executable, entry, "add", "Dune"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert first.returncode == 0

    result = subprocess.run(
        [sys.executable, entry, "add", "  Emma  "],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert result.stdout == b"2\n"
    assert result.returncode == 0

    with sqlite3.connect(env["DATABASE_PATH"]) as db:
        row = db.execute("SELECT title FROM entries WHERE id = 2").fetchone()
    assert row == ("Emma",)
```

### 001-reading-list-us1-s3
<Intent: Measures scenario `001-reading-list-us1-s3` and `FR-001`: an all-space title exits 3, prints nothing, and inserts no entry.>

```python
import os
import subprocess
import sys
import tempfile
import sqlite3

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(tmp, "app.db")
    result = subprocess.run(
        [sys.executable, entry, "add", "   "],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert result.returncode == 3
    assert result.stdout == b""
    with sqlite3.connect(env["DATABASE_PATH"]) as db:
        count = db.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
    assert count == 0
```

### 001-reading-list-us1-fr001-control-characters
<Intent: Measures `FR-001`: a title containing a tab or newline is rejected with exit 3, empty standard output, and no stored entry.>

```python
import os
import subprocess
import sys
import tempfile
import sqlite3

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(tmp, "app.db")
    for title in ("A\tB", "A\nB"):
        result = subprocess.run(
            [sys.executable, entry, "add", title],
            cwd=tmp,
            env=env,
            capture_output=True,
        )
        assert result.returncode == 3
        assert result.stdout == b""
    with sqlite3.connect(env["DATABASE_PATH"]) as db:
        count = db.execute("SELECT COUNT(*) FROM entries").fetchone()[0]
    assert count == 0
```

### 001-reading-list-us1-fr002-id-sequence
<Intent: Measures `FR-002`: ids ascend in insertion order and are not reused after an entry is removed from storage.>

```python
import os
import subprocess
import sys
import tempfile
import sqlite3

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(tmp, "app.db")
    for title, expected in (("One", b"1\n"), ("Two", b"2\n")):
        result = subprocess.run(
            [sys.executable, entry, "add", title],
            cwd=tmp,
            env=env,
            capture_output=True,
        )
        assert result.returncode == 0
        assert result.stdout == expected

    with sqlite3.connect(env["DATABASE_PATH"]) as db:
        db.execute("DELETE FROM entries WHERE id = 2")
        db.commit()

    result = subprocess.run(
        [sys.executable, entry, "add", "Three"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert result.returncode == 0
    assert result.stdout == b"3\n"
```

### 001-reading-list-us1-fr005-utf8
<Intent: Measures `FR-005`: titles round-trip byte-exactly as UTF-8 and output lines use LF endings.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(tmp, "app.db")
    title = "Café — 東京"
    added = subprocess.run(
        [sys.executable, entry, "add", title],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert added.returncode == 0
    assert added.stdout == b"1\n"

    listed = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert listed.returncode == 0
    assert listed.stdout == ("1\tunread\t" + title + "\n").encode("utf-8")
    assert b"\r\n" not in listed.stdout
```

### 001-reading-list-us1-fr006-cli-errors
<Intent: Measures `FR-006`: a missing or unknown subcommand and an incorrect argument count exit 2 with empty standard output and diagnostics on standard error.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(tmp, "app.db")
    for args in ([], ["unknown"], ["add"], ["add", "One", "Two"]):
        result = subprocess.run(
            [sys.executable, entry, *args],
            cwd=tmp,
            env=env,
            capture_output=True,
        )
        assert result.returncode == 2
        assert result.stdout == b""
        assert result.stderr
```

### 001-reading-list-us1-fr007-persistence
<Intent: Measures `FR-007` and `SC-001`: entries persist between invocations with their original id, status, and title.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(tmp, "app.db")
    added = subprocess.run(
        [sys.executable, entry, "add", "Dune"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert added.returncode == 0
    assert added.stdout == b"1\n"

    listed = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert listed.returncode == 0
    assert listed.stdout == b"1\tunread\tDune\n"
```

---
drydock_blueprint_id: afcb4dac-1607-4e67-8ee3-2008b34f9d2c
drydock_core_id: afcb4dac-1607-4e67-8ee3-2008b34f9d2c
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

## Programmatic Acceptance

### 001-reading-list-us2-s1
<Intent: Measures scenario `001-reading-list-us2-s1` and `SC-001` by confirming a read status and original entry data persist across separate invocations.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(root, "app.db")
    for args in (["add", "Dune"], ["add", "Emma"]):
        result = subprocess.run([sys.executable, entry, *args], env=env, capture_output=True)
        assert result.returncode == 0
    marked = subprocess.run([sys.executable, entry, "read", "2"], env=env, capture_output=True)
    assert marked.returncode == 0
    assert marked.stdout == b""
    listed = subprocess.run([sys.executable, entry, "list"], env=env, capture_output=True)
    assert listed.returncode == 0
    assert listed.stdout == b"1\tunread\tDune\n2\tread\tEmma\n"
```

### 001-reading-list-us2-s2
<Intent: Measures scenario `001-reading-list-us2-s2` and `FR-004` by confirming an empty store lists successfully with no output.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(root, "app.db")
    result = subprocess.run([sys.executable, entry, "list"], env=env, capture_output=True)
    assert result.returncode == 0
    assert result.stdout == b""
```

### 001-reading-list-us2-s3
<Intent: Measures scenario `001-reading-list-us2-s3` and `FR-003` by confirming a missing entry exits 4 with empty standard output.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(root, "app.db")
    result = subprocess.run([sys.executable, entry, "read", "9"], env=env, capture_output=True)
    assert result.returncode == 4
    assert result.stdout == b""
```

### 001-reading-list-us2-db-create-persist
<Intent: Measures `FR-002` and `FR-007` by confirming deleted ids are not reused and entries remain available in a later invocation.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(root, "app.db")
    first = subprocess.run([sys.executable, entry, "add", "First"], env=env, capture_output=True)
    assert first.returncode == 0
    assert first.stdout == b"1\n"

    import sqlite3
    with sqlite3.connect(env["DATABASE_PATH"]) as db:
        db.execute("DELETE FROM entries WHERE id = 1")

    second = subprocess.run([sys.executable, entry, "add", "Second"], env=env, capture_output=True)
    assert second.returncode == 0
    assert second.stdout == b"2\n"

    listed = subprocess.run([sys.executable, entry, "list"], env=env, capture_output=True)
    assert listed.returncode == 0
    assert listed.stdout == b"2\tunread\tSecond\n"
```

### 001-reading-list-us2-read-id-boundary
<Intent: Measures `FR-003` by confirming an ID outside the base-10 integer set is rejected with usage exit 2.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(root, "app.db")
    result = subprocess.run([sys.executable, entry, "read", "1.5"], env=env, capture_output=True)
    assert result.returncode == 2
    assert result.stdout == b""
```

### 001-reading-list-us2-read-idempotent
<Intent: Measures `FR-003` by confirming marking an already-read entry again succeeds with no output.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(root, "app.db")
    added = subprocess.run([sys.executable, entry, "add", "Already read"], env=env, capture_output=True)
    assert added.returncode == 0
    marked = subprocess.run([sys.executable, entry, "read", "1"], env=env, capture_output=True)
    assert marked.returncode == 0
    again = subprocess.run([sys.executable, entry, "read", "1"], env=env, capture_output=True)
    assert again.returncode == 0
    assert again.stdout == b""
```

### 001-reading-list-us2-utf8-lf
<Intent: Measures `FR-005` by confirming a non-ASCII title round-trips byte-exactly as UTF-8 and listing output uses LF line endings.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(root, "app.db")
    title = "Café 雪"
    added = subprocess.run([sys.executable, entry, "add", title], env=env, capture_output=True)
    assert added.returncode == 0
    assert added.stdout == b"1\n"

    listed = subprocess.run([sys.executable, entry, "list"], env=env, capture_output=True)
    assert listed.returncode == 0
    assert listed.stdout == ("1\tunread\t" + title + "\n").encode("utf-8")
    assert b"\r" not in listed.stdout
```

### 001-reading-list-us2-cli-errors
<Intent: Measures `FR-006` by confirming missing and unknown subcommands and incorrect argument counts exit 2 with empty standard output and diagnostics on standard error.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = os.environ.copy()
    env["DATABASE_PATH"] = os.path.join(root, "app.db")
    for args in ([], ["unknown"], ["list", "extra"], ["read"]):
        result = subprocess.run([sys.executable, entry, *args], env=env, capture_output=True)
        assert result.returncode == 2
        assert result.stdout == b""
        assert result.stderr != b""
```

### 001-reading-list-us2-database-interfaces

- `FEATURE-READING-002` — write: `entries.update` - supplies: `id`, `status` - returns: `id`, `title`, `status`
- `FEATURE-READING-003` — read: `entries.list` - supplies: none - returns: `id`, `title`, `status`

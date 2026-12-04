---
drydock_blueprint_id: 3b4ffb9b-340a-4242-a333-7eb7fb7ffa80
drydock_core_id: 3b4ffb9b-340a-4242-a333-7eb7fb7ffa80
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

- `FEATURE-READING-002` — write: `entries.update` - supplies: `id`, `status` - returns: `id`, `title`, `status`
- `FEATURE-READING-003` — read: `entries.list` - supplies: none - returns: `id`, `title`, `status`
- `FEATURE-READING-001` — write: `entries.create` - supplies: `title` - returns: `id`, `title`, `status`

## Programmatic Acceptance

### 001-reading-list-us2-s1
<Intent: Verify scenario `001-reading-list-us2-s1`: entries added in earlier invocations persist, `read 2` marks Emma read, and a later process lists both entries exactly.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = dict(os.environ, DATABASE_PATH=os.path.join(root, "app.db"))
    for title in ("Dune", "Emma"):
        added = subprocess.run(
            [sys.executable, entry, "add", title],
            cwd=root, env=env, capture_output=True,
        )
        assert added.returncode == 0
    marked = subprocess.run(
        [sys.executable, entry, "read", "2"],
        cwd=root, env=env, capture_output=True,
    )
    assert marked.returncode == 0
    listed = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=root, env=env, capture_output=True,
    )
    assert listed.returncode == 0
    assert listed.stdout == b"1\tunread\tDune\n2\tread\tEmma\n"
```

### 001-reading-list-us2-s2
<Intent: Verify scenario `001-reading-list-us2-s2`: listing an empty store writes no output and exits successfully.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = dict(os.environ, DATABASE_PATH=os.path.join(root, "app.db"))
    result = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=root, env=env, capture_output=True,
    )
    assert result.returncode == 0
    assert result.stdout == b""
```

### 001-reading-list-us2-s3
<Intent: Verify scenario `001-reading-list-us2-s3` and FR-003: reading an ID with no entry exits 4 and writes no standard output.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = dict(os.environ, DATABASE_PATH=os.path.join(root, "app.db"))
    result = subprocess.run(
        [sys.executable, entry, "read", "9"],
        cwd=root, env=env, capture_output=True,
    )
    assert result.returncode == 4
    assert result.stdout == b""
```

### 001-reading-list-us2-invalid-read-id
<Intent: Verify FR-003: a `read` ID that is not a base-10 integer exits 2 with empty standard output.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = dict(os.environ, DATABASE_PATH=os.path.join(root, "app.db"))
    result = subprocess.run(
        [sys.executable, entry, "read", "1x"],
        cwd=root, env=env, capture_output=True,
    )
    assert result.returncode == 2
    assert result.stdout == b""
```

### 001-reading-list-us2-repeat-read
<Intent: Verify FR-003: marking an already-read entry read again succeeds and writes nothing.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = dict(os.environ, DATABASE_PATH=os.path.join(root, "app.db"))
    added = subprocess.run(
        [sys.executable, entry, "add", "Emma"],
        cwd=root, env=env, capture_output=True,
    )
    assert added.returncode == 0
    first = subprocess.run(
        [sys.executable, entry, "read", "1"],
        cwd=root, env=env, capture_output=True,
    )
    assert first.returncode == 0
    assert first.stdout == b""
    repeated = subprocess.run(
        [sys.executable, entry, "read", "1"],
        cwd=root, env=env, capture_output=True,
    )
    assert repeated.returncode == 0
    assert repeated.stdout == b""
```

### 001-reading-list-us2-list-order-utf8
<Intent: Verify FR-004 and FR-005: listing orders entries by ascending ID and preserves UTF-8 title bytes with LF line endings.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = dict(os.environ, DATABASE_PATH=os.path.join(root, "app.db"))
    for title in ("東京", "Café"):
        added = subprocess.run(
            [sys.executable, entry, "add", title],
            cwd=root, env=env, capture_output=True,
        )
        assert added.returncode == 0
    listed = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=root, env=env, capture_output=True,
    )
    assert listed.returncode == 0
    assert listed.stdout == "1\tunread\t東京\n2\tunread\tCafé\n".encode("utf-8")
```

### 001-reading-list-us2-cli-errors
<Intent: Verify FR-006: an unknown subcommand and a wrong number of arguments exit 2 with empty standard output.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = dict(os.environ, DATABASE_PATH=os.path.join(root, "app.db"))
    for args in (["unknown"], ["read"], ["list", "extra"]):
        result = subprocess.run(
            [sys.executable, entry, *args],
            cwd=root, env=env, capture_output=True,
        )
        assert result.returncode == 2
        assert result.stdout == b""
```

### 001-reading-list-us2-invalid-title-boundary
<Intent: Verify FR-001: titles containing a tab or newline exit 3 with empty standard output and are not stored.>

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as root:
    env = dict(os.environ, DATABASE_PATH=os.path.join(root, "app.db"))
    for title in ("A\tB", "A\nB"):
        result = subprocess.run(
            [sys.executable, entry, "add", title],
            cwd=root, env=env, capture_output=True,
        )
        assert result.returncode == 3
        assert result.stdout == b""
    listed = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=root, env=env, capture_output=True,
    )
    assert listed.returncode == 0
    assert listed.stdout == b""
```

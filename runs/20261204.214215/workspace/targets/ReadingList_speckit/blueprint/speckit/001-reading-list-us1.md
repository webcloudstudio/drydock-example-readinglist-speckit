---
drydock_blueprint_id: a795b255-2292-4eba-ae01-320023ddfa1c
drydock_core_id: a795b255-2292-4eba-ae01-320023ddfa1c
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

- `FEATURE-READING-001` — write: `entries.create` - supplies: `title` - returns: `id`
- `FEATURE-READING-003` — read: `entries.list` - supplies: none - returns: `id`, `title`, `status`

## Programmatic Acceptance

### 001-reading-list-us1-s1
<Intent: Measures scenario `001-reading-list-us1-s1` and `FR-001`: adding a title to an empty store prints its new id, with no diagnostics.>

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
<Intent: Measures scenario `001-reading-list-us1-s2` and `FR-001`: adding a trimmed title after entry 1 returns id 2 and stores `Emma`.>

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

    listed = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert listed.stdout == b"1\tunread\tDune\n2\tunread\tEmma\n"
    assert listed.returncode == 0
```

### 001-reading-list-us1-s3
<Intent: Measures scenario `001-reading-list-us1-s3` and `FR-001`: a whitespace-only title exits 3, prints nothing, and creates no entry.>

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
        [sys.executable, entry, "add", "   "],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert result.stdout == b""
    assert result.returncode == 3

    listed = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert listed.stdout == b""
    assert listed.returncode == 0
```

### 001-reading-list-us1-boundary
<Intent: Measures the rejected tab and newline title cases in `FR-001`, ensuring invalid titles print nothing and are not stored.>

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

    for title in ("has\ttab", "has\nnewline"):
        result = subprocess.run(
            [sys.executable, entry, "add", title],
            cwd=tmp,
            env=env,
            capture_output=True,
        )
        assert result.stdout == b""
        assert result.returncode == 3

    listed = subprocess.run(
        [sys.executable, entry, "list"],
        cwd=tmp,
        env=env,
        capture_output=True,
    )
    assert listed.stdout == b""
    assert listed.returncode == 0
```

### 001-reading-list-us1-encoding
<Intent: Measures `FR-005` by checking UTF-8 output with LF line endings and byte-exact round-tripping of a non-ASCII title.>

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
    title = "Café 東京"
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
    assert listed.stdout == b"1\tunread\t" + title.encode("utf-8") + b"\n"
    assert b"\r" not in listed.stdout
```

### 001-reading-list-us1-usage
<Intent: Measures `FR-006` by checking that missing and unknown subcommands and a wrong argument count exit 2, print no standard output, and send diagnostics to standard error.>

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

    for args in ([], ["unknown"], ["add"]):
        result = subprocess.run(
            [sys.executable, entry, *args],
            cwd=tmp,
            env=env,
            capture_output=True,
        )
        assert result.returncode == 2
        assert result.stdout == b""
        assert result.stderr != b""
```

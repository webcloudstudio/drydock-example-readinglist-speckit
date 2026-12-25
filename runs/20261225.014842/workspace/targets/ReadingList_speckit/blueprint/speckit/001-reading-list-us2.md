---
drydock_blueprint_id: 2ea1cbce-a7a4-43d3-ac43-4a5eb82e3c20
drydock_core_id: 2ea1cbce-a7a4-43d3-ac43-4a5eb82e3c20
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
- `FEATURE-ENTRY-002` — write: `entries.mark_read` - supplies: `id`, `status` - returns: `id`, `title`, `status`
- `FEATURE-ENTRY-003` — read: `entries.list` - supplies: none - returns: `id`, `title`, `status`

## Programmatic Acceptance

### 001-reading-list-us2-s1
Intent: Scenario US2-AS1 (`FR-003`, `FR-004`, `SC-001`): marking entry 2 read in one process leaves both entries visible with their ids, titles and statuses in a later `list` process.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True
        )

    assert run("add", "Dune").returncode == 0
    assert run("add", "Emma").returncode == 0
    marked = run("read", "2")
    assert marked.returncode == 0, marked.returncode
    assert marked.stdout == b"", marked.stdout
    listed = run("list")
    assert listed.returncode == 0, listed.returncode
    assert listed.stdout == b"1\tunread\tDune\n2\tread\tEmma\n", listed.stdout
```

### 001-reading-list-us2-s2
Intent: Scenario US2-AS2 (`FR-004`): listing an empty store writes nothing and exits 0.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))
    result = subprocess.run(
        [sys.executable, entry, "list"], cwd=tmp, env=env, capture_output=True
    )
    assert result.returncode == 0, result.returncode
    assert result.stdout == b"", result.stdout
```

### 001-reading-list-us2-s3
Intent: Scenario US2-AS3 (`FR-003`): reading an ID with no entry exits 4 and writes nothing to standard output.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True
        )

    assert run("add", "Dune").returncode == 0
    result = run("read", "9")
    assert result.returncode == 4, result.returncode
    assert result.stdout == b"", result.stdout
```

### 001-reading-list-us2-read-repeat
Intent: `FR-003` requires that marking an already-read entry again exits 0, writes nothing and leaves the status `read`; the scenarios do not repeat a read.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True
        )

    assert run("add", "X").returncode == 0
    first = run("read", "1")
    assert first.returncode == 0 and first.stdout == b""
    second = run("read", "1")
    assert second.returncode == 0, second.returncode
    assert second.stdout == b"", second.stdout
    listed = run("list")
    assert listed.returncode == 0
    assert listed.stdout == b"1\tread\tX\n", listed.stdout
```

### 001-reading-list-us2-read-invalid-id
Intent: `FR-003` requires an ID that is not a base-10 integer to exit 2 with empty standard output and leave the store unchanged.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True
        )

    assert run("add", "X").returncode == 0
    for bad in ("abc", "1.5"):
        result = run("read", bad)
        assert result.returncode == 2, (bad, result.returncode)
        assert result.stdout == b"", (bad, result.stdout)
    listed = run("list")
    assert listed.returncode == 0
    assert listed.stdout == b"1\tunread\tX\n", listed.stdout
```

### 001-reading-list-us2-read-zero-id
Intent: `FR-002` and `FR-003` imply that ID 0 is a valid integer with no entry, since ids start at 1, so `read 0` exits 4 and changes nothing.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True
        )

    assert run("add", "X").returncode == 0
    result = run("read", "0")
    assert result.returncode == 4, result.returncode
    assert result.stdout == b"", result.stdout
    listed = run("list")
    assert listed.stdout == b"1\tunread\tX\n", listed.stdout
```

### 001-reading-list-us2-read-only-target
Intent: `FR-003`, `FR-004` and `SC-001` require that `read ID` changes only the named entry, and that `list` keeps ascending id order with original ids and titles.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True
        )

    assert run("add", "A").returncode == 0
    assert run("add", "B").returncode == 0
    assert run("add", "C").returncode == 0
    for target in ("3", "1"):
        result = run("read", target)
        assert result.returncode == 0, (target, result.returncode)
        assert result.stdout == b"", result.stdout
    listed = run("list")
    assert listed.returncode == 0
    assert listed.stdout == b"1\tread\tA\n2\tunread\tB\n3\tread\tC\n", listed.stdout
```

### 001-reading-list-us2-list-utf8-lf
Intent: `FR-005` requires `list` to write titles byte-exactly as UTF-8 with LF-only line endings, which no scenario checks for non-ASCII titles.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

title = "\u00dcn\u00efcode \u66f8\u540d"

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True
        )

    assert run("add", title).returncode == 0
    assert run("read", "1").returncode == 0
    listed = run("list")
    assert listed.returncode == 0
    expected = ("1\tread\t" + title + "\n").encode("utf-8")
    assert listed.stdout == expected, listed.stdout
    assert b"\r" not in listed.stdout, listed.stdout
```

### 001-reading-list-us2-arg-count
Intent: `FR-006` requires a missing or unknown subcommand, or a wrong argument count for `read` and `list`, to exit 2 with empty standard output.

```python
import os
import subprocess
import sys
import tempfile

entry = os.path.abspath("readinglist.py")
assert os.path.isfile(entry)

with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, DATABASE_PATH=os.path.join(tmp, "app.db"))

    def run(*args):
        return subprocess.run(
            [sys.executable, entry, *args], cwd=tmp, env=env, capture_output=True
        )

    assert run("add", "X").returncode == 0
    for args in ((), ("frobnicate",), ("read",), ("read", "1", "2"), ("list", "extra")):
        result = run(*args)
        assert result.returncode == 2, (args, result.returncode)
        assert result.stdout == b"", (args, result.stdout)
```

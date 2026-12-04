# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 6732
- execution id: 20261204.183005.857Z-cd6ba38f

## Stories built
- 001-reading-list US2: Mark entries read and list them (001-reading-list-us2) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-reading-list-us2.md (SP 3098)
- context: specs/001-reading-list/spec.md (SP 1215)
- context: specs/001-reading-list/plan.md (SP 300)
- context: specs/001-reading-list/data-model.md (SP 267)
- context: .specify/memory/constitution.md (SP 257)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- readinglist.py
- tests/test_read_list.py

## Pre-build acceptance observation
- RED: 7184d015-69e8-51ce-8245-f53e553fe173 (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario 001-reading-list-us2-s1 (US2 AS1, FR-004, SC-001): after `read 2`, a new `list` process writes exactly the two expected lines and exits 0.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "7184d015-69e8-51ce-8245-f53e553fe173.py", line 10, in <module>
        assert run("read", "2").returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c260b4c6-8bf7-5e4f-81dd-ec562386f2c1 (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario 001-reading-list-us2-s2 (FR-004): `list` on an empty store writes nothing to standard output and exits 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620… (+119 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c260b4c6-8bf7-5e4f-81dd-ec562386f2c1.py", line 7, in <module>
        assert r.returncode == 0, r.stderr
               ^^^^^^^^^^^^^^^^^
    AssertionError: b'usage: python readinglist.py add TITLE\n'
- RED: d4e697d4-0261-59cd-b02c-5a4a947919c0 (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario 001-reading-list-us2-s3 (FR-003): `read 9` on a store that holds only entry 1 exits 4 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      r = CompletedProcess(args=['/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620… (+124 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d4e697d4-0261-59cd-b02c-5a4a947919c0.py", line 10, in <module>
        assert r.returncode == 4, r.returncode
               ^^^^^^^^^^^^^^^^^
    AssertionError: 2
- RED: 07f0d681-bd2f-529d-baed-28186c91b6ea (speckit/001-reading-list-us2.md)
  intent: Intent: FR-003 requires that marking an already-read entry again exits 0, writes nothing, and leaves the status `read`.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      first = CompletedProcess(args=['/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620… (+124 chars)
      second = CompletedProcess(args=['/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620… (+124 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "07f0d681-bd2f-529d-baed-28186c91b6ea.py", line 11, in <module>
        assert first.returncode == 0 and second.returncode == 0, (first.returncode, second.returncode)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: (2, 2)
- RED: 56f9a7a6-ef5c-50ac-82eb-0a8364ed7ec6 (speckit/001-reading-list-us2.md)
  intent: Intent: FR-003 requires an ID that is not a base-10 integer to exit 2 with empty standard output, while a valid integer ID on the same store still exits 0.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "56f9a7a6-ef5c-50ac-82eb-0a8364ed7ec6.py", line 9, in <module>
        assert run("read", "1").returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 254ae81a-2885-5716-a3c4-69442b8445ef (speckit/001-reading-list-us2.md)
  intent: Intent: FR-006 requires a missing or unknown subcommand, or a wrong argument count for `read` or `list`, to exit 2 with empty standard output, while a correct `list` on the same store exits 0.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "254ae81a-2885-5716-a3c4-69442b8445ef.py", line 9, in <module>
        assert run("list").returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 8f1de6fa-0a6b-5ae2-9b0e-b48707815145 (speckit/001-reading-list-us2.md)
  intent: Intent: FR-005 requires a non-ASCII title to appear in `list` output byte-exactly as UTF-8 with LF line endings after the entry is marked read.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "8f1de6fa-0a6b-5ae2-9b0e-b48707815145.py", line 9, in <module>
        assert run("read", "1").returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: bfa46063-45cf-58c7-9ece-2bd71ce5c91e (speckit/001-reading-list-us2.md)
  intent: Intent: FR-007 and SC-001 require the status written by `read` to be stored in the SQLite file at DATABASE_PATH, verified by reading that file directly.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "bfa46063-45cf-58c7-9ece-2bd71ce5c91e.py", line 10, in <module>
        assert run("read", "1").returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 7184d015-69e8-51ce-8245-f53e553fe173 (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario 001-reading-list-us2-s1 (US2 AS1, FR-004, SC-001): after `read 2`, a new `list` process writes exactly the two expected lines and exits 0.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c260b4c6-8bf7-5e4f-81dd-ec562386f2c1 (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario 001-reading-list-us2-s2 (FR-004): `list` on an empty store writes nothing to standard output and exits 0.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d4e697d4-0261-59cd-b02c-5a4a947919c0 (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario 001-reading-list-us2-s3 (FR-003): `read 9` on a store that holds only entry 1 exits 4 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 07f0d681-bd2f-529d-baed-28186c91b6ea (speckit/001-reading-list-us2.md)
  intent: Intent: FR-003 requires that marking an already-read entry again exits 0, writes nothing, and leaves the status `read`.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 56f9a7a6-ef5c-50ac-82eb-0a8364ed7ec6 (speckit/001-reading-list-us2.md)
  intent: Intent: FR-003 requires an ID that is not a base-10 integer to exit 2 with empty standard output, while a valid integer ID on the same store still exits 0.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 254ae81a-2885-5716-a3c4-69442b8445ef (speckit/001-reading-list-us2.md)
  intent: Intent: FR-006 requires a missing or unknown subcommand, or a wrong argument count for `read` or `list`, to exit 2 with empty standard output, while a correct `list` on the same store exits 0.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8f1de6fa-0a6b-5ae2-9b0e-b48707815145 (speckit/001-reading-list-us2.md)
  intent: Intent: FR-005 requires a non-ASCII title to appear in `list` output byte-exactly as UTF-8 with LF line endings after the entry is marked read.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bfa46063-45cf-58c7-9ece-2bd71ce5c91e (speckit/001-reading-list-us2.md)
  intent: Intent: FR-007 and SC-001 require the status written by `read` to be stored in the SQLite file at DATABASE_PATH, verified by reading that file directly.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
I'll start by inspecting the build directory and the current state of the application files.The `entries.update` and `entries.list` operations already exist in the generated schema, so this step is application code plus tests. Next I'll check the schema DDL, the environment checker, the SQLite driver, and the baseline test run.The environment is set up (`.venv` on Python 3.12, `uv` available). I'll run the existing suite to get a baseline before changing anything.Baseline is green: 19 tests pass. Now I'll extend `readinglist.py` with `read` and `list`, keeping the `add` path unchanged.Next, the test file. It follows the existing `test_add.py` pattern: run the app as a subprocess, then read state back through `open_database`.One test name is wrong: `test_read_accepts_a_signed_...and_reports_missing` doesn't test a missing entry. I'll rename it, then run the full suite.All 53 tests pass (the 19 existing plus 34 new). Next I'll run the seven declared acceptance assertions from the US2 spec, as a scratch script outside the application directory, with the application as cwd.All eight declared checks pass. Last, I'll confirm which files actually changed and that I didn't touch staged assets.RESULT: SUCCESS

FILES CHANGED:
- readinglist.py
- tests/test_read_list.py

SUMMARY:
Implemented User Story 2 (`read ID` and `list`) on top of the existing `add` path, which is unchanged in behavior.

- `read ID` runs one `entries.update(id=..., status="read")` call. It exits 0 with no output when the entry exists, including when it is already read. It exits 4 with empty stdout when there is no such entry. It exits 2 when the ID is not a base-10 integer.
- `list` calls `entries.list()` and writes `id<TAB>status<TAB>title` lines in id order as UTF-8 with LF endings. An empty store writes nothing and exits 0.
- Wrong argument counts and unknown subcommands exit 2 with empty stdout. `USAGE` now lists all three subcommands.
- Store failures on `read` and `list` exit 1.

Tests: `pytest -q` in `.venv` gives 53 passed (19 existing, 34 new in `tests/test_read_list.py`). The new tests cover the spec scenarios, the boundaries, and persistence across processes, and they read state back through `open_database` or the SQLite file.

Declared acceptance checks: I ran all eight US2 programmatic assertions from the spec in a scratch script outside the application, using temporary stores. All eight pass: s1, s2, s3, reread-read-entry, read-non-integer-id, usage-errors, utf8-titles-round-trip and read-persisted-to-sqlite. The scratch script is deleted.

Decisions I made where the spec was silent (also recorded in the summary for review):
- An integer ID accepts an optional leading `+` or `-` and ASCII digits only. Signed values are looked up, so `read -1` exits 4, and `read +2` works.
- An ID beyond the SQLite 64-bit range exits 4, because no entry can have it. This avoids an overflow error from the driver.
- `list` writes its bytes directly as UTF-8, so output does not depend on the platform console encoding.

Not touched: `persistence/`, `schema.py`, `schema.sql`, and `.drydock-tests/` are unchanged. No git operations were run.

BLOCKERS:
- COMPASS.md is listed as missing in the build context. I could not read the write-authorization rules it would normally provide. I limited edits to the application files the step needs (`readinglist.py` and the new test file).

<blueprint-decisions>
[{"spec":"001-reading-list-us2.md","severity":"Low","subject":"Accepted forms of the read ID argument","decision":"Accepted an optional leading sign followed by ASCII digits, so `+2` marks entry 2 and `-1` exits 4 as an unknown entry. Whitespace, `0x` prefixes, decimals and non-ASCII digits exit 2. An ID outside the SQLite 64-bit range exits 4. Is that acceptable, or should a negative ID be a usage error (exit 2)?"}]
</blueprint-decisions>

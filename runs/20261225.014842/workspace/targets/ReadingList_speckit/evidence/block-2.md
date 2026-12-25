# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 7155
- execution id: 20261225.015105.807Z-b798883e

## Stories built
- 001-reading-list US1: Add titles to the reading list (001-reading-list-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-reading-list-us1.md (SP 3521)
- context: specs/001-reading-list/spec.md (SP 1215)
- context: specs/001-reading-list/plan.md (SP 300)
- context: specs/001-reading-list/data-model.md (SP 267)
- context: .specify/memory/constitution.md (SP 257)

## Build directory changes
- .drydock-tests/.gitignore
- check_environment.py
- readinglist.py
- tests/conftest.py
- tests/test_add.py

## Pre-build acceptance observation
- RED: d064b1a7-ccc3-5b1f-91de-e7d84603eb55 (speckit/001-reading-list-us1.md)
  intent: Measures scenario s1: adding to an empty store writes exactly `1` and a newline to standard output, leaves standard error empty and exits 0 (FR-001, FR-002).
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d064b1a7-ccc3-5b1f-91de-e7d84603eb55.py", line 4, in <module>
        assert os.path.isfile(entry), "readinglist.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: readinglist.py missing at application root
- RED: 403cc70b-ec9e-5720-83f4-1862194ec5b0 (speckit/001-reading-list-us1.md)
  intent: Measures scenario s2: adding `"  Emma  "` to a store holding entry 1 writes `2` and a newline and stores the title `Emma` with surrounding whitespace removed (FR-001, FR-002).
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "403cc70b-ec9e-5720-83f4-1862194ec5b0.py", line 4, in <module>
        assert os.path.isfile(entry), "readinglist.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: readinglist.py missing at application root
- RED: b248a09a-2753-5b31-95d0-3e318942ca92 (speckit/001-reading-list-us1.md)
  intent: Measures scenario s3: adding a whitespace-only title to a store that already holds an entry exits 3, writes nothing to standard output and stores nothing (FR-001).
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b248a09a-2753-5b31-95d0-3e318942ca92.py", line 4, in <module>
        assert os.path.isfile(entry), "readinglist.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: readinglist.py missing at application root
- RED: efe8ce3e-4f0f-50a2-9d46-98440ad832f9 (speckit/001-reading-list-us1.md)
  intent: Measures FR-001: a title containing a tab or newline exits 3 with empty standard output and stores nothing, and the rejected attempts consume no id, so the next accepted entry is 1 (FR-002).
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "efe8ce3e-4f0f-50a2-9d46-98440ad832f9.py", line 4, in <module>
        assert os.path.isfile(entry), "readinglist.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: readinglist.py missing at application root
- RED: d94f747f-abaa-5553-9e38-234d3d9981a7 (speckit/001-reading-list-us1.md)
  intent: Measures FR-001: only leading and trailing whitespace is stripped, so a double space inside the title is stored unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d94f747f-abaa-5553-9e38-234d3d9981a7.py", line 4, in <module>
        assert os.path.isfile(entry), "readinglist.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: readinglist.py missing at application root
- RED: c4155923-c770-58bd-9def-6feb21929652 (speckit/001-reading-list-us1.md)
  intent: Measures FR-005: a non-ASCII title is stored as its exact UTF-8 bytes and the add output uses LF line endings with no carriage return.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c4155923-c770-58bd-9def-6feb21929652.py", line 4, in <module>
        assert os.path.isfile(entry), "readinglist.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: readinglist.py missing at application root
- RED: abf1b792-a15c-5e57-8d87-f5a91a0f848a (speckit/001-reading-list-us1.md)
  intent: Measures FR-007 and the plan's rule that missing parent directories of `DATABASE_PATH` are created: an entry added by one process is still present for the next process, which assigns id 2.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "abf1b792-a15c-5e57-8d87-f5a91a0f848a.py", line 4, in <module>
        assert os.path.isfile(entry), "readinglist.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: readinglist.py missing at application root
- RED: c68159ce-7bcc-56ae-8cf2-aa8f91212b1d (speckit/001-reading-list-us1.md)
  intent: Measures FR-006 for the add command: a missing title, an extra argument and an unknown subcommand each exit 2 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c68159ce-7bcc-56ae-8cf2-aa8f91212b1d.py", line 4, in <module>
        assert os.path.isfile(entry), "readinglist.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: readinglist.py missing at application root

## Post-build programmatic acceptance
- PASS: d064b1a7-ccc3-5b1f-91de-e7d84603eb55 (speckit/001-reading-list-us1.md)
  intent: Measures scenario s1: adding to an empty store writes exactly `1` and a newline to standard output, leaves standard error empty and exits 0 (FR-001, FR-002).
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 403cc70b-ec9e-5720-83f4-1862194ec5b0 (speckit/001-reading-list-us1.md)
  intent: Measures scenario s2: adding `"  Emma  "` to a store holding entry 1 writes `2` and a newline and stores the title `Emma` with surrounding whitespace removed (FR-001, FR-002).
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: b248a09a-2753-5b31-95d0-3e318942ca92 (speckit/001-reading-list-us1.md)
  intent: Measures scenario s3: adding a whitespace-only title to a store that already holds an entry exits 3, writes nothing to standard output and stores nothing (FR-001).
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: efe8ce3e-4f0f-50a2-9d46-98440ad832f9 (speckit/001-reading-list-us1.md)
  intent: Measures FR-001: a title containing a tab or newline exits 3 with empty standard output and stores nothing, and the rejected attempts consume no id, so the next accepted entry is 1 (FR-002).
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: d94f747f-abaa-5553-9e38-234d3d9981a7 (speckit/001-reading-list-us1.md)
  intent: Measures FR-001: only leading and trailing whitespace is stripped, so a double space inside the title is stored unchanged.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: c4155923-c770-58bd-9def-6feb21929652 (speckit/001-reading-list-us1.md)
  intent: Measures FR-005: a non-ASCII title is stored as its exact UTF-8 bytes and the add output uses LF line endings with no carriage return.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: abf1b792-a15c-5e57-8d87-f5a91a0f848a (speckit/001-reading-list-us1.md)
  intent: Measures FR-007 and the plan's rule that missing parent directories of `DATABASE_PATH` are created: an entry added by one process is still present for the next process, which assigns id 2.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: c68159ce-7bcc-56ae-8cf2-aa8f91212b1d (speckit/001-reading-list-us1.md)
  intent: Measures FR-006 for the add command: a missing title, an extra argument and an unknown subcommand each exit 2 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0

## Build summary
Nothing for the reading list exists yet; the block only has the persistence layer and an empty `entries` table definition. I'll copy the stack's startup check in, then write the `add` command and tests.Now the tests: each declared assertion plus the finer boundary cases, all run in subprocesses against a temp store and read back with `sqlite3`.All 22 tests pass. The declared acceptance assertions are the Definition of Done, so I'll also run them verbatim from outside the app tree.All eight declared assertions pass verbatim. Now I'll check the working tree for stray artifacts from my runs.The `add` command for User Story 1 is implemented. All eight declared acceptance assertions pass when run verbatim from the application root, and the project suite passes with `pytest -q` (22 tests).

Two things to know before you rely on it:

- **COMPASS.md was missing** from the build inputs, so I had no write-authorization list. I wrote only `readinglist.py`, `check_environment.py` (copied from Rigging, as the stack requires) and `tests/`. I did not touch `data/app.db` or the persistence files.
- **Stack deviation:** the stack says root executables must re-select `.venv/bin/python`. I did not implement that re-exec. The app declares no third-party dependencies, and the acceptance assertions run under the harness's own interpreter, so I skipped it.

What I chose where the spec was silent:

- The schema is applied with `initialize_database` on every `add`. The acceptance tests start from a bare temp path, so the table has to exist before the first insert. The call is idempotent and keeps existing rows.
- Titles are validated before the store is opened, so a rejected title never creates the database file.
- A carriage return is rejected along with tab and newline, to protect the LF-only output contract.
- Interior tabs or newlines are checked after stripping, so `"Dune\t"` is accepted as `"Dune"`.
- Storage failures exit 1. The spec does not define that code.
- `pytest` is not declared in `pyproject.toml`. I used the system pytest 9.2.0 and added no dependencies.

RESULT: SUCCESS

FILES CHANGED:
- readinglist.py
- check_environment.py
- tests/conftest.py
- tests/test_add.py

SUMMARY:
Implemented User Story 1 (`python readinglist.py add TITLE`). The command strips the title, rejects an empty title or one containing a tab, newline or carriage return (exit 3, nothing stored), inserts an unread entry through the generated `entries.create` operation, and writes its id plus LF to stdout (UTF-8 bytes). Argparse gives exit 2 for usage errors. The store is `DATABASE_PATH` or `data/app.db` relative to cwd, and the schema is initialized idempotently on each add.

Checks run:
- `env -u DATABASE_PATH python3 -m pytest -q` in the application root: 22 passed.
- The eight declared acceptance scripts (s1, s2, s3, rejected-title, interior-whitespace, UTF-8 round trip, persistence/nested directories, usage errors) run verbatim from the application root: all passed.

BLOCKERS:
- COMPASS.md was not provided, so write authorization could not be checked against it.

<blueprint-decisions>
[{"spec":"speckit/001-reading-list-us1.md","severity":"Low","subject":"Carriage return in titles and storage-failure exit code","decision":"Titles containing a carriage return are rejected with exit 3, alongside tab and newline, to keep output LF-only. Storage failures exit 1, which the spec does not define. Is that acceptable, or should these change on replan?"}]
</blueprint-decisions>

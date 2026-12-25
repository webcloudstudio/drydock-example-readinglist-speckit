# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 7328
- execution id: 20261225.015304.566Z-053eb8a6

## Stories built
- 001-reading-list US2: Mark entries read and list them (001-reading-list-us2) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-reading-list-us2.md (SP 3694)
- context: specs/001-reading-list/spec.md (SP 1215)
- context: specs/001-reading-list/plan.md (SP 300)
- context: specs/001-reading-list/data-model.md (SP 267)
- context: .specify/memory/constitution.md (SP 257)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- readinglist.py
- tests/test_read_and_list.py

## Pre-build acceptance observation
- RED: 01fac52d-90e6-508d-827b-bd87bc465b71 (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario US2-AS1 (`FR-003`, `FR-004`, `SC-001`): marking entry 2 read in one process leaves both entries visible with their ids, titles and statuses in a later `list` process.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      marked = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py', 'read', '2'], returncode=2, stdout=b'', stderr=b"usage: readinglist.py [-h] COMMAND ...\nreadinglist.py: error: argument CO… (+51 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "01fac52d-90e6-508d-827b-bd87bc465b71.py", line 20, in <module>
        assert marked.returncode == 0, marked.returncode
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: 2
- RED: 4118b7fb-57fa-52c8-a8ec-265b78d85f3f (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario US2-AS2 (`FR-004`): listing an empty store writes nothing and exits 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py', 'list'], returncode=2, stdout=b'', stderr=b"usage: readinglist.py [-h] COMMAND ...\nreadinglist.py: error: argument COMMAND… (+46 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4118b7fb-57fa-52c8-a8ec-265b78d85f3f.py", line 14, in <module>
        assert result.returncode == 0, result.returncode
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: 2
- RED: 0154153f-3561-5c95-87c1-dc72ee92eaea (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario US2-AS3 (`FR-003`): reading an ID with no entry exits 4 and writes nothing to standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py', 'read', '9'], returncode=2, stdout=b'', stderr=b"usage: readinglist.py [-h] COMMAND ...\nreadinglist.py: error: argument CO… (+51 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "0154153f-3561-5c95-87c1-dc72ee92eaea.py", line 19, in <module>
        assert result.returncode == 4, result.returncode
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: 2
- RED: 24e90547-4f3d-57d1-8940-4311a2ad9f74 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-003` requires that marking an already-read entry again exits 0, writes nothing and leaves the status `read`; the scenarios do not repeat a read.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      first = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py', 'read', '1'], returncode=2, stdout=b'', stderr=b"usage: readinglist.py [-h] COMMAND ...\nreadinglist.py: error: argument CO… (+51 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "24e90547-4f3d-57d1-8940-4311a2ad9f74.py", line 19, in <module>
        assert first.returncode == 0 and first.stdout == b""
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7a01522c-ab19-5483-b313-be44076ad04d (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-003` requires an ID that is not a base-10 integer to exit 2 with empty standard output and leave the store unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      listed = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py', 'list'], returncode=2, stdout=b'', stderr=b"usage: readinglist.py [-h] COMMAND ...\nreadinglist.py: error: argument COMMAND… (+46 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7a01522c-ab19-5483-b313-be44076ad04d.py", line 23, in <module>
        assert listed.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: ad098230-94e2-566a-9165-76c074540c18 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-002` and `FR-003` imply that ID 0 is a valid integer with no entry, since ids start at 1, so `read 0` exits 4 and changes nothing.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py', 'read', '0'], returncode=2, stdout=b'', stderr=b"usage: readinglist.py [-h] COMMAND ...\nreadinglist.py: error: argument CO… (+51 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ad098230-94e2-566a-9165-76c074540c18.py", line 19, in <module>
        assert result.returncode == 4, result.returncode
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: 2
- RED: afe577dc-f80b-5ae6-98b6-d44366002987 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-003`, `FR-004` and `SC-001` require that `read ID` changes only the named entry, and that `list` keeps ascending id order with original ids and titles.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      target = '3'
      result = CompletedProcess(args=['/home/barlo/projects/drydock/.venv/bin/python3', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261225.014842/build/.drydock-candidates/4e9dd88b-de5c-421d-b47b-7c10655a98d2/41d3bd01-ff30-4d67-9ab5-104bbc62d84a/application/readinglist.py', 'read', '3'], returncode=2, stdout=b'', stderr=b"usage: readinglist.py [-h] COMMAND ...\nreadinglist.py: error: argument CO… (+51 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "afe577dc-f80b-5ae6-98b6-d44366002987.py", line 22, in <module>
        assert result.returncode == 0, (target, result.returncode)
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: ('3', 2)
- RED: c758315b-63e3-5e8a-bc0c-c8f882fd32d4 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-005` requires `list` to write titles byte-exactly as UTF-8 with LF-only line endings, which no scenario checks for non-ASCII titles.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "c758315b-63e3-5e8a-bc0c-c8f882fd32d4.py", line 20, in <module>
        assert run("read", "1").returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): debd2445-1fbd-5228-9939-b50a12efbfd6 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-006` requires a missing or unknown subcommand, or a wrong argument count for `read` and `list`, to exit 2 with empty standard output.
  return code: 0

## Post-build programmatic acceptance
- PASS: 01fac52d-90e6-508d-827b-bd87bc465b71 (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario US2-AS1 (`FR-003`, `FR-004`, `SC-001`): marking entry 2 read in one process leaves both entries visible with their ids, titles and statuses in a later `list` process.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 4118b7fb-57fa-52c8-a8ec-265b78d85f3f (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario US2-AS2 (`FR-004`): listing an empty store writes nothing and exits 0.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 0154153f-3561-5c95-87c1-dc72ee92eaea (speckit/001-reading-list-us2.md)
  intent: Intent: Scenario US2-AS3 (`FR-003`): reading an ID with no entry exits 4 and writes nothing to standard output.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 24e90547-4f3d-57d1-8940-4311a2ad9f74 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-003` requires that marking an already-read entry again exits 0, writes nothing and leaves the status `read`; the scenarios do not repeat a read.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 7a01522c-ab19-5483-b313-be44076ad04d (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-003` requires an ID that is not a base-10 integer to exit 2 with empty standard output and leave the store unchanged.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: ad098230-94e2-566a-9165-76c074540c18 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-002` and `FR-003` imply that ID 0 is a valid integer with no entry, since ids start at 1, so `read 0` exits 4 and changes nothing.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: afe577dc-f80b-5ae6-98b6-d44366002987 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-003`, `FR-004` and `SC-001` require that `read ID` changes only the named entry, and that `list` keeps ascending id order with original ids and titles.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: c758315b-63e3-5e8a-bc0c-c8f882fd32d4 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-005` requires `list` to write titles byte-exactly as UTF-8 with LF-only line endings, which no scenario checks for non-ASCII titles.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: debd2445-1fbd-5228-9939-b50a12efbfd6 (speckit/001-reading-list-us2.md)
  intent: Intent: `FR-006` requires a missing or unknown subcommand, or a wrong argument count for `read` and `list`, to exit 2 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0

## Build summary
Baseline is green: 22 tests pass. Now I'll read the file in full before editing it.I have the full picture. Adding `read ID` and `list` to `readinglist.py`, keeping `add` behavior unchanged.Now the test file for US2, following the existing fixture style: act through the CLI, then read the stored state back from the database.All 50 pass: the 22 existing tests plus 28 new ones. I'll confirm the changed files and run the declared acceptance scenarios by hand against a scratch store.Build step 001-reading-list US2 is implemented. The full suite passes: 50 tests (the 22 existing plus 28 new US2 tests).

I ran the tests with the system `python3` (3.12.13). The stack names a `.venv`, which this workspace does not have. I did not run the blueprint's acceptance scripts file by file. The new tests assert the same expectations: scenarios s1–s3, read-repeat, invalid id, zero id, only-target, UTF-8/LF, and argument count.

<blueprint-decisions>
[{"spec":"speckit/001-reading-list-us2.md","severity":"Low","subject":"Accepted form of the ID given to read","decision":"The spec requires a base-10 integer but does not say whether a sign is allowed. I accept an optional leading + or - with ASCII digits only, so `read +1` marks entry 1. Negative values and values beyond the signed 64-bit range exit 4 (no entry), not 2. Anything that is not an integer exits 2. Is that acceptable, or should a leading sign be a usage error?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- readinglist.py
- tests/test_read_and_list.py

SUMMARY:
- `read ID` marks an entry `read` through the generated `db.entries.mark_read`. It writes nothing to stdout and exits 0, including when the entry is already read. An ID with no entry exits 4, and the store is left unchanged.
- `list` writes `id<TAB>status<TAB>title` per entry in ascending id order, as UTF-8 bytes with LF endings. An empty store writes nothing and exits 0.
- Wrong argument counts and non-integer IDs exit 2 through argparse, with empty stdout. Diagnostics go to stderr.
- `add` behavior is unchanged. Its store-opening code moved into a shared helper with the same error messages.
- `read` and `list` open the store through `initialize_database`, the same as `add`. That creates the table if it is missing and preserves existing data. Opening a missing store therefore creates it.
- The new tests act through the CLI and read state back from the SQLite file. They cover every declared scenario plus the boundaries: id 0, negative and out-of-range ids, a single entry, repeated reads, unchanged titles, and non-ASCII round-trip.
- `pytest -q` (run as `python3 -m pytest -q`): 50 passed.
- Smoke-tested the CLI against a scratch store: the exit codes and `list` bytes match the spec.

BLOCKERS:
- COMPASS.md was listed as missing, so there was no written write authorization. I limited changes to `readinglist.py` and `tests/`. The application's persistence and config files were not touched.

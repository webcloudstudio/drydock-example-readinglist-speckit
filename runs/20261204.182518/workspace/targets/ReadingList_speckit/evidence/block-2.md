# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 7194
- execution id: 20261204.182746.900Z-9defb67e

## Stories built
- 001-reading-list US1: Add titles to the reading list (001-reading-list-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-reading-list-us1.md (SP 3560)
- context: specs/001-reading-list/spec.md (SP 1215)
- context: specs/001-reading-list/plan.md (SP 300)
- context: specs/001-reading-list/data-model.md (SP 267)
- context: .specify/memory/constitution.md (SP 257)

## Build directory changes
- .drydock-tests/.gitignore
- .gitignore
- check_environment.py
- pyproject.toml
- readinglist.py
- tests/test_add.py
- uv.lock
- data/app.db-shm
- data/app.db-wal

## Pre-build acceptance observation
- RED: 03d2968e-99a9-575d-a71f-b4f417fa955b (speckit/001-reading-list-us1.md)
  intent: Intent: Measures scenario 001-reading-list-us1-s1, where `add Dune` on an empty store writes `1` with empty standard error and exit 0 (FR-001, FR-002).
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "03d2968e-99a9-575d-a71f-b4f417fa955b.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 46259037-d38b-545f-ba92-46dbb9d21adf (speckit/001-reading-list-us1.md)
  intent: Intent: Measures scenario 001-reading-list-us1-s2, where `add "  Emma  "` after entry 1 writes `2` and stores the title `Emma` (FR-001, FR-002).
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "46259037-d38b-545f-ba92-46dbb9d21adf.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 375c2dbc-a9dc-58d6-9c51-38f0b29d0927 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures scenario 001-reading-list-us1-s3, where `add "   "` exits 3, writes nothing to standard output and stores nothing (FR-001).
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "375c2dbc-a9dc-58d6-9c51-38f0b29d0927.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 986cad07-25f9-5ac1-a545-722c051a6780 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-001's rejection of titles containing a tab or newline, which no scenario covers, by requiring exit 3, empty standard output and no stored row.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "986cad07-25f9-5ac1-a545-722c051a6780.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 683d05c1-5b5a-5fee-8e85-feb59fe30b08 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures the other side of FR-001's closed rejection set: a non-breaking space inside a title is not a tab or newline, so it is accepted and stored unchanged.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "683d05c1-5b5a-5fee-8e85-feb59fe30b08.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: a1df66cf-30ab-5e00-a354-4f14658e0124 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-002's ascending id assignment across a rejected add, showing the rejected title consumes no id and the next accepted entry receives the next integer.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "a1df66cf-30ab-5e00-a354-4f14658e0124.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9ac307be-861f-5557-b1c6-b1dabb5bb049 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-005's byte-exact UTF-8 round-trip of a non-ASCII title and LF-only output, which no scenario checks.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "9ac307be-861f-5557-b1c6-b1dabb5bb049.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b396b5df-50e7-5261-a56c-eec7787ccae8 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-007 and plan.md's DATABASE_PATH rule, which creates missing parent directories and keeps an entry added by one process visible to the next, which no scenario checks.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "b396b5df-50e7-5261-a56c-eec7787ccae8.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 44e99279-5ccb-59f2-adf2-c9da999d2418 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-006's usage-error contract for `add`, where a missing or extra title exits 2 with empty standard output and a diagnostic on standard error.
  return code: 1
  stderr:
    Traceback (most recent call last):
      File "44e99279-5ccb-59f2-adf2-c9da999d2418.py", line 2, in <module>
        assert os.path.isfile("readinglist.py")
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: 03d2968e-99a9-575d-a71f-b4f417fa955b (speckit/001-reading-list-us1.md)
  intent: Intent: Measures scenario 001-reading-list-us1-s1, where `add Dune` on an empty store writes `1` with empty standard error and exit 0 (FR-001, FR-002).
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 46259037-d38b-545f-ba92-46dbb9d21adf (speckit/001-reading-list-us1.md)
  intent: Intent: Measures scenario 001-reading-list-us1-s2, where `add "  Emma  "` after entry 1 writes `2` and stores the title `Emma` (FR-001, FR-002).
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 375c2dbc-a9dc-58d6-9c51-38f0b29d0927 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures scenario 001-reading-list-us1-s3, where `add "   "` exits 3, writes nothing to standard output and stores nothing (FR-001).
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 986cad07-25f9-5ac1-a545-722c051a6780 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-001's rejection of titles containing a tab or newline, which no scenario covers, by requiring exit 3, empty standard output and no stored row.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 683d05c1-5b5a-5fee-8e85-feb59fe30b08 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures the other side of FR-001's closed rejection set: a non-breaking space inside a title is not a tab or newline, so it is accepted and stored unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a1df66cf-30ab-5e00-a354-4f14658e0124 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-002's ascending id assignment across a rejected add, showing the rejected title consumes no id and the next accepted entry receives the next integer.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9ac307be-861f-5557-b1c6-b1dabb5bb049 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-005's byte-exact UTF-8 round-trip of a non-ASCII title and LF-only output, which no scenario checks.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b396b5df-50e7-5261-a56c-eec7787ccae8 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-007 and plan.md's DATABASE_PATH rule, which creates missing parent directories and keeps an entry added by one process visible to the next, which no scenario checks.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 44e99279-5ccb-59f2-adf2-c9da999d2418 (speckit/001-reading-list-us1.md)
  intent: Intent: Measures FR-006's usage-error contract for `add`, where a missing or extra title exits 2 with empty standard output and a diagnostic on standard error.
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.182518/build/.drydock-candidates/97ad50b8-b1ae-4190-bb74-f50a4f80e8b3/ba08a024-e521-4883-b5ec-716eca620be9/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Persistence layer is shipped and I have what I need. Setting up the declared test dependency through `uv` first, then copying the startup check and writing the entry point.Pytest is installed as a verified dev dependency. Now the startup check copy, the entry point, and the tests.Two cleanups before running: replace the inline `__import__` with a normal import, and drop the `read`/`list` cases since those belong to US2 and shouldn't pin placeholder behavior.Running the project test suite with its declared command, then the declared acceptance checks.One failure, and it's in my test helper, not the app: a rejected add on an empty store never creates the database file, so reading it back fails. I'll make the helper treat a missing file as zero rows.All 9 declared acceptance criteria pass and the 19 project tests pass. Last, checking the resulting working tree.Block 2 (US1 `add`) is implemented. All 9 declared acceptance criteria pass, and the project suite passes (`pytest -q`, 19 tests). I ran the criteria with a local runner that pulls the code blocks out of the spec and executes them with the venv Python from the application directory.

**Note:** `COMPASS.md` was listed as missing, so there was no write-authorization guardrail to check. I only wrote inside the application directory.

Choices I made that you may want to change:
- **Store init on `add`:** `add` calls the shipped `initialize_database` on each run. It is idempotent and keeps existing rows. This creates the table on a fresh path, which the spec's "missing parent directories are created" case needs.
- **Carriage return rejected:** the spec says tab or newline. I also reject `\r` so output and stored titles stay unambiguous.
- **Strip before checking:** surrounding whitespace, including tabs, is stripped first, so `"\tDune"` is accepted. Tabs or line breaks inside the title are rejected.
- **`read` and `list` are not implemented:** they are US2. Until then they exit 2 as unknown subcommands.
- **Only `DATABASE_PATH` is read:** `DATABASE_URL` is ignored, matching the spec.

Files changed:
- `readinglist.py` — new entry point; `main(argv)`, `add_title`, `normalise_title`
- `check_environment.py` — copied from Rigging as the stack requires
- `tests/test_add.py` — 19 tests; each runs the app as a subprocess on an isolated store and reads rows back via `persistence.open_database(...).entries.list()`
- `pyproject.toml` — `pytest` dev dependency added via `uv add --dev pytest`, plus a `[tool.pytest.ini_options]` section
- `uv.lock` — generated by uv
- `.gitignore` — new; ignores `.venv/`, `__pycache__/`, `.pytest_cache/`
- `.venv/` created locally (ignored)

Not run: the `persistence` library's own shipped tests. Those are Drydock's, not this block's.

<blueprint-decisions>
[{"spec":"001-reading-list-us1.md","severity":"Low","subject":"Title validation and store initialization for add","decision":"Stripped the title first, then rejected empty results and any tab, LF or CR. I added CR to the rejected set alongside tab and newline. add calls the shipped initialize_database on each run so a fresh DATABASE_PATH gets its table; existing rows are preserved. read and list are not implemented in this block and exit 2 as unknown subcommands. Acceptable, or should any of this change on replan?"}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- readinglist.py
- check_environment.py
- tests/test_add.py
- pyproject.toml
- uv.lock
- .gitignore

SUMMARY:
Implemented US1 `python readinglist.py add TITLE`, which stores an unread entry in the SQLite store at `DATABASE_PATH` (default `data/app.db`) through the shipped persistence layer and writes the new id. Exit codes: 0 success, 1 store failure, 2 usage error, 3 invalid title.

Checks run:
- `.venv/bin/python -m pytest -q` in the application directory: 19 passed.
- The 9 declared programmatic acceptance criteria, executed by a local runner that extracts them from the spec: 9 passed, 0 failed.

Not run: the persistence library's own shipped tests, which belong to Drydock.

BLOCKERS:
- `COMPASS.md` is missing, so no write-authorization guardrail was available. All writes stayed inside the application directory.

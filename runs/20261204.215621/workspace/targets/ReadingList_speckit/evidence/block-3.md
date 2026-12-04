# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 4396
- execution id: 20261204.220612.114Z-a908c7df

## Stories built
- 001-reading-list US2: Mark entries read and list them (001-reading-list-us2) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 972)
- implements: speckit/001-reading-list-us2.md (SP 2024)
- context: specs/001-reading-list/spec.md (SP 793)
- context: specs/001-reading-list/plan.md (SP 196)
- context: specs/001-reading-list/data-model.md (SP 174)
- context: .specify/memory/constitution.md (SP 168)

## Build directory changes
- data/app.db-shm
- data/app.db-wal
- readinglist.py
- tests/test_readinglist.py

## Pre-build acceptance observation
- RED: 37be2419-8ddc-5d52-bcbb-110e8df20184 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify scenario `001-reading-list-us2-s1`: entries added in earlier invocations persist, `read 2` marks Emma read, and a later process lists both entries exactly.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      marked = CompletedProcess(args=['/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b527144… (+134 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "37be2419-8ddc-5d52-bcbb-110e8df20184.py", line 21, in <module>
        assert marked.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): b5e03659-2eae-5b02-a8f0-8bd2e3cbf3f6 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify scenario `001-reading-list-us2-s2`: listing an empty store writes no output and exits successfully.>
  return code: 0
- RED: f4e9142a-b3fb-5593-be07-b5a7fc058e83 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify scenario `001-reading-list-us2-s3` and FR-003: reading an ID with no entry exits 4 and writes no standard output.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b527144… (+134 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f4e9142a-b3fb-5593-be07-b5a7fc058e83.py", line 15, in <module>
        assert result.returncode == 4
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 95cec0da-dc6b-5a33-9fcd-abbb4d0892c9 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-003: a `read` ID that is not a base-10 integer exits 2 with empty standard output.>
  return code: 0
- RED: dc3235e1-c10f-552d-bc36-2db9b58c9bc7 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-003: marking an already-read entry read again succeeds and writes nothing.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      first = CompletedProcess(args=['/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python', '/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b527144… (+134 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "dc3235e1-c10f-552d-bc36-2db9b58c9bc7.py", line 20, in <module>
        assert first.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): a7106c79-42f2-59b4-951a-b396f453ac7c (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-004 and FR-005: listing orders entries by ascending ID and preserves UTF-8 title bytes with LF line endings.>
  return code: 0
- GREEN (prepassed): aba2d4c7-6068-5cdb-8704-f11246e24c96 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-006: an unknown subcommand and a wrong number of arguments exit 2 with empty standard output.>
  return code: 0
- GREEN (prepassed): 3988e3a7-9f65-5a53-b148-21e09efe83f3 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-001: titles containing a tab or newline exit 3 with empty standard output and are not stored.>
  return code: 0

## Post-build programmatic acceptance
- PASS: 37be2419-8ddc-5d52-bcbb-110e8df20184 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify scenario `001-reading-list-us2-s1`: entries added in earlier invocations persist, `read 2` marks Emma read, and a later process lists both entries exactly.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b5e03659-2eae-5b02-a8f0-8bd2e3cbf3f6 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify scenario `001-reading-list-us2-s2`: listing an empty store writes no output and exits successfully.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f4e9142a-b3fb-5593-be07-b5a7fc058e83 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify scenario `001-reading-list-us2-s3` and FR-003: reading an ID with no entry exits 4 and writes no standard output.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 95cec0da-dc6b-5a33-9fcd-abbb4d0892c9 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-003: a `read` ID that is not a base-10 integer exits 2 with empty standard output.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: dc3235e1-c10f-552d-bc36-2db9b58c9bc7 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-003: marking an already-read entry read again succeeds and writes nothing.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a7106c79-42f2-59b4-951a-b396f453ac7c (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-004 and FR-005: listing orders entries by ascending ID and preserves UTF-8 title bytes with LF line endings.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: aba2d4c7-6068-5cdb-8704-f11246e24c96 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-006: an unknown subcommand and a wrong number of arguments exit 2 with empty standard output.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 3988e3a7-9f65-5a53-b148-21e09efe83f3 (speckit/001-reading-list-us2.md)
  intent: <Intent: Verify FR-001: titles containing a tab or newline exit 3 with empty standard output and are not stored.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- readinglist.py
- tests/test_readinglist.py

SUMMARY:
Implemented `read ID` with base-10 ID validation, persistent status updates, success for repeated reads, and exit code 4 for missing entries. Added tests for read behavior and corrected an outdated test that treated `read 1` as an invalid command. `pytest -q` passed: 20 tests.

BLOCKERS:
- The referenced COMPASS.md was missing; the target MANIFEST identified the US2 implementation scope.

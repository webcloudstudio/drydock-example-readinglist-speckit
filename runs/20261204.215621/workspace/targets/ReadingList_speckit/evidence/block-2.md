# Evidence: Block 2 · Service (block-2)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 4604
- execution id: 20261204.220400.511Z-f20eb345

## Stories built
- 001-reading-list US1: Add titles to the reading list (001-reading-list-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 972)
- implements: speckit/001-reading-list-us1.md (SP 2200)
- context: specs/001-reading-list/spec.md (SP 793)
- context: specs/001-reading-list/plan.md (SP 196)
- context: specs/001-reading-list/data-model.md (SP 174)
- context: .specify/memory/constitution.md (SP 168)

## Build directory changes
- .drydock-tests/.gitignore
- data/app.db-shm
- data/app.db-wal
- pyproject.toml
- readinglist.py
- schema.sql
- tests/test_readinglist.py
- uv.lock

## Pre-build acceptance observation
- RED: 240e12f5-d785-546f-b0d4-c9b4ab84d7d8 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures scenario `001-reading-list-us1-s1`: adding a title to an empty store prints its new id, with no diagnostics and exit code 0.>
  return code: 1
- RED: 164b924b-7c84-5e3d-9b03-4ee071366ae4 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures scenario `001-reading-list-us1-s2`: leading and trailing spaces are stripped, the next id is returned, and the stored title is `Emma`.>
  return code: 1
- RED: 529b7de0-8c13-5513-9a90-35506c9142cf (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures scenario `001-reading-list-us1-s3` and `FR-001`: an all-space title exits 3, prints nothing, and inserts no entry.>
  return code: 1
- RED: 36157835-241b-584f-9631-4cefefb74020 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-001`: a title containing a tab or newline is rejected with exit 3, empty standard output, and no stored entry.>
  return code: 1
- RED: d42f3e95-9530-5480-9d8d-2a32f2329dba (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-002`: ids ascend in insertion order and are not reused after an entry is removed from storage.>
  return code: 1
- RED: be316b72-982a-56f6-adf0-330862ab9741 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-005`: titles round-trip byte-exactly as UTF-8 and output lines use LF endings.>
  return code: 1
- RED: 1f9279a5-a1e7-5579-bf7c-fc8aae4ee296 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-006`: a missing or unknown subcommand and an incorrect argument count exit 2 with empty standard output and diagnostics on standard error.>
  return code: 1
- RED: de3450d6-631b-5b5b-8736-2a44a1a0e8e5 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-007` and `SC-001`: entries persist between invocations with their original id, status, and title.>
  return code: 1

## Post-build programmatic acceptance
- PASS: 240e12f5-d785-546f-b0d4-c9b4ab84d7d8 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures scenario `001-reading-list-us1-s1`: adding a title to an empty store prints its new id, with no diagnostics and exit code 0.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 164b924b-7c84-5e3d-9b03-4ee071366ae4 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures scenario `001-reading-list-us1-s2`: leading and trailing spaces are stripped, the next id is returned, and the stored title is `Emma`.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 529b7de0-8c13-5513-9a90-35506c9142cf (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures scenario `001-reading-list-us1-s3` and `FR-001`: an all-space title exits 3, prints nothing, and inserts no entry.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 36157835-241b-584f-9631-4cefefb74020 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-001`: a title containing a tab or newline is rejected with exit 3, empty standard output, and no stored entry.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d42f3e95-9530-5480-9d8d-2a32f2329dba (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-002`: ids ascend in insertion order and are not reused after an entry is removed from storage.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: be316b72-982a-56f6-adf0-330862ab9741 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-005`: titles round-trip byte-exactly as UTF-8 and output lines use LF endings.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 1f9279a5-a1e7-5579-bf7c-fc8aae4ee296 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-006`: a missing or unknown subcommand and an incorrect argument count exit 2 with empty standard output and diagnostics on standard error.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: de3450d6-631b-5b5b-8736-2a44a1a0e8e5 (speckit/001-reading-list-us1.md)
  intent: <Intent: Measures `FR-007` and `SC-001`: entries persist between invocations with their original id, status, and title.>
  target interpreter: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.215621/build/.drydock-candidates/f3f4e870-b26c-471b-a91d-36a1955087b1/2e391d4f-037f-4e7c-8470-b1b5271441fc/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
<blueprint-decisions>
[{"spec":"001-reading-list-us1.md","severity":"Material","subject":"Fresh-store setup and non-reused IDs","decision":"I initialize the generated schema when the CLI runs and changed SQLite’s table definition to use AUTOINCREMENT. The acceptance checks invoke the CLI against a fresh database and require deleted IDs not to be reused; the supplied schema did not meet those expectations."}]
</blueprint-decisions>

RESULT: SUCCESS

FILES CHANGED:
- readinglist.py
- tests/test_readinglist.py
- pyproject.toml
- uv.lock
- schema.sql

SUMMARY:
Implemented US1 add and list behavior, including title validation, UTF-8/LF output, persistence, and increasing IDs. `pytest -q` passed: 12 tests. `uv lock` completed successfully.

BLOCKERS:
- `COMPASS.md` and `MANIFEST.md` were absent from the workspace.

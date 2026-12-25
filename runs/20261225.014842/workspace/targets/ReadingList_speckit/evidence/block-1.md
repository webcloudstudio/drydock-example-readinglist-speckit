# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 3040
- execution id: -

## Stories built
- Database (database) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- implements: python.md (SP 1735)
- implements: DATABASE.md (SP 1281)

## Pre-build acceptance observation
- RED: 115c25a4-d138-53e6-889f-98c72709f7d4 (DATABASE.md)
  intent: Inserting an entry returns its integer id.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 58e2bae3-b4da-50eb-84db-325fe4b67924 (DATABASE.md)
  intent: Marking an entry read by id returns the updated row with status "read" and unchanged id and title.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 339214c4-2d8c-5d12-9f9f-3720a97a24a6 (DATABASE.md)
  intent: Listing entries returns a list of rows that includes the inserted entry, ordered by id ascending.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: 115c25a4-d138-53e6-889f-98c72709f7d4 (DATABASE.md)
  intent: Inserting an entry returns its integer id.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not requested
  return code: 0
- PASS: 58e2bae3-b4da-50eb-84db-325fe4b67924 (DATABASE.md)
  intent: Marking an entry read by id returns the updated row with status "read" and unchanged id and title.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not requested
  return code: 0
- PASS: 339214c4-2d8c-5d12-9f9f-3720a97a24a6 (DATABASE.md)
  intent: Listing entries returns a list of rows that includes the inserted entry, ordered by id ascending.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)

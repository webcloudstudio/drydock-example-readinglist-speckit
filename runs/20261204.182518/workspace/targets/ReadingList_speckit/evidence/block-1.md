# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 3085
- execution id: -

## Stories built
- Database (database) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- implements: python.md (SP 1735)
- implements: DATABASE.md (SP 1326)

## Pre-build acceptance observation
- RED: f87aa6d6-0cbc-521b-83fc-c3bbb96f46cb (DATABASE.md)
  intent: Creating an entry returns an integer id.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 1d712d42-8caf-50d9-9fcb-48ad2006630f (DATABASE.md)
  intent: Marking an entry read by id returns the row with the given id and title unchanged and status read.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 3ae7cd85-60d9-5aaf-a32a-c15c543f4a14 (DATABASE.md)
  intent: Listing returns all entries ordered by id ascending, and a new entry reads back with status unread.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: f87aa6d6-0cbc-521b-83fc-c3bbb96f46cb (DATABASE.md)
  intent: Creating an entry returns an integer id.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 0
- PASS: 1d712d42-8caf-50d9-9fcb-48ad2006630f (DATABASE.md)
  intent: Marking an entry read by id returns the row with the given id and title unchanged and status read.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 0
- PASS: 3ae7cd85-60d9-5aaf-a32a-c15c543f4a14 (DATABASE.md)
  intent: Listing returns all entries ordered by id ascending, and a new entry reads back with status unread.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)

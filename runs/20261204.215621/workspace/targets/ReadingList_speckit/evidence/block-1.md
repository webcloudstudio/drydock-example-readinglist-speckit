# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 1926
- execution id: -

## Stories built
- Database (database) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- implements: python.md (SP 1132)
- implements: DATABASE.md (SP 778)

## Pre-build acceptance observation
- RED: d1faa661-47eb-5573-9763-bdc8abc94d1a (DATABASE.md)
  intent: Insert an entry and return its stored row.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: af8253d9-9c50-5f90-b906-65250d86f62e (DATABASE.md)
  intent: Mark an entry read by id and return its stored row.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 231a1ffd-f6df-53e7-8098-d115eb0548a7 (DATABASE.md)
  intent: List entries in ascending id order.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: d1faa661-47eb-5573-9763-bdc8abc94d1a (DATABASE.md)
  intent: Insert an entry and return its stored row.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 0
- PASS: af8253d9-9c50-5f90-b906-65250d86f62e (DATABASE.md)
  intent: Mark an entry read by id and return its stored row.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 0
- PASS: 231a1ffd-f6df-53e7-8098-d115eb0548a7 (DATABASE.md)
  intent: List entries in ascending id order.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 0

## Build summary
(no summary returned)

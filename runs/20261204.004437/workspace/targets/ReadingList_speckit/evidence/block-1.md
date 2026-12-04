# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-12-03
- resulting state: closed/failed
- story points (combined assembled cost): 3050
- execution id: -

## Stories built
- Database (database) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- implements: python.md (SP 1735)
- implements: DATABASE.md (SP 1291)

## Pre-build acceptance observation
- RED: f3906749-8743-595d-a6d5-74ad21234c37 (DATABASE.md)
  intent: `entries.create` inserts a title, returns an integer id, and assigns ids in ascending insertion order.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 3d8fac3b-07af-5fdc-bd87-11ac737de68a (DATABASE.md)
  intent: `entries.mark_read` sets the status of the entry with the given id to `read` and returns that entry.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.
- RED: 8b38adab-9488-52a6-8fc6-d3990f36279e (DATABASE.md)
  intent: `entries.list` returns all entries ordered by id ascending, with titles stored stripped and new entries unread.
  error: foundation not built: `persistence` is the package the database foundation (postgres.md, sqlite.md) builds, and the build directory has no `persistence/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- FAIL: f3906749-8743-595d-a6d5-74ad21234c37 (DATABASE.md)
  intent: `entries.create` inserts a title, returns an integer id, and assigns ids in ascending insertion order.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 1
  stderr:
    --- drydock: values at failure ---
      first = EntryId(id=1)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f3906749-8743-595d-a6d5-74ad21234c37.py", line 6, in <module>
        assert isinstance(first, int)
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- FAIL: 3d8fac3b-07af-5fdc-bd87-11ac737de68a (DATABASE.md)
  intent: `entries.mark_read` sets the status of the entry with the given id to `read` and returns that entry.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 1
  stderr:
    --- drydock: values at failure ---
      operation = Operation(identifier='FEATURE-ENTRY-002', table='entries', verb='update', inputs=('id', 'status'), row=<class 'persistence.schema.Entry'>, columns=('id', 'title', 'status'), match=('id',), name='mark_read', compare=(), order=())
    --- drydock: end values ---
    Traceback (most recent call last):
      File "/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/build/.drydock-candidates/4847d1f9-cfe6-4d0b-902b-ecb98ce1a47c/957a9d89-d913-4f6e-b5c4-2c5dc7a0183a/application/persistence/db.py", line 479, in run
        result = self._dispatch(operation, cursor, names, values)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/build/.drydock-candidates/4847d1f9-cfe6-4d0b-902b-ecb98ce1a47c/957a9d89-d913-4f6e-b5c4-2c5dc7a0183a/application/persistence/db.py", line 544, in _dispatch
        cursor.execute(self._driver.update(table, assigned, match, operation.compare), ordered)
    sqlite3.ProgrammingError: Error binding parameter 2: type 'EntryId' is not supported
    
    The above exception was the direct cause of the following exception:
    
    Traceback (most recent call last):
      File "3d8fac3b-07af-5fdc-bd87-11ac737de68a.py", line 5, in <module>
        result = db.entries.mark_read(id=entry_id, status="read")
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/build/.drydock-candidates/4847d1f9-cfe6-4d0b-902b-ecb98ce1a47c/957a9d89-d913-4f6e-b5c4-2c5dc7a0183a/application/persistence/db.py", line 271, in <lambda>
        return lambda **arguments: self._database.run(operation, arguments)
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/build/.drydock-candidates/4847d1f9-cfe6-4d0b-902b-ecb98ce1a47c/957a9d89-d913-4f6e-b5c4-2c5dc7a0183a/application/persistence/db.py", line 487, in run
        raise PersistenceError(f"{operation.identifier} failed: {exc}") from exc
    persistence.db.PersistenceError: FEATURE-ENTRY-002 failed: Error binding parameter 2: type 'EntryId' is not supported
- UNVERIFIED: 8b38adab-9488-52a6-8fc6-d3990f36279e (DATABASE.md)
  intent: `entries.list` returns all entries ordered by id ascending, with titles stored stripped and new entries unread.
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not requested
  return code: 1
  error: malformed check: the assertion itself raised TypeError ('Entry' object is not subscriptable) in its own frame, before reaching the code under test. No implementation can satisfy it. Each check runs as its own script in its own process, so a name bound by another check is not in scope. Repair the assertion in the Blueprint specification.
  stderr:
    --- drydock: values at failure ---
      rows = [Entry(id=1, title='  Walden  ', status='unread')]
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8b38adab-9488-52a6-8fc6-d3990f36279e.py", line 6, in <module>
        ids = [row["id"] for row in rows]
               ~~~^^^^^^
    TypeError: 'Entry' object is not subscriptable

## Failure
- summary: programmatic acceptance failed: f3906749-8743-595d-a6d5-74ad21234c37, 3d8fac3b-07af-5fdc-bd87-11ac737de68a
- detail:
    Block "Block 1 · Foundational" [block-1] failed its acceptance criteria.
      Story "Database" [database] does not meet its own acceptance criteria:
        - AC f3906749-8743-595d-a6d5-74ad21234c37 — `entries.create` inserts a title, returns an integer id, and assigns ids in ascending insertion order.
            assertion: assert isinstance(first, int) → AssertionError
            raised at: f3906749-8743-595d-a6d5-74ad21234c37.py:6
            process exit code: 1
            values at failure:
              first = EntryId(id=1)
            check stderr:
              Traceback (most recent call last):
                File "f3906749-8743-595d-a6d5-74ad21234c37.py", line 6, in <module>
                  assert isinstance(first, int)
                         ^^^^^^^^^^^^^^^^^^^^^^
              AssertionError
        - AC 3d8fac3b-07af-5fdc-bd87-11ac737de68a — `entries.mark_read` sets the status of the entry with the given id to `read` and returns that entry.
            assertion: persistence.db.PersistenceError: FEATURE-ENTRY-002 failed: Error binding parameter 2: type 'EntryId' is not supported
            raised at: db.py:487
            process exit code: 1
            error: persistence.db.PersistenceError: FEATURE-ENTRY-002 failed: Error binding parameter 2: type 'EntryId' is not supported
            values at failure:
              operation = Operation(identifier='FEATURE-ENTRY-002', table='entries', verb='update', inputs=('id', 'status'), row=<class 'persistence.schema.Entry'>, columns=('id', 'title', 'status'), match=('id',), name='mark_read', compare=(), order=())
            check stderr:
              Traceback (most recent call last):
                File "/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/build/.drydock-candidates/4847d1f9-cfe6-4d0b-902b-ecb98ce1a47c/957a9d89-d913-4f6e-b5c4-2c5dc7a0183a/application/persistence/db.py", line 479, in run
                  result = self._dispatch(operation, cursor, names, values)
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                File "/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/build/.drydock-candidates/4847d1f9-cfe6-4d0b-902b-ecb98ce1a47c/957a9d89-d913-4f6e-b5c4-2c5dc7a0183a/application/persistence/db.py", line 544, in _dispatch
                  cursor.execute(self._driver.update(table, assigned, match, operation.compare), ordered)
              sqlite3.ProgrammingError: Error binding parameter 2: type 'EntryId' is not supported
              The above exception was the direct cause of the following exception:
              Traceback (most recent call last):
                File "3d8fac3b-07af-5fdc-bd87-11ac737de68a.py", line 5, in <module>
                  result = db.entries.mark_read(id=entry_id, status="read")
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                File "/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/build/.drydock-candidates/4847d1f9-cfe6-4d0b-902b-ecb98ce1a47c/957a9d89-d913-4f6e-b5c4-2c5dc7a0183a/application/persistence/db.py", line 271, in <lambda>
                  return lambda **arguments: self._database.run(operation, arguments)
                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                File "/home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/build/.drydock-candidates/4847d1f9-cfe6-4d0b-902b-ecb98ce1a47c/957a9d89-d913-4f6e-b5c4-2c5dc7a0183a/application/persistence/db.py", line 487, in run
                  raise PersistenceError(f"{operation.identifier} failed: {exc}") from exc
              persistence.db.PersistenceError: FEATURE-ENTRY-002 failed: Error binding parameter 2: type 'EntryId' is not supported

## Build summary
(no summary returned)

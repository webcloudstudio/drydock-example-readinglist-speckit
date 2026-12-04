# BIG ERRORS — action required

- Command: `build`
- Phase: build step
- State: Failed
- Timestamp: 2026-12-04T00:47:04+00:00
- Execution ID: -
- Challenge Execution ID: -
- Classification: programmatic acceptance failed: f3906749-8743-595d-a6d5-74ad21234c37, 3d8fac3b-07af-5fdc-bd87-11ac737de68a
- Evidence / logs: /home/barlo/projects/drydock/uat/ReadingList_speckit/runs/20261204.004437/workspace/targets/ReadingList_speckit/evidence/block-1.md

## Diagnostic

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
… (26 more lines truncated)

## Recovery

Run: drydock build ReadingList_speckit
  to continue the build. This story resumes where it left off and is retried against the checks it failed.

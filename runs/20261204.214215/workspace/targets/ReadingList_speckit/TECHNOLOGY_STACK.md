# Technology Stack

**Approved:** 2026-12-04

Technology decisions of record for this Target. One row per technology, naming the
Rigging best-practice file that governs building it.

A `—` in the Rigging column means no Rigging guidance exists for that
technology; the builder applies general best practice instead. Adding a row never
requires a matching Rigging file.

`drydock analyze` proposes this file once. It is owned by the Commander thereafter and
is never overwritten. `drydock plan` reads it to assign per-story `stack:` guidance.

| Technology | Rigging | Notes |
|---|---|---|
| Python | python.md |  |
| SQLite | sqlite.md |  |

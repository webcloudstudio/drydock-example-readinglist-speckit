# Scorecard: ReadingList_speckit

## Specification

> **NOT YET RUN**
> drydock score spec ReadingList_speckit

## Acceptance

> **PASSED**
> drydock score ac ReadingList_speckit · 2026-12-04T22:07:41.167+00:00

PASS 14   FAIL 0   UNVERIFIED 0   PREPASSED 5   (19 AC total)

## Build

> **RECORDED**
> drydock score build ReadingList_speckit

Blocks: 3   Repaired: 0   Failed: 0
Tokens: 907,928 (cached 813,312, output 7,699)   Cache hit rate: 90.3%

## Release

> **RELEASED**
> drydock score release ReadingList_speckit · 2026-12-04T22:08:17.559+00:00

- Verdict: PASSED

ReadingList_speckit: PASSED — 8 of 8

  001-reading-list/FR-001  MET       readinglist.py:17-30; probe: trimmed Café 📚 returned b'1\n'; invalid titles returned 3 with b'' stdout
  001-reading-list/FR-002  MET       schema.sql:2 defines an AUTOINCREMENT primary key; probe: additions returned ids 1 and 2; SQLite rows had ids 1 and 2
  001-reading-list/FR-003  MET       readinglist.py:38-53; probe: read 1 and repeat returned 0 with empty stdout; read 90 returned 4; read 1x returned 2
  001-reading-list/FR-004  MET       readinglist.py:30-37; probe: empty list returned b''; populated output was b'1\tread\tCaf\xc3\xa9 \xf0\x9f\x93\x9a\n2\tunread\tSecond\n'
  001-reading-list/FR-005  MET       readinglist.py:36-37 writes UTF-8 bytes; probe: Café 📚 listed as UTF-8 bytes ending in 0x0a
  001-reading-list/FR-006  MET       readinglist.py:14-16 and 54-55; probe: no arguments, unknown command, and wrong argument counts each returned 2 with empty stdout
  001-reading-list/FR-007  MET       readinglist.py:17-18 selects the configured database path; persistence/sqlite.py:43-48 opens the persistent file path; probe: separate invocations added and read entries from the same SQLite file
  001-reading-list/SC-001  MET       probe: after separate add and read invocations, list returned id 1 as read with its original title and id 2 as unread

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-reading-list/FR-001 | behavioral | `add TITLE` stores a new `unread` entry whose title is TITLE stripped of leading and trailing whitespace and writes its id followed by a newline. A title that is empty after stripping, or that contains a tab or newline, exits 3 with empty standard output and stores nothing. | MET | readinglist.py:17-30; probe: trimmed Café 📚 returned b'1\n'; invalid titles returned 3 with b'' stdout |
| 001-reading-list/FR-002 | behavioral | Entry ids are assigned ascending from 1 in insertion order and are never reused or renumbered. | MET | schema.sql:2 defines an AUTOINCREMENT primary key; probe: additions returned ids 1 and 2; SQLite rows had ids 1 and 2 |
| 001-reading-list/FR-003 | behavioral | `read ID` marks the entry `read`, writes nothing and exits 0. Marking a `read` entry again also exits 0. An ID with no entry exits 4 with empty standard output. An ID that is not a base-10 integer exits 2. | MET | readinglist.py:38-53; probe: read 1 and repeat returned 0 with empty stdout; read 90 returned 4; read 1x returned 2 |
| 001-reading-list/FR-004 | behavioral | `list` writes one line per entry, ordered by id ascending: id, a tab, `unread` or `read`, a tab, the title, then a newline. An empty store writes nothing. The exit code is 0. | MET | readinglist.py:30-37; probe: empty list returned b''; populated output was b'1\tread\tCaf\xc3\xa9 \xf0\x9f\x93\x9a\n2\tunread\tSecond\n' |
| 001-reading-list/FR-005 | behavioral | Output is UTF-8 with LF line endings. Titles round-trip byte-exactly as UTF-8. | MET | readinglist.py:36-37 writes UTF-8 bytes; probe: Café 📚 listed as UTF-8 bytes ending in 0x0a |
| 001-reading-list/FR-006 | behavioral | A missing or unknown subcommand, or a wrong number of arguments, exits 2 with empty standard output. Diagnostics go to standard error. | MET | readinglist.py:14-16 and 54-55; probe: no arguments, unknown command, and wrong argument counts each returned 2 with empty stdout |
| 001-reading-list/FR-007 | behavioral | Entries persist in the SQLite database file between invocations and across application rebuilds. | MET | readinglist.py:17-18 selects the configured database path; persistence/sqlite.py:43-48 opens the persistent file path; probe: separate invocations added and read entries from the same SQLite file |
| 001-reading-list/SC-001 | outcome | Every entry added by an earlier invocation appears in a later `list` with its original id, status and title. | MET | probe: after separate add and read invocations, list returned id 1 as read with its original title and id 2 as unread |

**Material decisions:**

- Applied without review: Require dependency metadata and lockfile for block 2 — 

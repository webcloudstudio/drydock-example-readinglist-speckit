# Scorecard: ReadingList_speckit

## Specification

> **NOT YET RUN**
> drydock score spec ReadingList_speckit

## Acceptance

> **PASSED**
> drydock score ac ReadingList_speckit · 2026-12-04T18:31:45.940+00:00

PASS 20   FAIL 0   UNVERIFIED 0   PREPASSED 0   (20 AC total)

## Build

> **RECORDED**
> drydock score build ReadingList_speckit

Blocks: 3   Repaired: 0   Failed: 0
Tokens: 1,235,305 (cached 1,198,583, output 36,664)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release ReadingList_speckit · 2026-12-04T18:32:23.742+00:00

- Verdict: PASSED

ReadingList_speckit: PASSED — 8 of 8

  001-reading-list/FR-001  MET       readinglist.py:normalise_title strips input and returns None for empty or tab/CR/LF titles; main() maps ValueError to EXIT_INVALID_TITLE=3 before any write; probe: add '  Dune  ' -> rc 0, stdout b'1\n'; probe: add '\t \n' -> rc 3, stdout empty; probe: add 'a\tb' and 'a\nb' -> rc 3, stdout empty; probe: list after the rejected adds shows only the one stored entry, 'Dune', unread
  001-reading-list/FR-002  MET       schema.sql: id INTEGER PRIMARY KEY (SQLite rowid assignment, no reuse of max-deleted ids since there is no delete path); probe: successive adds returned 1, 3, 4 across separate processes; ids in list unchanged after read
  001-reading-list/FR-003  MET       readinglist.py:parse_id uses fullmatch of [+-]?[0-9]+; non-matches return EXIT_USAGE=2; probe: read 2 -> rc 0, stdout empty; read 2 again -> rc 0; probe: read 99 -> rc 4, stdout empty, diagnostic on stderr; probe: read 'abc' and read '1.5' -> rc 2; probe: list afterwards shows entry 2 as 'read'
  001-reading-list/FR-004  MET       readinglist.py:list_entries formats f"{id}\t{status}\t{title}\n" and entries are ordered via schema.py Operation order=(('id','asc'),); probe: exact stdout b'1\tunread\tDune\n2\tunread\t...\n3\tunread\tThird\n' matched; probe: list on a fresh empty store -> rc 0, stdout empty
  001-reading-list/FR-005  MET       readinglist.py:_write_stdout encodes text as utf-8 to sys.stdout.buffer; probe: title 'Émile – 日本語' listed with exact UTF-8 bytes c3 89 ... and no CRLF
  001-reading-list/FR-006  MET       readinglist.py:main falls through to print(USAGE, file=sys.stderr) and return EXIT_USAGE=2; probe: no args -> rc 2, stdout empty, usage on stderr; probe: 'frobnicate', 'add' with no title, 'add a b', 'list x' -> rc 2, stdout empty
  001-reading-list/FR-007  MET       persistence/__init__.py:initialize_database runs CREATE TABLE IF NOT EXISTS from schema.sql and documents that existing data is preserved; persistence/sqlite.py opens the file path from DATABASE_PATH with a WAL journal; probe: the store file exists on disk after adds; entries added in earlier processes were present in later list calls; Rebuild persistence is inferred from the fact that initialization runs on every invocation; no rebuild was performed.
  001-reading-list/SC-001  MET       probe: final list contained '1 unread Dune', '2 read Émile – 日本語', '3 unread Third', '4 unread Fourth' after several intervening processes; governed gate 'full' PASS (10/10 baseline checks), which is a separate check and was not relied on for this verdict

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-reading-list/FR-001 | behavioral | `add TITLE` stores a new `unread` entry whose title is TITLE stripped of leading and trailing whitespace and writes its id followed by a newline. A title that is empty after stripping, or that contains a tab or newline, exits 3 with empty standard output and stores nothing. | MET | readinglist.py:normalise_title strips input and returns None for empty or tab/CR/LF titles; main() maps ValueError to EXIT_INVALID_TITLE=3 before any write; probe: add '  Dune  ' -> rc 0, stdout b'1\n'; probe: add '\t \n' -> rc 3, stdout empty; probe: add 'a\tb' and 'a\nb' -> rc 3, stdout empty; probe: list after the rejected adds shows only the one stored entry, 'Dune', unread |
| 001-reading-list/FR-002 | behavioral | Entry ids are assigned ascending from 1 in insertion order and are never reused or renumbered. | MET | schema.sql: id INTEGER PRIMARY KEY (SQLite rowid assignment, no reuse of max-deleted ids since there is no delete path); probe: successive adds returned 1, 3, 4 across separate processes; ids in list unchanged after read |
| 001-reading-list/FR-003 | behavioral | `read ID` marks the entry `read`, writes nothing and exits 0. Marking a `read` entry again also exits 0. An ID with no entry exits 4 with empty standard output. An ID that is not a base-10 integer exits 2. | MET | readinglist.py:parse_id uses fullmatch of [+-]?[0-9]+; non-matches return EXIT_USAGE=2; probe: read 2 -> rc 0, stdout empty; read 2 again -> rc 0; probe: read 99 -> rc 4, stdout empty, diagnostic on stderr; probe: read 'abc' and read '1.5' -> rc 2; probe: list afterwards shows entry 2 as 'read' |
| 001-reading-list/FR-004 | behavioral | `list` writes one line per entry, ordered by id ascending: id, a tab, `unread` or `read`, a tab, the title, then a newline. An empty store writes nothing. The exit code is 0. | MET | readinglist.py:list_entries formats f"{id}\t{status}\t{title}\n" and entries are ordered via schema.py Operation order=(('id','asc'),); probe: exact stdout b'1\tunread\tDune\n2\tunread\t...\n3\tunread\tThird\n' matched; probe: list on a fresh empty store -> rc 0, stdout empty |
| 001-reading-list/FR-005 | behavioral | Output is UTF-8 with LF line endings. Titles round-trip byte-exactly as UTF-8. | MET | readinglist.py:_write_stdout encodes text as utf-8 to sys.stdout.buffer; probe: title 'Émile – 日本語' listed with exact UTF-8 bytes c3 89 ... and no CRLF |
| 001-reading-list/FR-006 | behavioral | A missing or unknown subcommand, or a wrong number of arguments, exits 2 with empty standard output. Diagnostics go to standard error. | MET | readinglist.py:main falls through to print(USAGE, file=sys.stderr) and return EXIT_USAGE=2; probe: no args -> rc 2, stdout empty, usage on stderr; probe: 'frobnicate', 'add' with no title, 'add a b', 'list x' -> rc 2, stdout empty |
| 001-reading-list/FR-007 | behavioral | Entries persist in the SQLite database file between invocations and across application rebuilds. | MET | persistence/__init__.py:initialize_database runs CREATE TABLE IF NOT EXISTS from schema.sql and documents that existing data is preserved; persistence/sqlite.py opens the file path from DATABASE_PATH with a WAL journal; probe: the store file exists on disk after adds; entries added in earlier processes were present in later list calls; Rebuild persistence is inferred from the fact that initialization runs on every invocation; no rebuild was performed. |
| 001-reading-list/SC-001 | outcome | Every entry added by an earlier invocation appears in a later `list` with its original id, status and title. | MET | probe: final list contained '1 unread Dune', '2 read Émile – 日本語', '3 unread Third', '4 unread Fourth' after several intervening processes; governed gate 'full' PASS (10/10 baseline checks), which is a separate check and was not relied on for this verdict |

**Ranked improvements:**
1. Commit the spec at specs/001-reading-list/spec.md. The spec is absent from the build tree, so the criteria cannot be traced to a file here.
2. Add a committed test that runs the CLI in a subprocess for each FR, so these behaviours are checked by a gate rather than only by an ad-hoc probe.
3. Decide whether a carriage return in a title should be rejected. The code rejects \r, but the criterion names only tab and newline. Either document it in the spec or drop it from the check.

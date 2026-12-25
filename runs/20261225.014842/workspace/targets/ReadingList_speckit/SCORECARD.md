# Scorecard: ReadingList_speckit

## Specification

> **NOT YET RUN**
> drydock score spec ReadingList_speckit

## Acceptance

> **PASSED**
> drydock score ac ReadingList_speckit · 2026-12-25T01:54:43.856+00:00

PASS 19   FAIL 0   UNVERIFIED 0   PREPASSED 1   (20 AC total)

## Build

> **RECORDED**
> drydock score build ReadingList_speckit

Blocks: 3   Repaired: 0   Failed: 0
Tokens: 1,088,040 (cached 1,050,102, output 37,878)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release ReadingList_speckit · 2026-12-25T01:55:24.678+00:00

- Verdict: PASSED

ReadingList_speckit: PASSED — 8 of 8

  001-reading-list/FR-001  MET       readinglist.py: normalize_title strips input and returns None for empty or tab/CR/LF titles; add_title returns EXIT_INVALID_TITLE (3) before opening the store; probe: add '  Dune  ' -> rc=0 stdout b'1\n'; probe: add '', '   ', 'A\tB', 'A\nB' -> rc=3, stdout b''; probe: list after the rejects showed only '1\tunread\tDune' (nothing stored)
  001-reading-list/FR-002  MET       schema.sql: id INTEGER PRIMARY KEY (rowid assignment, no reuse of deleted ids; no delete operation exists in persistence/schema.py); probe: add 'Emma' -> b'2\n'; add 'Persuasion' after read 1 -> b'3\n'; probe: add after rejected titles -> b'1\n' on fresh store, no gap
  001-reading-list/FR-003  MET       readinglist.py: mark_read returns EXIT_NOT_FOUND (4) when the update yields None; parse_entry_id raises ArgumentTypeError for non-base-10 input (argparse exit 2); persistence/schema.py: mark_read is an 'update' operation matched on id, status='read'; probe: read 1 twice -> rc=0, stdout b''; probe: read 999 -> rc=4, stdout b''; probe: read 'abc' and read '1.5' -> rc=2
  001-reading-list/FR-004  MET       readinglist.py: list_entries formats f"{entry.id}\t{entry.status}\t{entry.title}\n"; schema.py list operation has order=(('id','asc'),); probe: list -> b'1\tread\tDune\n2\tunread\tEmma\n3\tunread\tPersuasion\n' rc=0; probe: list on a nonexistent store path -> rc=0, stdout b''
  001-reading-list/FR-005  MET       readinglist.py: _write_stdout writes text.encode('utf-8') to sys.stdout.buffer; probe: add 'Ärger ☃ 日本語' -> id 4; list contained b'4\tunread\t\xc3\x84rger \xe2\x98\x83 \xe6\x97\xa5\xe6\x9c\xac\xe8\xaa\x9e\n' and no b'\r'
  001-reading-list/FR-006  MET       readinglist.py: build_parser uses argparse with required=True subcommands and fixed positional arguments; argparse errors exit 2 to stderr; probe: () , ('bogus',), ('add',), ('add','a','b'), ('list','x'), ('read',), ('read','1','2') -> rc=2, stdout b'', non-empty stderr
  001-reading-list/FR-007  MET       readinglist.py: _open_store calls persistence.initialize_database on every command (path from DATABASE_PATH); persistence/__init__.py: initialize_database runs CREATE TABLE IF NOT EXISTS via schema.sql and its docstring states existing data is preserved; sqlite.py: connection to a file path with WAL journal mode; probe: entries 1-4 created in earlier invocations were still listed after add of 'Survives' and 'After reinit'
  001-reading-list/SC-001  MET       probe: after adds in separate subprocess invocations, list returned '2\tunread\tEmma', '3\tunread\tPersuasion', '4\tunread\tÄrger…' with ids and status unchanged, and '1\tread\tDune' after its read; probe: final list of 6 entries matched the earlier ids, statuses and titles

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-reading-list/FR-001 | behavioral | `add TITLE` stores a new `unread` entry whose title is TITLE stripped of leading and trailing whitespace and writes its id followed by a newline. A title that is empty after stripping, or that contains a tab or newline, exits 3 with empty standard output and stores nothing. | MET | readinglist.py: normalize_title strips input and returns None for empty or tab/CR/LF titles; add_title returns EXIT_INVALID_TITLE (3) before opening the store; probe: add '  Dune  ' -> rc=0 stdout b'1\n'; probe: add '', '   ', 'A\tB', 'A\nB' -> rc=3, stdout b''; probe: list after the rejects showed only '1\tunread\tDune' (nothing stored) |
| 001-reading-list/FR-002 | behavioral | Entry ids are assigned ascending from 1 in insertion order and are never reused or renumbered. | MET | schema.sql: id INTEGER PRIMARY KEY (rowid assignment, no reuse of deleted ids; no delete operation exists in persistence/schema.py); probe: add 'Emma' -> b'2\n'; add 'Persuasion' after read 1 -> b'3\n'; probe: add after rejected titles -> b'1\n' on fresh store, no gap |
| 001-reading-list/FR-003 | behavioral | `read ID` marks the entry `read`, writes nothing and exits 0. Marking a `read` entry again also exits 0. An ID with no entry exits 4 with empty standard output. An ID that is not a base-10 integer exits 2. | MET | readinglist.py: mark_read returns EXIT_NOT_FOUND (4) when the update yields None; parse_entry_id raises ArgumentTypeError for non-base-10 input (argparse exit 2); persistence/schema.py: mark_read is an 'update' operation matched on id, status='read'; probe: read 1 twice -> rc=0, stdout b''; probe: read 999 -> rc=4, stdout b''; probe: read 'abc' and read '1.5' -> rc=2 |
| 001-reading-list/FR-004 | behavioral | `list` writes one line per entry, ordered by id ascending: id, a tab, `unread` or `read`, a tab, the title, then a newline. An empty store writes nothing. The exit code is 0. | MET | readinglist.py: list_entries formats f"{entry.id}\t{entry.status}\t{entry.title}\n"; schema.py list operation has order=(('id','asc'),); probe: list -> b'1\tread\tDune\n2\tunread\tEmma\n3\tunread\tPersuasion\n' rc=0; probe: list on a nonexistent store path -> rc=0, stdout b'' |
| 001-reading-list/FR-005 | behavioral | Output is UTF-8 with LF line endings. Titles round-trip byte-exactly as UTF-8. | MET | readinglist.py: _write_stdout writes text.encode('utf-8') to sys.stdout.buffer; probe: add 'Ärger ☃ 日本語' -> id 4; list contained b'4\tunread\t\xc3\x84rger \xe2\x98\x83 \xe6\x97\xa5\xe6\x9c\xac\xe8\xaa\x9e\n' and no b'\r' |
| 001-reading-list/FR-006 | behavioral | A missing or unknown subcommand, or a wrong number of arguments, exits 2 with empty standard output. Diagnostics go to standard error. | MET | readinglist.py: build_parser uses argparse with required=True subcommands and fixed positional arguments; argparse errors exit 2 to stderr; probe: () , ('bogus',), ('add',), ('add','a','b'), ('list','x'), ('read',), ('read','1','2') -> rc=2, stdout b'', non-empty stderr |
| 001-reading-list/FR-007 | behavioral | Entries persist in the SQLite database file between invocations and across application rebuilds. | MET | readinglist.py: _open_store calls persistence.initialize_database on every command (path from DATABASE_PATH); persistence/__init__.py: initialize_database runs CREATE TABLE IF NOT EXISTS via schema.sql and its docstring states existing data is preserved; sqlite.py: connection to a file path with WAL journal mode; probe: entries 1-4 created in earlier invocations were still listed after add of 'Survives' and 'After reinit' |
| 001-reading-list/SC-001 | outcome | Every entry added by an earlier invocation appears in a later `list` with its original id, status and title. | MET | probe: after adds in separate subprocess invocations, list returned '2\tunread\tEmma', '3\tunread\tPersuasion', '4\tunread\tÄrger…' with ids and status unchanged, and '1\tread\tDune' after its read; probe: final list of 6 entries matched the earlier ids, statuses and titles |

**Ranked improvements:**
1. FR-007 says 'across application rebuilds' but no command exists to observe a rebuild; rewrite it as 'entries persist when the process is restarted and when initialize_database runs again on an existing file', which is observable directly.
2. FR-001 lists tab and newline as rejected characters, but normalize_title also rejects carriage return (\r), and the probe did not test \r. Either add CR to the spec or state it explicitly, so the criterion matches the code.
3. FR-003 says non-base-10-integer ids exit 2, but the parser accepts a leading '+' or '-' (e.g. '+1', '-1'; the latter exits 4 via the range check). State whether signed forms are valid ids, so the criterion can be checked without reading the source.
4. The governed gate's stdout (B01-B10) does not name which criterion each check covers, so it cannot be traced to FR-001..FR-007. Tag each baseline check with its FR/SC id.

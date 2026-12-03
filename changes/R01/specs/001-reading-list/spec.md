# Feature Specification: Reading List

**Feature Branch**: `001-reading-list`
**Created**: 2026-12-02
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Add titles to the reading list (Priority: P1)

A reader adds book titles to a persistent reading list and receives the new entry's number.

**Acceptance Scenarios**:

1. **Given** an empty store, **When** the user runs `python readinglist.py add Dune`, **Then** standard output is exactly `1` followed by a newline, standard error is empty and the exit code is 0.
2. **Given** a store holding entry 1, **When** the user runs `python readinglist.py add "  Emma  "`, **Then** standard output is exactly `2` followed by a newline and the stored title is `Emma`.
3. **Given** any store, **When** the user runs `python readinglist.py add "   "`, **Then** the exit code is 3, standard output is empty and nothing is stored.

### User Story 2 - Mark entries read and list them (Priority: P2)

A reader marks entries read and lists the whole reading list, including entries added by earlier invocations.

**Acceptance Scenarios**:

1. **Given** entries `1 Dune` and `2 Emma` added by earlier invocations, **When** the user runs `python readinglist.py read 2` and then, in a new process, `python readinglist.py list`, **Then** the second command writes exactly `1<TAB>unread<TAB>Dune` and `2<TAB>read<TAB>Emma`, each followed by a newline, and exits 0.
2. **Given** an empty store, **When** the user runs `python readinglist.py list`, **Then** standard output is empty and the exit code is 0.
3. **Given** a store without entry 9, **When** the user runs `python readinglist.py read 9`, **Then** the exit code is 4 and standard output is empty.

### User Story 3 - Filter the list by read status (Priority: P3)

A reader lists only read or only unread entries. The unfiltered list is unchanged.

**Acceptance Scenarios**:

1. **Given** entries `1 A` unread, `2 B` read and `3 C` unread, **When** the user runs `python readinglist.py list --status read`, **Then** standard output is exactly `2<TAB>read<TAB>B` followed by a newline and the exit code is 0.
2. **Given** the same entries, **When** the user runs `python readinglist.py list --status unread`, **Then** standard output is exactly the lines for entries 1 and 3, in id order, and the exit code is 0.
3. **Given** a store whose entries are all unread, **When** the user runs `python readinglist.py list --status read`, **Then** standard output is empty and the exit code is 0.
4. **Given** the same entries as scenario 1, **When** the user runs `python readinglist.py list`, **Then** the output is unchanged from User Story 2.

## Requirements

### Functional Requirements

- **FR-001**: `add TITLE` stores a new `unread` entry whose title is TITLE stripped of leading and trailing whitespace and writes its id followed by a newline. A title that is empty after stripping, or that contains a tab or newline, exits 3 with empty standard output and stores nothing.
- **FR-002**: Entry ids are assigned ascending from 1 in insertion order and are never reused or renumbered.
- **FR-003**: `read ID` marks the entry `read`, writes nothing and exits 0. Marking a `read` entry again also exits 0. An ID with no entry exits 4 with empty standard output. An ID that is not a base-10 integer exits 2.
- **FR-004**: `list` writes one line per entry, ordered by id ascending: id, a tab, `unread` or `read`, a tab, the title, then a newline. An empty store writes nothing. The exit code is 0.
- **FR-005**: Output is UTF-8 with LF line endings. Titles round-trip byte-exactly as UTF-8.
- **FR-006**: A missing or unknown subcommand, or a wrong number of arguments, exits 2 with empty standard output. Diagnostics go to standard error.
- **FR-007**: Entries persist in the SQLite database file between invocations and across application rebuilds.
- **FR-008**: `list --status STATUS` writes only the FR-004 lines whose status equals STATUS, in the same order and format. STATUS is `read` or `unread`. Any other value exits 2 with empty standard output. Without `--status`, `list` behaves exactly as FR-004.

### Key Entities

- **Entry**: one reading-list title with an id, a title and a read status. See data-model.md.

## Success Criteria

- **SC-001**: Every entry added by an earlier invocation appears in a later `list` with its original id, status and title.
- **SC-002**: Filtering does not change, renumber or reorder stored entries.

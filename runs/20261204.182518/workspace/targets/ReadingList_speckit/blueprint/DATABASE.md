---
drydock_blueprint_id: 8e1ba117-3039-4525-9faa-785807777874
drydock_core_id: 8e1ba117-3039-4525-9faa-785807777874
---
<!-- Spec Kit work source: a4d37d49202613922509520a27cbebc47fff27ad5d0099b181bad206c58b2c88 -->
# DATABASE: ReadingList

## `entries`

| Field | Type | Notes |
|---|---|---|
| id | INTEGER PK | Assigned ascending from 1 in insertion order. Never reused or renumbered. Declared as the SQLite rowid alias. No operation deletes rows, so no id is reused. |
| title | TEXT NOT NULL | Required. Stored exactly as given. Stripping whitespace and rejecting an empty title or one containing a tab or newline belong to the calling story, not the store. |
| status | TEXT DEFAULT 'unread' | Values `unread` or `read`, written only by the application; the value rule belongs to the calling story. The column default `unread` applies to new entries. Nullable because the sources do not state NOT NULL. |

## Access Patterns

### FEATURE-ENTRIES-001 — Insert an entry and return its id

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `entries.create` |
| Compatibility | rebuild |

Input: EntryCreate

| Field | Type | Required |
|---|---|---|
| title | TEXT | yes |

Output: CreatedEntry

| Field | Type |
|---|---|
| id | INTEGER |

### FEATURE-ENTRIES-002 — Mark one entry read by id

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `entries.update` |
| Match | `id` |
| Compatibility | rebuild |

Input: EntryMarkRead

| Field | Type | Required |
|---|---|---|
| id | INTEGER | yes |
| status | TEXT | yes |

Output: UpdatedEntry

| Field | Type |
|---|---|
| id | INTEGER |
| title | TEXT |
| status | TEXT |

### FEATURE-ENTRIES-003 — List all entries ordered by id ascending

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | read |
| Repository operation | `entries.list` |
| Order | `id` asc |
| Compatibility | rebuild |

Input: ListEntries

| Field | Type | Required |
|---|---|---|

Output: Entry

| Field | Type |
|---|---|
| id | INTEGER |
| title | TEXT |
| status | TEXT |

## Programmatic Acceptance

=== AC 001 ===
Intent: Creating an entry returns an integer id.

from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="Dune")
    assert isinstance(created.id, int)

=== END AC 001 ===

=== AC 002 ===
Intent: Marking an entry read by id returns the row with the given id and title unchanged and status read.

from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="Emma")
    updated = db.entries.update(id=created.id, status="read")
    assert updated.id == created.id
    assert updated.title == "Emma"
    assert updated.status == "read"

=== END AC 002 ===

=== AC 003 ===
Intent: Listing returns all entries ordered by id ascending, and a new entry reads back with status unread.

from persistence.testing import db_session

with db_session() as db:
    first = db.entries.create(title="Alpha")
    second = db.entries.create(title="Beta")
    assert first.id < second.id
    rows = db.entries.list()
    assert isinstance(rows, list)
    ids = [row.id for row in rows]
    assert ids == sorted(ids)
    assert first.id in ids
    assert second.id in ids
    listed = next(row for row in rows if row.id == first.id)
    assert listed.title == "Alpha"
    assert listed.status == "unread"

=== END AC 003 ===

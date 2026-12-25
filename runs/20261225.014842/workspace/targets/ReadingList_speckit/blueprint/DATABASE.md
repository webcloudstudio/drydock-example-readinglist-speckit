---
drydock_blueprint_id: f78387b4-ef30-4743-b9f8-ab4a407759e2
drydock_core_id: f78387b4-ef30-4743-b9f8-ab4a407759e2
---
<!-- Spec Kit work source: a4d37d49202613922509520a27cbebc47fff27ad5d0099b181bad206c58b2c88 -->
# DATABASE: ReadingList

## `entries`

| Field | Type | Notes |
|---|---|---|
| id | INTEGER PK | Assigned ascending from 1 in insertion order. Never reused or renumbered. The application never deletes rows. |
| title | TEXT NOT NULL | Required. The application strips surrounding whitespace and rejects an empty title or one containing a tab or newline before insert. The store saves the value exactly as given. No CHECK constraint. |
| status | TEXT DEFAULT 'unread' | `unread` or `read`, written only by the application. New entries are `unread` (column default). Nullability is not stated in the sources, so NOT NULL is omitted (least constraining). |

## Access Patterns

### FEATURE-ENTRY-001 — Insert an entry and return its id

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `entries.create` |
| Compatibility | rebuild |

Input: CreateEntry

| Field | Type | Required |
|---|---|---|
| title | TEXT | yes |

Output: EntryId

| Field | Type |
|---|---|
| id | INTEGER |

### FEATURE-ENTRY-002 — Mark one entry read by id

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `entries.mark_read` |
| Kind | update |
| Match | `id` |
| Compatibility | rebuild |

Input: MarkRead

| Field | Type | Required |
|---|---|---|
| id | INTEGER | yes |
| status | TEXT | yes |

Output: Entry

| Field | Type |
|---|---|
| id | INTEGER |
| title | TEXT |
| status | TEXT |

### FEATURE-ENTRY-003 — List all entries ordered by id ascending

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

No filters. All rows are returned.

Output: Entry

| Field | Type |
|---|---|
| id | INTEGER |
| title | TEXT |
| status | TEXT |

## Programmatic Acceptance

=== AC AC-001 ===
Intent: Inserting an entry returns its integer id.
from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="Dune")
    assert isinstance(created.id, int)
=== END AC AC-001 ===

=== AC AC-002 ===
Intent: Marking an entry read by id returns the updated row with status "read" and unchanged id and title.
from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="Emma")
    updated = db.entries.mark_read(id=created.id, status="read")
    assert isinstance(updated.id, int)
    assert updated.id == created.id
    assert updated.title == "Emma"
    assert updated.status == "read"
=== END AC AC-002 ===

=== AC AC-003 ===
Intent: Listing entries returns a list of rows that includes the inserted entry, ordered by id ascending.
from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="Ulysses")
    rows = db.entries.list()
    assert isinstance(rows, list)
    ids = [row.id for row in rows]
    assert created.id in ids
    assert ids == sorted(ids)
    assert all(row.status in ("unread", "read") for row in rows)
=== END AC AC-003 ===

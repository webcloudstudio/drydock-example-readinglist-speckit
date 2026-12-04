---
drydock_blueprint_id: 2c8c1e1c-8639-4734-8be9-a6837f698250
drydock_core_id: 2c8c1e1c-8639-4734-8be9-a6837f698250
---
<!-- Spec Kit work source: a4d37d49202613922509520a27cbebc47fff27ad5d0099b181bad206c58b2c88 -->
# DATABASE: Reading List

## `entries`

| Field | Type | Notes |
|---|---|---|
| id | INTEGER PK | Assigned ascending from 1 in insertion order; never reused or renumbered. |
| title | TEXT NOT NULL | |
| status | TEXT NOT NULL DEFAULT 'unread' | |

## Access Patterns

### FEATURE-READING-001 — Create an entry

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `entries.create` |
| Compatibility | rebuild |

Input: Entry

| Field | Type | Required |
|---|---|---|
| title | TEXT | yes |

Output: Entry

| Field | Type |
|---|---|
| id | INTEGER |

### FEATURE-READING-002 — Mark an entry read

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `entries.update` |
| Compatibility | rebuild |
| Match | `id` |

Input: EntryReadUpdate

| Field | Type | Required |
|---|---|---|
| id | INTEGER | yes |
| status | TEXT | yes |

Output: EntriesUpdateOutput

| Field | Type |
|---|---|
| id | INTEGER |
| title | TEXT |
| status | TEXT |

### FEATURE-READING-003 — List entries

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | read |
| Repository operation | `entries.list` |
| Compatibility | rebuild |
| Order | `id` asc |

Input: EntryList

| Field | Type | Required |
|---|---|---|
| None | — | — |

Output: EntriesListOutput

| Field | Type |
|---|---|
| id | INTEGER |
| title | TEXT |
| status | TEXT |

## Programmatic Acceptance

=== AC READING-001 ===
Intent: Create an entry and return its assigned id.

from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="Example title")
    assert isinstance(created.id, int)
    assert created.id >= 1
=== END AC READING-001 ===

=== AC READING-002 ===
Intent: Mark an entry read by id and confirm the stored fields.

from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="Example title")
    updated = db.entries.update(id=created.id, status="read")
    assert updated.id == created.id
    assert updated.title == "Example title"
    assert updated.status == "read"
=== END AC READING-002 ===

=== AC READING-003 ===
Intent: List entries in ascending id order.

from persistence.testing import db_session

with db_session() as db:
    first = db.entries.create(title="First title")
    second = db.entries.create(title="Second title")
    entries = db.entries.list()
    assert [entry.id for entry in entries] == [first.id, second.id]
=== END AC READING-003 ===

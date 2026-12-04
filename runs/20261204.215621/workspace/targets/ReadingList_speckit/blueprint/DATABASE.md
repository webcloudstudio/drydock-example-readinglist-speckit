---
drydock_blueprint_id: d0c7af9e-6d8d-499a-a3f1-6bbd8f7707c0
drydock_core_id: d0c7af9e-6d8d-499a-a3f1-6bbd8f7707c0
---
<!-- Spec Kit work source: a4d37d49202613922509520a27cbebc47fff27ad5d0099b181bad206c58b2c88 -->
# DATABASE: Reading List

## `entries`

| Field | Type | Notes |
|---|---|---|
| id | INTEGER PK | Assigned ascending from 1 in insertion order; never reused or renumbered. |
| title | TEXT NOT NULL | The application strips leading and trailing whitespace and rejects empty titles or titles containing a tab or newline before insertion. The store saves the value exactly as given. |
| status | TEXT NOT NULL DEFAULT 'unread' | The application writes `unread` or `read`. |

## Access Patterns

### FEATURE-READING-001 — Insert an entry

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
| title | TEXT |
| status | TEXT |

### FEATURE-READING-002 — Mark one entry read

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | write |
| Repository operation | `entries.update` |
| Compatibility | rebuild |
| Match | `id` |

Input: Entry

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

### FEATURE-READING-003 — List all entries

| Field | Value |
|---|---|
| Owner | DATABASE.md |
| Access | read |
| Repository operation | `entries.list` |
| Compatibility | rebuild |
| Order | `id` asc |

Input: Filters

| Field | Type | Required |
|---|---|---|

Output: Entry List

| Field | Type |
|---|---|
| id | INTEGER |
| title | TEXT |
| status | TEXT |

## Programmatic Acceptance

=== AC reading_001 ===
Intent: Insert an entry and return its stored row.

from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="The Left Hand of Darkness")
    assert isinstance(created.id, int)
    assert created.title == "The Left Hand of Darkness"
    assert created.status == "unread"
=== END AC reading_001 ===

=== AC reading_002 ===
Intent: Mark an entry read by id and return its stored row.

from persistence.testing import db_session

with db_session() as db:
    created = db.entries.create(title="Kindred")
    updated = db.entries.update(id=created.id, status="read")
    assert updated.id == created.id
    assert updated.title == "Kindred"
    assert updated.status == "read"
=== END AC reading_002 ===

=== AC reading_003 ===
Intent: List entries in ascending id order.

from persistence.testing import db_session

with db_session() as db:
    first = db.entries.create(title="Parable of the Sower")
    second = db.entries.create(title="Beloved")
    entries = db.entries.list()
    assert [entry.id for entry in entries] == [first.id, second.id]
    assert [entry.title for entry in entries] == ["Parable of the Sower", "Beloved"]
=== END AC reading_003 ===

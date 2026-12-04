# MANIFEST: ReadingList_speckit
updated:     2026-12-04T21:54:03+00:00
state:       approved
blocks:      3
source:      speckit

## story 1: Database
id:           database
type:         foundational
kind:         capability
phase:        1
block:        1
implements:   DATABASE.md
instructions: |
  Provision the generated persistence package from DATABASE.md.
stack:        python.md
stack_mode:   builder
acceptance:   yes
state:        pending

## story 2: 001-reading-list US1: Add titles to the reading list
id:           001-reading-list-us1
type:         service
kind:         capability
phase:        2
block:        2
implements:   speckit/001-reading-list-us1.md
context:      specs/001-reading-list/spec.md, specs/001-reading-list/plan.md, specs/001-reading-list/data-model.md, .specify/memory/constitution.md
instructions: |
  Implement 001-reading-list US1: Add titles to the reading list from the Spec Kit sources for 001-reading-list in context. They are authoritative; do not edit them.
  Scope: User Story 1 only.
  Honor the constitution (.specify/memory/constitution.md) as governing constraints.
stack:        python.md
stack_mode:   consumer
depends:      database
acceptance:   yes
state:        pending

## story 3: 001-reading-list US2: Mark entries read and list them
id:           001-reading-list-us2
type:         service
kind:         capability
phase:        2
block:        3
implements:   speckit/001-reading-list-us2.md
context:      specs/001-reading-list/spec.md, specs/001-reading-list/plan.md, specs/001-reading-list/data-model.md, .specify/memory/constitution.md
instructions: |
  Implement 001-reading-list US2: Mark entries read and list them from the Spec Kit sources for 001-reading-list in context. They are authoritative; do not edit them.
  Scope: User Story 2 only.
  Honor the constitution (.specify/memory/constitution.md) as governing constraints.
stack:        python.md
stack_mode:   consumer
depends:      database
acceptance:   yes
state:        pending

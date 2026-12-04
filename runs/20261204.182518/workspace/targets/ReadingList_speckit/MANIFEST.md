# MANIFEST: ReadingList_speckit
updated:     2026-12-04T18:25:18+00:00
state:       approved
blocks:      3
source:      speckit

applied_specs: |
  DATABASE.md sha256=4a938878666973f0b7b931061e65b8cdbdeaa6add71c1d950b3de6c46960d919 commit=6a06983ae4a34547a031454804a979ec9b43b4d6 applied_by=block-1 applied_at=2026-12-04T18:27:25+00:00 build_sha256=99ad8d2393885d29fc34b77bb5a7945b7fe24c20c385ff18a3909e20a29fb3cb database_operations=FEATURE-ENTRIES-001:1c61e56e8f840e28a0088d05b12a1a50c68678a9f661c5bea840f315442d97a4;FEATURE-ENTRIES-002:8e07ccd3c89fb8d2f494f0c7ee599fc5f555c6846f28db94d5688733aec2e6f1;FEATURE-ENTRIES-003:cd0afc98d608d1cacc3c784ffdbc2a0481932908e28ae268873ebc37329c2855
  speckit/001-reading-list-us1.md sha256=7b3a353fc4acfff3e180e0e6d29a6d2a48a3d3d054d239671da057e355ebb86f commit=6a06983ae4a34547a031454804a979ec9b43b4d6 applied_by=block-2 applied_at=2026-12-04T18:29:44+00:00 build_sha256=b903ef9484c276f9785389d8c1132dee87673d617822de025fdf365478710ac6
  speckit/001-reading-list-us2.md sha256=74cfefebd824b0b2ba98baa761e1f0296bd2c27f5544861383727ae6438e5ef5 commit=6a06983ae4a34547a031454804a979ec9b43b4d6 applied_by=block-3 applied_at=2026-12-04T18:31:31+00:00 build_sha256=9cbea2de6664fff20cb944895e4e5865c65b4bad5709fe7c822d6a6934b742b7
## story 1: Database
id:           database
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-1.md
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
state: closed/implemented

## story 2: 001-reading-list US1: Add titles to the reading list
id:           001-reading-list-us1
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-2.md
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
state: closed/implemented

## story 3: 001-reading-list US2: Mark entries read and list them
id:           001-reading-list-us2
finding: ADVISORY: implemented, not verified — no governed acceptance command covers this story. Declare one in ACCEPTANCE.json to gate it.
evidence: evidence/block-3.md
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
state: closed/implemented

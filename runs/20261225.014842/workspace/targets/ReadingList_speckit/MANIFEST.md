# MANIFEST: ReadingList_speckit
updated:     2026-12-25T01:48:42+00:00
state:       approved
blocks:      3
source:      speckit

applied_specs: |
  DATABASE.md sha256=d5289650c90a8c4120fa9319506b0a33740166daa2bb8927e43bad0e66ecd88c commit=723bd55dc27c4096aab5454ff4724638ec610dda applied_by=block-1 applied_at=2026-12-25T01:50:45+00:00 build_sha256=dad69319dc2ab290b8c16be07b799338685f15bc40f18576023aa00429de5472 database_operations=FEATURE-ENTRY-001:18e346a18bf747575022e2d1fe6eeb6a7fac2f7f1484cfecf382d380afed1bad;FEATURE-ENTRY-002:55c113c50af7f63b92bf2833d7c1a8aa4fa914dbabdcef7df5e206850bee63fa;FEATURE-ENTRY-003:cd0afc98d608d1cacc3c784ffdbc2a0481932908e28ae268873ebc37329c2855
  speckit/001-reading-list-us1.md sha256=1a8f54479500bb0949c97ba083e7fb48bf3ba5db70a433bdd4956e3fb1eb2c0f commit=723bd55dc27c4096aab5454ff4724638ec610dda applied_by=block-2 applied_at=2026-12-25T01:52:42+00:00 build_sha256=4c63f67edb1a33b7ff8142367cebd1cf578dea83569b73885ffd34c9576cc228
  speckit/001-reading-list-us2.md sha256=d5d8e15953395eb0525f94c0ba6764a21a107784e21617420bb7523993c14b5b commit=723bd55dc27c4096aab5454ff4724638ec610dda applied_by=block-3 applied_at=2026-12-25T01:54:27+00:00 build_sha256=29e3b798d8a35161cc6b5f5d172d22ed09a0b1c8cf18f7f7af35f8989a6540ed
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

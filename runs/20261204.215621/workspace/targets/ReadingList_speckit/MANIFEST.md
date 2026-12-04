# MANIFEST: ReadingList_speckit
updated:     2026-12-04T21:56:21+00:00
state:       approved
blocks:      3
source:      speckit

applied_specs: |
  DATABASE.md sha256=159a3fb8ecf96236614744f770278e91397b443b60c2dd1cb591cfdc25f9f553 commit=a620d277421d1432e188ded9f38e243e39f7f291 applied_by=block-1 applied_at=2026-12-04T21:58:01+00:00 build_sha256=5f36352af5426b196861bbfc7804ddcea4784229c3d3849119c9518559408117 database_operations=FEATURE-READING-001:9b327758ec873bcba761e597005805282180817fd195ebd6cd2a35eac40fa730;FEATURE-READING-002:195fd4fb4ad7b6e5e7c55e21bf7e2328ca1fb275498224a9854b69b636fbd831;FEATURE-READING-003:379ada5bbba0ef1e06858fa059eef589216b7373d07394c03c6111f73a18f35b
  speckit/001-reading-list-us1.md sha256=1f2289536166dd81b824d59225ac78a7a7868352113877b8facf55345dcc50c1 commit=a620d277421d1432e188ded9f38e243e39f7f291 applied_by=block-2 applied_at=2026-12-04T22:05:57+00:00 build_sha256=6e732010543c1ff4b7f240b69a3c2bad33f973d8feeb4ab10ec8eb3462527661
  speckit/001-reading-list-us2.md sha256=625c390cb8b92c25919d5d0544807b2195ffdcabee418f0a1adfeae9ec398a3b commit=a620d277421d1432e188ded9f38e243e39f7f291 applied_by=block-3 applied_at=2026-12-04T22:07:28+00:00 build_sha256=77ab5a68a55c1344b5550090514d9053d0c7fed1917925a14bbfe639a3c58538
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
  Record the project dependencies in pyproject.toml and provide a matching uv.lock so the acceptance environment can be provisioned.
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

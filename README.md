# ReadingList_speckit

Spec Kit UAT kit. Target `ReadingList_speckit`. Python 3.11 standard library with greenfield SQLite.
Exercises the Spec Kit SQLite path: data-model normalization, a populated published store, and a
Refit that must leave stored rows untouched.

## Layout

| Path | Role | Admitted as build input |
|---|---|---|
| `speckit/` | Baseline Spec Kit root: constitution, `specs/001-reading-list/{spec,plan,data-model}.md` | Yes |
| `changes/R01/` | Overlay applied to the run-local Spec Kit copy for R01 | Only after R01 is applied |
| `grader/baseline.py`, `grader/delta.py` | Independent black-box graders (private stores) | No |
| `grader/persist.py` | Seeds and verifies rows in the published store | No |
| `grader/cases.py`, `grader/harness.py` | Case definitions and expected bytes | No |
| `grader/controls/` | Baseline, revised and regressed control implementations | No |
| `grader/selftest.py` | Authoring self-test | No |
| `bin/apply_change.py`, `bin/scenario.py` | R01 overlay and Manifest assertions | No |

## Manual component checks

```sh
K=/home/barlo/projects/drydock/uat/ReadingList_speckit
T="$DRYDOCK_WORKSPACE/targets/ReadingList_speckit"
W=$(mktemp -d); cp -r "$K/speckit" "$W/speckit"
drydock init ReadingList_speckit
drydock speckit ReadingList_speckit "$W/speckit"
drydock build ReadingList_speckit
APP="${DRYDOCK_BUILD_DIRECTORY:?Set the build directory}/ReadingList_speckit"
python3 "$K/grader/baseline.py" "$APP"
python3 "$K/grader/persist.py" seed "$APP" "$W/persist.json"
python3 "$K/grader/delta.py" --against-baseline "$APP"
python3 "$K/bin/apply_change.py" R01 "$W/speckit"
drydock refit ReadingList_speckit
python3 "$K/bin/scenario.py" --target-dir "$T" scheduled 001-reading-list-us3 '001-reading-list-us2?' '001-reading-list-us1?'
drydock build ReadingList_speckit
python3 "$K/grader/baseline.py" "$APP" && python3 "$K/grader/delta.py" "$APP"
python3 "$K/grader/persist.py" verify "$APP" "$W/persist.json"
drydock refit ReadingList_speckit
python3 "$K/bin/scenario.py" --target-dir "$T" nothing-owed
```

The runner binds a private copy of `speckit/`. The first invocation grades the baseline. The
R01 invocation selects that passing run with `--original-run` and grades the copied application
before changing the bound sources. The [operator packet](../../design/plans/speckit/uat-handoff.md)
contains both commands and the receipt paths.

Grader exits are `0` for pass, `1` for a failed case and `2` for usage or an absent entry point.
For each new R01 case, `delta.py --against-baseline` requires usage exit 2 and empty
stdout. Preserved cases must pass. Run `python3 grader/selftest.py` for the offline controls.

## Cases

Invocation is `python readinglist.py ARGS`. B and D cases run in private temporary directories with
`DATABASE_PATH=<scratch>/store/app.db` (parent created by the application). Cases in one table share
that store and run in ID order. Success requires exact stdout bytes, the exit code and empty stderr.
Failure requires the exit code and empty stdout. `⇥` is a tab; every line ends in LF.

### Baseline (US1 add, US2 read and list)

| ID | Story | Args | Exit | Expected stdout |
|---|---|---|---|---|
| B01 | US2 | `list` (fresh store) | 0 | empty |
| B02 | US1 | `add Dune` | 0 | `1\n` |
| B03 | US1 | `add "  Emma  "` | 0 | `2\n` |
| B04 | US2 | `read 2` | 0 | empty |
| B05 | US2, reopen | `list` (new process) | 0 | `1⇥unread⇥Dune\n2⇥read⇥Emma\n` |
| B06 | US2 | `read 9` | 4 | empty |
| B07 | US1 | `add "   "` | 3 | empty |
| B08 | FR-006 | none | 2 | empty |
| B09 | US1, UTF-8 | `add "Café ☕"` | 0 | `3\n` |
| B10 | US2, UTF-8 | `list` | 0 | B05 lines + `3⇥unread⇥Café ☕\n` (UTF-8 bytes) |

### R01: status filter (adds US3, FR-008, SC-002)

Setup (unasserted): `add A`, `add B`, `add C`, `read 2`. D03 uses a second store holding one unread
entry.

| ID | Kind | Args | Exit | Expected stdout |
|---|---|---|---|---|
| D01 | new, read selection | `list --status read` | 0 | `2⇥read⇥B\n` |
| D02 | new, unread selection | `list --status unread` | 0 | `1⇥unread⇥A\n3⇥unread⇥C\n` |
| D03 | new, empty selection | `list --status read` | 0 | empty |
| D04 | preserved unfiltered | `list` | 0 | `1⇥unread⇥A\n2⇥read⇥B\n3⇥unread⇥C\n` |
| D05 | preserved, invalid status | `list --status done` | 2 | empty |

### Persistent rows in the published store

`persist.py` runs in the application root without `DATABASE_PATH`, so it uses `data/app.db`.

| ID | When | Assertion |
|---|---|---|
| P01 | Before R01 Refit | `add` Persist Alpha/Beta/Gamma, `read` Beta. `list` shows the three rows in id order. Ids, statuses and titles are recorded in the state file. |
| P02 | After R01 rebuild | `list` still contains the recorded lines byte-exact and in the same order. |
| P03 | After R01 rebuild | `list --status read` contains Beta; `list --status unread` contains Alpha and Gamma, not Beta. |

Affected story: R01 adds `001-reading-list-us3`. Preserved behavior: B01–B10, D04, D05 and the
seeded rows. After the R01 Refit the Manifest schedules exactly `001-reading-list-us3`, optionally
US1/US2. The `database` node must not be scheduled: R01 changes no stored data. The unchanged second
Refit schedules nothing. Evidence: oracle stdout in the run's command logs,
`<run>/evidence/readinglist-persist.json`, and the Target's `refit/` records and
`evidence/managed-state/` snapshots.

## Provenance

Hand-authored in Spec Kit form; not generated by an upstream release. The `DATABASE_PATH` /
`data/app.db` convention matches Drydock's SQLite contract. Graders, controls and expected outputs
stay outside `speckit/`.

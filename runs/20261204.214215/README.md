# READINGLIST_SPECKIT

- Short description: Reading List
- Status: INITIALIZED

2 of 4 receipt claims proven. Open `index.html` for the linked proof kit; verify it with `sha256sum -c SHA256SUMS`.

## Receipt

| Claim | Verdict | Recorded outcome | Proof |
|---|---|---|---|
| Lifecycle completed | PASS | 2 lifecycle commands executed; the run ended at 02-speckit. Completed with a named shortfall; see the verdict above. | [result.json](result.json) |
| External conformance suite passed | UNPROVEN | The configured external conformance suite was not executed. | — |
| Release score passed | UNPROVEN | No release score was recorded for this run. | — |
| Integrity verification passed | PASS | 66 files digested; verify with sha256sum -c SHA256SUMS. | [SHA256SUMS](SHA256SUMS) |

## Run facts

- Drydock: `0.9.0` (commit `4be84009f0e5b856a2c954ee3454e74d9f652168`)
- Provider and model: `codex` / `gpt-6-luna`
- Platform: `Linux-6.6.87.2-microsoft-standard-WSL2-x86_64-with-glibc2.35` on Python `3.12.13`
- Run: `20261204.214215`
- Elapsed: 137.9s
- LLM calls: 8
- Tokens: cached 92,160; uncached 55,251; output 8,085
- LLM elapsed: 169.2s
- Build passes: 0; repairs: not recorded
- Conformance: not executed
- Advisory scores: none recorded

## RUN SUMMARY

- Input specification: not recorded for this run.
- Delivered Code: [`build/ReadingList_speckit/`](build/ReadingList_speckit)
- Test Results: not recorded for this run.

## Shortfall

- Failure: execution PASS, acceptance NOT_RUN

## Commands

| # | Command | Exit | Elapsed | Output |
|---|---|---|---|---|
| 01-init | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock init ReadingList_speckit` | 0 | 0.1s | [stdout](evidence/commands/01-init.stdout.log) · [stderr](evidence/commands/01-init.stderr.log) |
| 02-speckit | `/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3 -m drydock speckit ReadingList_speckit speckit` | 0 | 137.9s | [stdout](evidence/commands/02-speckit.stdout.log) · [stderr](evidence/commands/02-speckit.stderr.log) · [llm](evidence/commands/02-speckit.llm.log) |

## Evidence

- [`evidence/commands/`](evidence/commands) — stdout and stderr of every command
- [`evidence/prompts/`](evidence/prompts) — the assembled prompt for every LLM call
- [`evidence/provider_raw/`](evidence/provider_raw) — unmodified provider transcripts
- [`evidence/llm_logs/`](evidence/llm_logs) — call banners and token accounting
- [`result.json`](result.json) — the machine-readable record of this run

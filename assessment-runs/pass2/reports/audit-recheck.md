# Independent audit recheck — E1 pass 2 (`e1-wwi-pass2`)

- **Reviewer:** Devin, session `devin-42fe12c5634146e9af526076f6aeed66` (same independent reviewer as the original audit; read-only; no SQL Server; Databricks read-only).
- **Candidate:** `badc3c35836d152cb1b820c917a615cb5eb4e1d8`, checked out detached. Fix commit `d6b359c` sits on the original candidate `9a5d5ae`.
- **UTC start / end:** 2026-12-07T06:03:04Z / 2026-12-07T06:05:08Z
- **Scope:** bounded recheck of `reports/audit-remediation.md` against the inventory, plus a validator rerun and checks for regressions. This was not a full re-audit.
- **Overall: PASS (conditional).** All High and Medium findings are verified fixed or, for F-06, disclosed with a documented blocker. No regressions or new High/Medium issues. Still open and recorded: F-05, F-09 (Low) and F-13–F-15 (Info). S-04 now fails parity; that is an estate result, not an audit defect.

## Checks run
- Plugin validator (`v0.2.0`, fresh venv): `PASS: 7 inventory documents, production coverage, and evidence citations`. All 7 SHA-256s match `reports/validator-receipt.md`.
- `reports/audit-findings.md` is byte-identical to the original findings file.
- Recounted from the JSON: assets 1,547; edges 6,800; unresolved 1,336; depth deep 8 / parsed 1,038 / inventory 501; dispositions 1292/236/18/1; coverage 863 + 5; 122 packages across 17 waves; 26 cycles. Every figure matches estate-overview, run-summary and migration-plan.
- Edge delta from `9a5d5ae`: 83 added (81 `calls/parsed` to functions, plus 2 `depends_on/declared` from the Countries review) and 1,368 removed into `_state/lineage-classifications.json`. 8,085 − 1,368 + 83 = 6,800.
- Databricks history since 05:42Z: 2 statements (`DESCRIBE` + `SELECT`, FINISHED, warehouse `6dc4b80538621b7b`). `devin_dev.assess_e1_wwi_pass2` still does not exist.

## Per-finding verdicts

| Finding | Operator status | Verdict | Evidence |
| --- | --- | --- | --- |
| F-01 | Fixed | **Verified fixed** | 81 `calls/parsed/high` edges into functions. 17 distinct callers → `stg.ufn_cleanstring`. 25/25 random rows in `exports/source/function-call-evidence.jsonl` cite a pinned line containing the function name. The 9 functions still at fan_in 0 (7 `DataLoadSimulation.*`, `Warehouse.ufn_AvailableToPromise`, `stg.ufn_StandardizePhone`) have no callers in pinned `.sql`/`.dtsx`. fan_in/fan_out and `unresolved_refs` reproduce exactly (non-inferred rule). My original slice would now score 38/38 recall |
| F-02 | Fixed | **Verified fixed** | 1,368 rows moved to the classification register: system/utility 849, local relations/cursors 301, parser tokens/built-ins 218. Each category has 0 targets that match an inventory FQN. Remaining unresolved 1,336 = 621 fragment markers + 237 dynamic + named external refs. `AS`/`Count`/`Date`, cursors and `#temp` no longer appear in lineage. The overview states the split |
| F-03 | Fixed | **Verified fixed, with a note (N-01)** | `run.json` budget: `meter: "Devin session API acus_consumed; owner-supplied snapshots"`, `used_acu: 19.28` = 11.85 (assessor) + 7.43 (this audit). Remediation is estimated separately at 3.5. Five more definitions were reviewed (deep 3 → 8; `audit-priority-lineage-review.md`) |
| F-04 | Fixed | **Verified fixed** | `babdca18ab31bf23269073aa48ae9ce3f78fc1ce` (40 hex characters) appears in `audit-brief.md`, `validator-receipt.md` and every report header |
| F-05 | Open, recorded | **Still open (accepted)** | No change; recorded in the register |
| F-06 | Disclosure fixed; deployed comparison blocked | **Verified (disclosure); deployed comparison still open** | The overview now says "compare two inline implementations, not the deployed legacy objects". `sample-execution-history.md` records error 229 on deployed S-01 and the S-04 view limitation. No privileged retry |
| F-07 | Fixed | **Verified fixed** | 344 resolved inferred edges now order waves. Over all resolved non-`contains` edges: 0 prerequisites in a later wave; 0 same-wave cross-package dependencies without a shared cutover; 0 cross-package dependencies missing from transitive `depends_on`; 0 package dependencies unresolved or later. `report.vw_dailysalestrend` is wave 15 and `aggregate.daily sales summary` wave 14. No package exceeds 20 assets |
| F-08 | Fixed | **Verified fixed** | `reports/sample-execution-history.md` lists all rounds (05:37:56, 05:39:13, 05:39:28, plus 05:56:08 and 05:56:15). Earlier round IDs are disclosed as not retained. All 4 spec `target` values now read "Query-local result only, no UC object" |
| F-09 | Open | **Still open (owner decision)** | Q-010 is open with `blocking: disposition` and rendered in `open-questions.md`. R6 is retained in the meantime |
| F-10 | Fixed | **Verified fixed** | `reports/coverage-criteria.md` defines "assessed" for catalog-only kinds and is linked from the overview |
| F-11 | Qualified | **Verified fixed (by qualification)** | The `tier_defaults` enum is retained. All 122/122 packages carry the risk "zero P50/P90 and the tier_defaults basis are schema placeholders. No tier defaults or estimates were applied." |
| F-12 | Comparison fixed; sample failed | **Verified fixed** | Both S-04 templates use `CAST(AVG(...) AS DECIMAL(38,6))` with no ROUND, and the tolerance is removed. Template SHA-256s (`867085a2…`, `c0e4f33c…`) match the receipt. I re-read Databricks statement `01f1f202-ec8b-1f6f-ac5c-60fc417cc914` with a read-only GET: aggregate `…,117.633333`, hash `82866ab2…`, matching the receipt. SQL Server receipt: `117.633332`, hash `3ed37b1d…`. The fail is shown consistently in sample-results, overview ("3 of 4"), `verification-spec.json` (`status: fail`) and the WP-113 risk |
| F-13 | Open, recorded | **Still open (Info, accepted)** | No change |
| F-14 | Open, recorded | **Still open (Info, accepted)** | No change |
| F-15 | Accepted known issue | **Still open (Info, accepted)** | The register says there are now 20 forbidden-content failures; I did not rerun the check |

## New findings
- **N-01 — Low — Meter snapshot timestamp is not the capture time.** `run.json` records the assessor snapshot as `updated_at 2026-12-07T05:42:15Z, acus_consumed 11.85`. The session API's `updated_at` stayed at 05:42:15Z while `acus_consumed` read 11.17 in my first audit and 14.85 at this recheck. The label does not identify when 11.85 was taken, and the assessor session is still consuming ACUs. Record the actual capture time and a final reading at close.
- **N-02 — Info — Stale wording.** `reports/run-summary.md` and `audit-remediation.md` say no fresh-session re-audit was performed; this recheck supersedes that once it is recorded.
- No regressions found in the counts, citations, coverage, wave/package integrity or sample evidence I checked.

## Checks not possible / not done
- SQL Server side of the S-04 rerun and the deployed S-01 error 229: not re-executed (SQL Server is out of bounds); I relied on the receipt.
- I did not independently recount the operator's "5,194 noncontainment dependencies" figure. My own wave check above covers all resolved edges.
- No benchmark truth set, so estate-wide recall/precision was not run. Legacy static check not rerun.

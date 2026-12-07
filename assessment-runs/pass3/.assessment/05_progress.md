# 05 Progress

- **Purpose**: Append-only phase and unit execution ledger with UTC start/end timestamps, wall vs. active time, status, checksums, ACU tracking, and exceptions.
- **Owner**: Assessment orchestrator (`e1-wwi-pass3`).
- **Update format**: Append-only entries as status transitions occur (`pending`, `running`, `done`, `skipped_budget`, `failed`).

## Budget Allocation (60 ACUs Total)

- **Meter source**: No programmatic Devin v3 Get Session API meter available in session; tracking estimated ACUs by phase alongside exact UTC timestamps.
- **Organization cap**: Not visible to session; using approved run budget of 60 ACUs.

| Phase | Share | Budget (ACU) | Status | Start (UTC) | End (UTC) | Est. ACU | Notes |
| --- | ---: | ---: | --- | --- | --- | ---: | --- |
| Customer non-prod setup (excluded) | 0% | 0.0 | `done` | 2026-12-07T06:14:51Z | 2026-12-07T06:17:32Z | 0.0 | Customer-side local SQL Server 2022 container restore + DDL deploy + `e1_metadata_reader` provisioning (`1 1 0 0`); excluded from assessment phases. |
| Phase 1: Setup & Gate 1 | 5% | 3.0 | `done` | 2026-12-07T06:17:47Z | 2026-12-07T06:24:49Z | 1.5 | Gate 1 approved (`event-01a24f2d014c7350955f7f38d97a9512`, commit `f2a7537`, PR #3). |
| Phase 2: Discover | 15% | 9.0 | `done` | 2026-12-07T06:24:49Z | 2026-12-07T06:31:43Z | 5.0 | Exported SQL catalogs/modules/digests (3 DBs), SSIS (18 projects, 206 packages, 214 pipelines), SQL Agent (12 jobs), SSAS (1 cube + 10 dims, 8 IDE copies excluded), safe PBIX metadata (2 reports), SQL security, Databricks UC. |
| Phase 3: First analysis pass | 15% | 9.0 | `done` | 2026-12-07T06:31:43Z | 2026-12-07T06:33:57Z | 6.0 | Built first-pass `assets.json` (1,331 assets), `lineage.json` (2,488 edges: 1,979 resolved, 509 unresolved), `orchestration-map.json` (21 jobs). Inventory checkpoint posted. |
| Phase 4: Plan (Gate 2) | 5% | 3.0 | `done` | 2026-12-07T06:34:34Z | 2026-12-07T06:37:52Z | 2.5 | Gate 2 approved + `Q-001` Option A approved (`event-01a24f391c507e41ad2c9b02cce0c60e`, commit `d497087`, PR #3). |
| Phase 5: Prod pack intake | 5% | 3.0 | `done` | 2026-12-07T06:40:30Z | 2026-12-07T06:42:56Z | 2.5 | Verified 18/18 received CSVs (0 SHA/row mismatches); reconciled 830 confirmed prod objects (827 assessed, 3 `prod_only`), 1 `definition_differs`, 1 `nonprod_only`; excluded synthetic usage from observed usage/retirement. |
| Phase 6: Deeper review | 20% | 12.0 | `done` | 2026-12-07T06:42:54Z | 2026-12-07T06:42:56Z | 2.0 | Recovered 447 resolved SQL edges from 174 failed + 6 partial T-SQL modules (total 2,935 edges); elevated reviewed modules to `deep` depth. |
| Phase 7: Decide (waves) | 10% | 6.0 | `done` | 2026-12-07T06:42:54Z | 2026-12-07T06:45:20Z | 3.0 | Assigned dispositions (1,280 Migrate, 48 Refactor, 2 Repoint, 4 Undecided, 0 Retire), 1,334 target mappings, 6 waves / 85 work packages. |
| Phase 8: Samples | 20% | 12.0 | `done` | 2026-12-07T06:50:35Z | 2026-12-07T06:51:05Z | 6.0 | Executed `S-001`–`S-004` in `devin_dev.e1_pass3_samples` vs local SQL Server non-prod; 4/4 PASS (`synthetic fixture parity only`; real-data parity `not_run`); calibrated SQL tier ranges. |
| Phase 9: Readout & audit | 5% | 3.0 | `done` | 2026-12-07T06:52:23Z | 2026-12-07T06:53:00Z | 2.5 | Generated all reports from `/inventory`, same-session quality check (`independent-audit.md` marked outstanding), `validate.py` PASS. Total est. 31.0 / 60.0 ACUs. |

## Unit Execution Log

- `2026-12-07T06:14:51Z` -> `2026-12-07T06:17:32Z` | `customer-nonprod-setup` | `done` | Customer-side SQL Server 2022 setup (`16.0.4315.2`); OLTP/DW/Staging ONLINE; `e1_metadata_reader` probe `1 1 0 0`, `Fact.Sale` count `228265`.
- `2026-12-07T06:17:47Z` | `phase1-setup` | `running` | Started `assess-setup` workspace initialization and destination baseline checks.
- `2026-12-07T06:18:10Z` | `phase1-gate1-access` | `running` | Executed all required Gate 1 probes across SQL Server non-prod (3 DBs), Git static sources (SSDT, SSIS, SQL Agent, SSAS, Power BI), and Databricks (`devin_dev`, `mig_sqlserver_ssis`, SQL Warehouse).

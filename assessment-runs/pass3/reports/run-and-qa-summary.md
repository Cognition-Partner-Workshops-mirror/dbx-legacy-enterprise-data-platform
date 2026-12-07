# Run, Spend & QA Summary
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

## Phase Timings & Self-Estimated ACUs (Budget Cap: 60 ACU)
No live session ACU meter was available; ACU figures below are self-estimates.

| Phase | Status | Start (UTC) | End (UTC) | Est. ACU |
| --- | --- | --- | --- | ---: |
| Customer non-prod setup (excluded) | `done` | 2026-12-07T06:14:51Z | 2026-12-07T06:17:32Z | 0.0 |
| Phase 1: Setup & Gate 1 | `done` | 2026-12-07T06:17:47Z | 2026-12-07T06:24:49Z | 1.5 |
| Phase 2: Discover | `done` | 2026-12-07T06:24:49Z | 2026-12-07T06:31:43Z | 5.0 |
| Phase 3: First analysis pass | `done` | 2026-12-07T06:31:43Z | 2026-12-07T06:33:57Z | 6.0 |
| Phase 4: Plan (Gate 2) | `done` | 2026-12-07T06:34:34Z | 2026-12-07T06:37:52Z | 2.5 |
| Phase 5: Prod pack intake | `done` | 2026-12-07T06:40:30Z | 2026-12-07T06:42:56Z | 2.5 |
| Phase 6: Deeper review | `done` | 2026-12-07T06:42:54Z | 2026-12-07T06:42:56Z | 2.0 |
| Phase 7: Decide (waves) | `done` | 2026-12-07T06:42:54Z | 2026-12-07T06:45:20Z | 3.0 |
| Phase 8: Samples (`S-001`–`S-004`) | `done` | 2026-12-07T06:50:35Z | 2026-12-07T06:51:05Z | 6.0 |
| Phase 9: Readout, QA & validation | `done` | 2026-12-07T06:51:30Z | 2026-12-07T06:53:00Z | 2.5 |
| **Total Assessment (Phases 1–9)** | **`done`** | **2026-12-07T06:17:47Z** | **2026-12-07T06:53:00Z** | **31.0 / 60.0** |

## Known Omissions, Failures & Policy Conflicts
- **Independent fresh-session audit**: `not_run` (no external reviewer session available; labeled same-session quality check recorded in `reports/independent-audit.md`).
- **Real-data / deployed-object sample parity**: `not_run` (Lakehouse Federation unavailable to VM-local SQL Server; approved Option A synthetic fixture parity passed 4/4).
- **Power BI embedded `DataModel`**: `skipped` per policy (`DEC-005`, `Q-002`).
- **Destination repo check conflict**: `validation/static/run_all_checks.py` flags `[forbidden-content]` on assessment files mentioning Databricks/Unity Catalog/Lakeflow; accepted by owner (`DEC-006`).

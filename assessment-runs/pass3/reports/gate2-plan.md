# Gate 2 — Assessment Plan, Production Pack & Sample Proposal

- **Run ID**: `e1-wwi-pass3`
- **Session ID**: `devin-2bb44c2c943841e1b87da118275714a6`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Budget**: 60 ACUs total (usage window default: 90 days; proposed samples: 4)

## 1. First-Pass Inventory & Updated Counts Since Gate 1

Intake corrections & updated counts since Gate 1 (within existing approved scope and access matrix — no new Gate 1 required):
- **SSIS**: Combined `wwi-ssis/` (`Daily ETL.dtproj`, 1 package) + `ssis/` (17 enterprise projects, 205 packages) = **18 projects, 206 packages, and 214 data-flow pipelines (`etl_step`)** = 420 SSIS assets.
- **SQL Server live non-prod catalogs**: 873 assets across 3 databases (`sql-oltp` 279, `sql-dw` 328, `sql-staging` 266) + 13 static roles in `sql-security`. Note: `sys.dm_db_partition_stats` required `VIEW DATABASE PERFORMANCE STATE` (`Msg 262`), so safe row/size stats were collected via `sys.partitions` + `sys.allocation_units`.
- **SQL Agent**: 12 jobs parsed (including 2 calendar-sensitive jobs: `WWI - Month End`, `WWI - Finance Close`).
- **SSAS**: 1 canonical cube (`WWI-SSASMD`) + 10 canonical dimensions (8 machine-specific IDE copies excluded).
- **Power BI**: 2 reports (`WWI-SalesOrders`, `WWIDW-Sales`, 15 total visuals); embedded `DataModel` not opened (`DEC-005`).
- **Totals**: **1,331 canonical assets**, **2,488 lineage edges** (1,979 resolved, 509 unresolved), **21 orchestration entries** (12 SQL Agent jobs + 9 SSIS master roots).
- **First-pass complexity tiers**: `LOW`: 1,069 | `MEDIUM`: 169 | `HIGH`: 63 | `VERY_HIGH`: 30.

## 2. Production Pack Plan (DBA-Run Scripts)

- **DBA scripts path**: `assessment-runs/pass3/prod-pack/scripts/`
  - `01_export_objects_and_digests.sql` (dry-run **PASS** on non-prod; comparable `HASHBYTES('SHA2_256', m.definition)` already captured for non-prod in `exports/sqlserver/*/nonprod_digests.json`)
  - `02_export_safe_stats.sql` (dry-run **PASS** on non-prod)
  - `03_export_grants.sql` (dry-run **PASS** on non-prod)
  - `04_export_query_store_usage_90d.sql` (requires `VIEW DATABASE PERFORMANCE STATE`; DBA runs in prod)
  - `05_export_agent_and_ssis_history_90d.sql` (msdb + SSISDB; DBA runs in prod)
  - `README.md` (instructions + manifest contract)
- **Expected delivery**: DBA runs scripts against production, verifies no sensitive literals/PII/rows are included, hashes files, and attaches them in this session.

## 3. Proposed Conversion Samples (4 Picks) & Alternate Parity Route

All sample conversions write exclusively to `devin_dev.e1_pass3_samples` (isolated sandbox). No production or `mig_sqlserver_ssis` writes.

| Sample ID | Asset ID | Tier (Score) | Target Object | Pattern | Key Risks / Issues | Est. ACU |
| --- | --- | --- | --- | --- | --- | ---: |
| `S-001` | `sql-dw:view:report.vw_dailysalestrend` | `LOW` (8) | `devin_dev.e1_pass3_samples.vw_daily_sales_trend` | `uc_view` | Reporting view over `Aggregate.Daily Sales Summary` | 1.5 |
| `S-002` | `sql-dw:procedure:integration.usp_refreshaggregatedailysales` | `MEDIUM` (43) | `devin_dev.e1_pass3_samples.agg_daily_sales_summary` | `proc-to-sql-pipeline` | `PARSE_GAP`; upstream producer for `S-001` (source-to-consumer chain) | 2.5 |
| `S-003` | `sql-dw:procedure:integration.usp_migratestagedcustomerdatav2` | `HIGH` (63) | `devin_dev.e1_pass3_samples.dim_customer` | `scd2-merge` | `CURSOR`, `LOOP`, `TEMP_DATA`, `MERGE` | 3.5 |
| `S-004` | `sql-dw:procedure:integration.usp_loadfactsale` | `VERY_HIGH` (78) | `devin_dev.e1_pass3_samples.fact_sale` | `fact-load-sql` | `CURSOR`, `LOOP`, `TEMP_DATA`, `XML_JSON`, `PARSE_GAP` | 4.5 |

### Proposed Alternate Sample Parity Route (Replacing Unavailable Lakehouse Federation)

Because Lakehouse Federation cannot reach the VM-local non-prod SQL Server (`127.0.0.1:14331`), we propose:
- **Option A (Recommended)**: **Deterministic synthetic fixture parity on both engines** — run the exact same deterministic synthetic input fixture (fixed seed, zero real rows) through both the legacy T-SQL logic on local SQL Server (`e1-wwi-nonprod`) and the converted Databricks SQL logic in `devin_dev.e1_pass3_samples` via Databricks SQL Warehouse (`6dc4b80538621b7b`). Verify schema, row count, column aggregates, and keyed hashes (`row_values_allowed: false`). Results will be explicitly labeled **synthetic fixture parity only** (real-data parity marked `not_run`).
- **Option B (Alternative)**: One-time anonymized/aggregate-only non-prod extract into `devin_dev.e1_pass3_samples` (requires explicit owner approval of copy scope, retention, and cleanup).

## 4. Provisional Validator Files Notice

To allow `scripts/validate.py` verification before Gate 2, `inventory/target-map.json` (`mappings: []`) and `inventory/work-packages.json` (`packages: []`) currently contain valid provisional empty arrays, and `inventory/verification-spec.json` contains draft `not_run` specs. Empty arrays mean **not yet run** (Decide and Sample phases follow Gate 2 + prod pack intake), not zero mappings or packages.

## 5. Blocking Question for Gate 2

- **`Q-001` (Blocking)**: Approve **Option A (deterministic synthetic fixture parity on both engines)** as the alternate sample parity route for `S-001`..`S-004`? (Non-blocking questions `Q-002`..`Q-004` are tracked in `inventory/open-questions.json`.)

## Gate 2 Approval Request

Please review this plan and the DBA scripts under `assessment-runs/pass3/prod-pack/scripts/`. To release Gate 2 (and confirm `Q-001`), approve PR #3 or reply:

`Gate 2 approved` (plus confirmation of Option A for `Q-001`, and attach the DBA production pack outputs when ready).

## Approval Record (Devin fills this in)

- Gate, run ID, session ID and reviewed revision or checksum: Gate 2, `e1-wwi-pass3`, `devin-2bb44c2c943841e1b87da118275714a6`, commit `d497087e4a4ca6a3dc98b5ac55dadbbfe8ffe5c7` (PR #3)
- Approver and role: Parent Devin Session (`devin-d3493c2d48894a47900ad71a8131acc3`), Technical Owner
- Approval link and timestamp: Chat message `event-01a24f391c507e41ad2c9b02cce0c60e` at `2026-12-07T06:37:52Z`
- Blocking questions and the evidence that closes them: `Q-001` closed by `event-01a24f391c507e41ad2c9b02cce0c60e` — Option A approved (deterministic synthetic fixture parity on both local SQL Server non-prod and Databricks `devin_dev.e1_pass3_samples`, labeled synthetic-fixture-parity-only).

# Gate 1 — Access Verification & Scope Signoff

- **Run ID**: `e1-wwi-pass3`
- **Session ID**: `devin-2bb44c2c943841e1b87da118275714a6`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Workspace Manifest**: `estate.yaml` (under `assessment-runs/pass3/`)
- **Probe Window (UTC)**: `2026-12-07T06:18:10Z` – `2026-12-07T06:18:45Z`

## Summary

- **Required probes**: 14 / 14 **PASSED** for the agreed scope and access modes (live non-prod SQL Server for OLTP/DW metadata+read and Staging metadata-only; static Git source exports for SSDT, SSIS, SQL Agent, SSAS, SQL Security, and safe non-model Power BI metadata; live Databricks CLI/Statements API for `devin_dev` and `mig_sqlserver_ssis`).
- **Optional / unavailable routes recorded (non-blocking for Gate 1)**:
  1. `sys.sql_expression_dependencies` bulk view denied (`Msg 229`) on all 3 SQL Server databases for `e1_metadata_reader`; narrower `sys.dm_sql_referenced_entities`, `sys.sql_modules`, `sys.foreign_keys`, and `sys.synonyms` probes **PASSED** (see `DEC-002`).
  2. `WideWorldImportersStaging` is **metadata-only** (`VIEW DEFINITION = 1`, `SELECT` on `stg.Order = 0`); no staging row reads will be attempted (see `DEC-003`).
  3. **Lakehouse Federation** from Databricks cloud to the VM-local non-prod SQL Server (`127.0.0.1:14331`) is **unavailable**; pre-existing workspace foreign catalogs (`wwi_sqlserver_*`) belong to another environment and were not probed. An alternate sample parity route will be proposed at Gate 2 (see `DEC-004`).
  4. **Power BI embedded `DataModel`** is present in both `.pbix` archives (`WWI-SalesOrders.pbix`, `WWIDW-Sales.pbix`); per policy, `DataModel` was **not opened** and model internals are marked unavailable unless a separate safe metadata export is supplied (see `DEC-005`).
- **Production access**: Zero production systems or credentials probed. Production metadata will be delivered only via the DBA-run production pack after Gate 2.
- **Destination repo checks**:
  - Baseline (`137c0c044ae9f19e3e29f16dabe02a7a863d2fce`): `python3 validation/static/run_all_checks.py` passed (0 failures, 0 warnings); `python3 validation/checks/run_deep_checks.py` exited 0 with pre-existing repo warnings.
  - Post-write (`assessment-runs/pass3/`): `python3 validation/static/run_all_checks.py` failed with 13 `[forbidden-content]` errors across `assessment-runs/pass3/` (`estate.yaml`, `.assessment/00..07`, `inventory/_state/units/phase1-gate1-access.json`, `reports/gate1-access.md`) because the legacy repo's static checker forbids references to `Databricks`, `Unity Catalog`, and `Lakeflow`. Per owner intake acceptance (`DEC-006`), the checker was not modified and content was not obscured.

## Per-Grant Access Probe Matrix

| # | System ID | Operation | Env / Mode | Required | Result | Safe Evidence & Details | Timestamp (UTC) | Owner / Fix |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `sql-oltp` | Login identity, least-privilege check & anchor metadata (`Sales.Orders`, `Integration.GetOrderUpdates`) | `non-prod` (live) | Required | **PASS** | `e1_metadata_reader` on SQL Server `16.0.4315.2`; `VIEW DEFINITION=1`, `CREATE TABLE=0`, `sysadmin=0`; both anchors visible (`has_def=1` on proc); catalog counts: 120t / 19v / 65p / 338fk / 101 `sql_modules`. | 2026-12-07T06:18:12Z | DBA (no fix needed) |
| 2 | `sql-oltp` | Zero-row safe read check (`SELECT TOP 0 OrderID FROM Sales.Orders`) | `non-prod` (live) | Required | **PASS** | Returned header `OrderID` with 0 rows; confirms sample read access. | 2026-12-07T06:18:32Z | DBA (no fix needed) |
| 3 | `sql-dw` | Login identity, least-privilege check & anchor metadata (`Fact.Sale`, `Integration.usp_LoadFactSale`) | `non-prod` (live) | Required | **PASS** | `e1_metadata_reader`; `VIEW DEFINITION=1`, `CREATE TABLE=0`, `sysadmin=0`; both anchors visible (`has_def=1` on proc); catalog counts: 133t / 32v / 113p / 93fk / 147 `sql_modules`. | 2026-12-07T06:18:12Z | DBA (no fix needed) |
| 4 | `sql-dw` | Narrow dependency DMV (`sys.dm_sql_referenced_entities('Report.vw_DailySalesTrend','OBJECT')`) | `non-prod` (live) | Required | **PASS** | Returned `Aggregate.Daily Sales Summary` references (fallback for denied bulk view #15). | 2026-12-07T06:18:32Z | DBA (no fix needed) |
| 5 | `sql-dw` | Zero-row safe read check (`SELECT TOP 0 [Sale Key] FROM Fact.Sale`) | `non-prod` (live) | Required | **PASS** | Returned header `Sale Key` with 0 rows; confirms sample read access. | 2026-12-07T06:18:32Z | DBA (no fix needed) |
| 6 | `sql-staging` | Login identity & metadata catalog check (`stg.Order`, `err.RejectedConstraintViolation`) | `non-prod` (metadata-only) | Required | **PASS** | `VIEW DEFINITION=1`, `CREATE TABLE=0`, `sysadmin=0`; 157t / 18v / 72p / 4fk / 6syn / 97 `sql_modules` across `err`, `etl`, `raw`, `ref`, `stg`, `work`. | 2026-12-07T06:18:32Z | DBA (no fix needed) |
| 7 | `sql-oltp` / `sql-dw` | SSDT project manifests (`WideWorldImporters.sqlproj`, `WideWorldImportersDW.sqlproj`) | `export-only` (Git) | Required | **PASS** | Readable at pinned commit `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`: `WideWorldImporters.sqlproj` (42,773 B, sha16 `02f4e2a7d0afbd03`), `WideWorldImportersDW.sqlproj` (9,356 B, sha16 `1a2a40e8fae0665d`). | 2026-12-07T06:18:40Z | DE (no fix needed) |
| 8 | `sql-security` | SQL Server security & role scripts (`sqlserver/security/`) | `export-only` (Git) | Required | **PASS** | 6 SQL scripts + `README.md` readable at pinned commit. | 2026-12-07T06:18:40Z | DE (no fix needed) |
| 9 | `ssis-legacy` | SSIS project manifests & orchestration plan (`Daily ETL.dtproj`, `ssis/orchestration-plan.json`, 17 `.dtproj` / 205 `.dtsx`) | `export-only` (Git) | Required | **PASS** | `Daily ETL.dtproj` (15,030 B, sha16 `8c25a1943167def4`), `ssis/orchestration-plan.json` (162,356 B, sha16 `20eebcb247996368`); static check verified 17 projects / 205 packages. | 2026-12-07T06:18:35Z | DE (no fix needed) |
| 10 | `sql-agent` | SQL Agent job & schedule scripts (`sqlserver/agent/`) — read-only inspection | `export-only` (Git) | Required | **PASS** | 16 SQL files readable; 12 job scripts contain `sp_add_schedule` + `sp_attach_schedule` (0 `sp_add_jobschedule`). Not executed. | 2026-12-07T06:18:35Z | DE (no fix needed) |
| 11 | `ssas-md` | SSAS Multidimensional manifest (`WideWorldImportersMultidimensionalCube.dwproj`) | `export-only` (Git) | Required | **PASS** | Readable (5,902 B, sha16 `ca053c71e3b74a84`); `.ds`, `.dsv`, `.dim`, `.cube`, `.partitions` present. | 2026-12-07T06:18:35Z | DE (no fix needed) |
| 12 | `pbi-reports` | Safe PBIX zip manifest & non-model metadata (`WWI-SalesOrders.pbix`, `WWIDW-Sales.pbix`) | `export-only` (Git, non-model only) | Required | **PASS** | Zip headers parsed without opening `DataModel`: `WWI-SalesOrders.pbix` (sha16 `088140f45c294824`), `WWIDW-Sales.pbix` (sha16 `18b406c7392f6e74`); both have `Report/Layout` & `Metadata`. | 2026-12-07T06:18:35Z | DE (no fix needed) |
| 13 | `dbx-target` | Databricks identity, SQL Warehouse constant query, and target catalog visibility (`mig_sqlserver_ssis`) | `non-prod` (live) | Required | **PASS** | Principal `c11e1fd8-d2cd-4875-9bfc-7214af64ca4f` ("Devin"); Statements API `SELECT 1, current_user()` on warehouse `6dc4b80538621b7b` succeeded; `mig_sqlserver_ssis` 4 slice schemas visible. | 2026-12-07T06:18:10Z | DE (no fix needed) |
| 14 | `dbx-target` | Writable sandbox catalog grant inspection (`devin_dev`, no sample deployed) | `non-prod` (live) | Required | **PASS** | `databricks grants get catalog devin_dev` confirms `account users` has `ALL_PRIVILEGES`. | 2026-12-07T06:18:10Z | DE (no fix needed) |
| 15 | `sql-oltp` / `sql-dw` / `sql-staging` | Bulk dependency view `sys.sql_expression_dependencies` | `non-prod` (live) | Optional | **FAIL** | `Msg 229`: SELECT denied on `sys.sql_expression_dependencies` in all 3 DBs for `e1_metadata_reader`. Mitigated by probe #4 (`dm_sql_referenced_entities` + `sql_modules` + static parsing). | 2026-12-07T06:18:30Z | Accepted least-privilege boundary (`DEC-002`) |
| 16 | `sql-staging` | Zero-row `SELECT TOP 0 * FROM stg.[Order]` | `non-prod` (metadata-only) | Optional | **FAIL** | `Msg 229`: SELECT denied on `stg.Order` (`stg_select=0`). Staging treated as metadata-only (`DEC-003`). | 2026-12-07T06:18:32Z | Accepted metadata-only boundary (`DEC-003`) |
| 17 | `pbi-reports` | Embedded PBIX `DataModel` metadata | `export-only` | Optional | **UNAVAILABLE** | Both PBIX files contain embedded `DataModel`; not opened per safety policy (`DEC-005`). | 2026-12-07T06:18:35Z | Owner may optionally provide separate safe BIM/TMDL export |
| 18 | `dbx-target` | Lakehouse Federation to local non-prod SQL Server (`127.0.0.1:14331`) | `non-prod` | Optional | **UNAVAILABLE** | Databricks cloud cannot reach VM loopback `127.0.0.1:14331` (`DEC-004`). Alternate sample parity route will be proposed at Gate 2. | 2026-12-07T06:18:35Z | Alternate route proposed at Gate 2 |
| 19 | Production SQL / SSISDB / msdb | Production metadata pack delivery | `file-delivery` (DBA-run) | Deferred (Gate 2) | **NOT PROBED** | Production systems are never probed by Devin; DBA recipes will be proposed at Gate 2. | — | DBA after Gate 2 |

## Open Blockers

- None. All 14 required Gate 1 probes passed for the agreed scope and access modes.

## Gate 1 Approval Request

Please review `reports/gate1-access.md` and `estate.yaml` on the run PR (`run/e1-wwi-pass3` -> `main`). To release Gate 1 and authorize Phase 2 (Discovery & First-Pass Inventory/Lineage), approve the PR or reply:

`Gate 1 approved`

## Approval Record (Devin fills this in)

- Gate, run ID, session ID and reviewed revision or checksum: Gate 1, run `e1-wwi-pass3`, session `devin-2bb44c2c943841e1b87da118275714a6`, commit `f2a7537881baf5ae1ce34c9e71290e0574b698e0` (PR #3)
- Approver and role: Parent Devin Session (`devin-d3493c2d48894a47900ad71a8131acc3`), Technical Owner
- Approval link and timestamp: Session reply `event-01a24f2d014c7350955f7f38d97a9512` (`Gate 1 approved`) at `2026-12-07T06:24:49Z`
- Blocking questions and the evidence that closes them: None (0 blocking questions at Gate 1)

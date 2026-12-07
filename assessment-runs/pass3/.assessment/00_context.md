# 00 Context

- **Purpose**: Problem statement, scope, contacts, pinned source/target revisions, approval route, deliverables, and time/budget limits for assessment run `e1-wwi-pass3`.
- **Owner**: Assessment orchestrator (Devin session `devin-2bb44c2c943841e1b87da118275714a6`).
- **Update format**: Append-only revision notes below; keep verified observations separate from assumptions.

## Run Identity

- **Run ID**: `e1-wwi-pass3`
- **Session ID**: `devin-2bb44c2c943841e1b87da118275714a6`
- **Parent Session (Technical Owner / DE / DBA)**: `devin-d3493c2d48894a47900ad71a8131acc3`
- **Plugin Version**: `estate-assess@0.3.0` (`Cognition-Partner-Workshops-mirror/dbx-migration-assessment-plugin`, tag `v0.3.0`, commit `aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Approval Channel**: Run session (`devin-2bb44c2c943841e1b87da118275714a6`) and run PR on `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform` (`run/e1-wwi-pass3` -> `main`).

## Problem and Scope

### Observed Inputs (Pinned)

1. **Legacy estate (read-only input)**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform` at commit `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`.
   - **In scope**:
     - SQL Server databases: `WideWorldImporters` (OLTP), `WideWorldImportersDW` (DW), `WideWorldImportersStaging` (Staging/Control) — live local non-prod SQL Server 2022 (`16.0.4315.2`, loopback `127.0.0.1:14331`, container `e1-wwi-nonprod`) plus source-controlled `wwi-ssdt/`, `wwi-dw-ssdt/`, and `sqlserver/` (excluding nothing under `sqlserver/`).
     - SSIS: `wwi-ssis/` and `ssis/` (source-controlled definitions as exports; no live SSIS server).
     - SQL Server Agent jobs: `sqlserver/agent/` (source-controlled definitions as exports; no live SQL Agent on Linux non-prod).
     - SSAS Multidimensional: `wwi-ssasmd/` (source-controlled definitions as exports; no live SSAS server).
     - Power BI: `power-bi-dashboards/` (`WWI-SalesOrders.pbix`, `WWIDW-Sales.pbix`; export-only; both contain embedded `DataModel` so model internals are not opened).
   - **Out of scope**:
     - `oracle/`
     - Anything under `assessment-runs/` outside `assessment-runs/pass3/`.
2. **Migration target context (read-only)**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration` at commit `92f6e39d4fcefc6a6b02eaf8464949a89e1382c6` (target catalog `mig_sqlserver_ssis`).
3. **Databricks workspace**: Service principal `c11e1fd8-d2cd-4875-9bfc-7214af64ca4f` ("Devin"), `Serverless Starter Warehouse` (`6dc4b80538621b7b`), writable sandbox catalog `devin_dev`, read-only target reference catalog `mig_sqlserver_ssis`.

### Approved Write Destination

- **Repo**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform`
- **Branch**: `run/e1-wwi-pass3` (branched from `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`)
- **Allowed write root**: `assessment-runs/pass3/` ONLY. Never modify any file outside `assessment-runs/pass3/`.
- **PR policy**: One run PR from `run/e1-wwi-pass3` to `main` (reused for Gate 1, Gate 2, and final delivery). Do not merge; technical owner merges.
- **Child session handoff**: No child sessions planned for Phase 1; if spawned later, pass absolute paths under `assessment-runs/pass3/` (read-only on source files outside `assessment-runs/pass3/`).
- **Destination baseline & post-write checks**:
  - Baseline (`137c0c044ae9f19e3e29f16dabe02a7a863d2fce`): `python3 validation/static/run_all_checks.py` -> PASS (0 failures, 0 warnings); `python3 validation/checks/run_deep_checks.py` -> Exit 0 with pre-existing repo warnings.
  - Post-write (`assessment-runs/pass3/` added): `python3 validation/static/run_all_checks.py` -> FAIL (`[forbidden-content]`, 13 failures across `assessment-runs/pass3/` because the legacy repo's static checker forbids references to `Databricks`, `Unity Catalog`, and `Lakeflow`). Per owner intake direction ("the owner has accepted that conflict for this test"), the checker was not modified and findings were not hidden; conflict is reported at Gate 1 (`DEC-006`).

### Budget and Time Limits

- **Run budget**: 60 ACUs total (including samples). Organization ACU cap is not exposed via local CLI/API; using approved run budget of 60 ACUs and tracking estimated phase spend alongside UTC wall/active timestamps.
- **Usage window**: 90 days (default per `assess-setup`; confirmed at Gate 2).
- **Sample count**: 4 proposed samples (default per `assess-setup`; confirmed at Gate 2).
- **Customer-side non-prod setup (excluded from assessment phases)**: `2026-12-07T06:14:51Z` to `2026-12-07T06:17:32Z` (02m41s).

### Assumptions and Unknowns

- Production usage history, deployed production object checksums, and SQL Agent/SSIS run history are **unknown** until DBA production pack intake after Gate 2.
- Power BI embedded `DataModel` internals are **unavailable** without a separate safe metadata export (e.g., BIM/TMDL/DMV export); only non-model PBIX metadata (`Report/Layout`, `Metadata`, zip manifest) is inspectable.
- Lakehouse Federation from Databricks cloud to the VM-local SQL Server (`127.0.0.1:14331`) is **unavailable**; an alternate sample parity route (approved safe non-prod extract/copy or synthetic fixture parity in `devin_dev`) will be proposed at Gate 2.
- Pre-existing foreign catalogs (`wwi_sqlserver_oltp`, `wwi_sqlserver_dw`, `wwi_sqlserver_staging`) in the Databricks workspace belong to another demo setup and are NOT treated as our approved non-prod SQL Server route.

# 06 Decisions

- **Purpose**: Append-only log of assessment decisions, alternatives considered, rationale, impact, evidence, UTC timestamps, and owners.
- **Owner**: Assessment orchestrator (`e1-wwi-pass3`).
- **Update format**: Append-only; never rewrite prior decisions.

## DEC-001 — Assessment Workspace Layout and Ledger Extensions (2026-12-07T06:19:00Z)

- **Owner**: Assessment orchestrator
- **Decision**: Use `.md` extension for `.assessment/00_context.md` through `07_runbook.md`, YAML for `estate.yaml`, and JSON for `inventory/_state/run.json` and `inventory/_state/units/*.json`, all under `assessment-runs/pass3/`.
- **Alternatives**: Extensionless files or separate repo checkout.
- **Rationale**: `assess-setup` permits choosing ledger extensions and placing the assessment root in an approved folder on an approved branch (`run/e1-wwi-pass3`).
- **Impact**: All files outside `assessment-runs/pass3/` remain untouched at commit `137c0c044ae9f19e3e29f16dabe02a7a863d2fce`.

## DEC-002 — Narrow SQL Dependency Extraction Fallback for `e1_metadata_reader` (2026-12-07T06:19:00Z)

- **Owner**: Assessment orchestrator
- **Decision**: Record `sys.sql_expression_dependencies` as denied (`Msg 229`) for `e1_metadata_reader` on all three databases, and use `sys.dm_sql_referenced_entities`, `sys.sql_modules`, `sys.foreign_keys`, `sys.synonyms`, and static T-SQL parsing as the approved narrower dependency route.
- **Alternatives**: Request broader server/database privileges on `e1_metadata_reader`.
- **Rationale**: Per `assess-access-verify`, do not widen privileges when a narrower approved check succeeds; `sys.dm_sql_referenced_entities('Report.vw_DailySalesTrend', 'OBJECT')` and `sys.sql_modules` both succeeded under least privilege.
- **Impact**: Dependency extraction in Phase 2 will combine per-object `sys.dm_sql_referenced_entities`, `sys.foreign_keys`, `sys.synonyms`, and static DDL/module parsing; dynamic SQL and cross-database references will be explicitly tracked in `lineage.json` unresolved items if not statically resolvable.

## DEC-003 — Staging Database Metadata-Only Scope (2026-12-07T06:19:00Z)

- **Owner**: Assessment orchestrator
- **Decision**: Classify `WideWorldImportersStaging` (`sql-staging`) as `non-prod-live-metadata-only` (`VIEW DEFINITION = 1`, `SELECT` on `stg.Order = 0`).
- **Alternatives**: Request `SELECT` grant on staging tables.
- **Rationale**: `e1_metadata_reader` was provisioned with metadata-only access on `WideWorldImportersStaging` (`VIEW DEFINITION = 1`, `SELECT = 0`), which is sufficient for catalog/DDL discovery without row reads.
- **Impact**: No sample row reads or sample parity against `WideWorldImportersStaging` tables; sample verification will target OLTP (`WideWorldImporters`) and DW (`WideWorldImportersDW`) where `SELECT` is granted.

## DEC-004 — Lakehouse Federation Marked Unavailable for Local Non-Prod SQL Server (2026-12-07T06:19:00Z)

- **Owner**: Assessment orchestrator
- **Decision**: Mark Lakehouse Federation from Databricks to the local non-prod SQL Server (`127.0.0.1:14331`) as unavailable, and do not probe or rely on pre-existing workspace foreign catalogs (`wwi_sqlserver_*`).
- **Alternatives**: Expose local container publicly (forbidden) or use pre-existing unrelated `wwi_sqlserver_*` foreign catalogs (wrong source instance).
- **Rationale**: Databricks cloud cannot reach VM loopback `127.0.0.1:14331`, and `NONPROD-SETUP.md` forbids public binding or asserting Federation parity without testing an approved route.
- **Impact**: An alternate sample parity route (safe one-time non-prod aggregate/sample extract or synthetic fixture parity in `devin_dev`) will be proposed for approval at Gate 2.

## DEC-005 — Power BI Embedded DataModel Exclusion (2026-12-07T06:19:00Z)

- **Owner**: Assessment orchestrator
- **Decision**: Do not open the embedded `DataModel` binary inside `WWI-SalesOrders.pbix` or `WWIDW-Sales.pbix`; treat PBIX semantic model internals as unavailable unless the owner supplies a separate safe metadata export.
- **Alternatives**: Inspect `DataModel` binary (forbidden by `assess-access-verify` and plugin README).
- **Rationale**: Both PBIX archives contain an embedded `DataModel` entry, which may contain cached row data.
- **Impact**: Power BI discovery will rely on safe non-model PBIX entries (`Report/Layout`, `Metadata`, `README.md`) and mark model-level DAX/M lineage gaps explicitly.

## DEC-006 — Destination Repo `[forbidden-content]` Static Check Conflict (2026-12-07T06:20:30Z)

- **Owner**: Technical Owner (pre-accepted in intake) / Assessment orchestrator
- **Decision**: Continue publishing under `assessment-runs/pass3/` on `run/e1-wwi-pass3` without editing `validation/static/run_all_checks.py` or obscuring Databricks/Unity Catalog/Lakeflow terms.
- **Alternatives**: Move output to a separate repo or edit the legacy repo checker (forbidden by `assess-setup` and intake write boundary).
- **Rationale**: `validation/static/run_all_checks.py` flags `Databricks`, `Unity Catalog`, and `Lakeflow` under `[forbidden-content]` (13 failures across `assessment-runs/pass3/`). The technical owner explicitly accepted this conflict for E1 pass 3.
- **Impact**: Reported in `reports/gate1-access.md` and Gate 1 message; will be rechecked before publishing materially changed output.

## DEC-007 — Production Pack Reconciliation & Synthetic Usage Exclusion (2026-12-07T06:42:56Z)
- **Decision**: Keep `coverage.prod_objects: null` (`provisional: true`), populate `coverage.assessed` (827) + `coverage.unresolved` (3) = 830 confirmed prod objects, keep `usage_tier: "unknown"` / `executions: null`, and assign 0 `Retire` dispositions.
- **Rationale**: Observed Query Store window is < 1 day (`coverage_days: 0`), synthetic usage files are `synthetic_fixture` (excluded from usage/retirement per `assess-prod-pack`), and SSIS/SSAS/Power BI have no live prod server (`validate.py` rejects integer `prod_objects` when any asset has `presence.prod: null`).

## DEC-008 — Gate 2 Approved Option A: Synthetic Fixture Parity for Samples S-001..S-004 (2026-12-07T06:51:05Z)
- **Decision**: Executed all 4 approved samples (`S-001`–`S-004`) in `devin_dev.e1_pass3_samples` against inline T-SQL models on local non-prod SQL Server over identical deterministic synthetic fixtures; labeled all results `synthetic fixture parity only` and kept real-data / deployed-object parity `not_run`.
- **Rationale**: Approved by Technical Owner at Gate 2 (`event-01a24f391c507e41ad2c9b02cce0c60e`, `Q-001`) because Lakehouse Federation cannot reach VM-local SQL Server (`127.0.0.1:14331`).

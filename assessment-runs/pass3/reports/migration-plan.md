# Migration Plan & Wave Structure
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

## 1. Target Conventions
- **Naming convention**: `mig_sqlserver_ssis.<domain_slice>_{bronze|silver|gold|evidence}.<snake_case_object> (samples write only to devin_dev.e1_pass3_samples.<snake_case_object>)`
- **Catalog policy**: All proposed production targets under `mig_sqlserver_ssis` are **proposals only** (not approved for write). All sample executions wrote exclusively to `devin_dev.e1_pass3_samples`.

## 2. Dispositions Summary
| Disposition | Count | Rule Basis |
| --- | ---: | --- |
| `Migrate` | 1280 | R6-default in-scope SQL/SSIS/Agent assets |
| `Refactor` | 48 | R5-refactor (`VERY_HIGH`, `HIGH` with blocker, SSAS `NO_EQUIVALENT`) |
| `Repoint` | 2 | R4-consumer (Power BI reports) |
| `Undecided` | 4 | 3 `prod_only` without DDL + 1 `nonprod_only` (`Q-005`) |
| `Retire` | 0 | No complete 90-day observed usage window or owner approval |

## 3. Dependency-Ordered Waves (6 Waves, 85 Work Packages)
| Wave | Scope | Packages | Assets | P50 ACU | P90 ACU |
| ---: | --- | ---: | ---: | ---: | ---: |
| Wave 1 | UC Schemas & Governance Foundation + 4 Approved Samples (`S-001`–`S-004`) | 7 | 62 | 15.7 | 35.3 |
| Wave 2 | Bronze/Silver Delta Tables & Sequences (domain-grouped) | 27 | 477 | 71.8 | 167.6 |
| Wave 3 | SQL Views, Functions, Triggers & Synonyms | 5 | 100 | 19.7 | 45.1 |
| Wave 4 | SQL Stored Procedures (domain-grouped) | 17 | 246 | 147.9 | 333.0 |
| Wave 5 | SSIS Packages & Data-Flow Pipelines -> Lakeflow Declarative Pipelines | 25 | 420 | 70.5 | 163.7 |
| Wave 6 | SSAS Semantic Redesign, Power BI Repoint, Databricks Jobs Orchestration & Drift Resolution | 4 | 29 | 6.3 | 14.4 |
| **Total** | **All waves (planning range, not a quote)** | **85** | **1334** | **331.9** | **759.1** |

## 4. Approved Sample Verification Results (Synthetic Fixture Parity Only)
Lakehouse Federation cannot reach VM-local SQL Server (`127.0.0.1:14331`). Per Gate 2 `Q-001` Option A, all 4 samples ran on identical deterministic synthetic fixtures on both local non-prod SQL Server (inline T-SQL model) and Databricks `devin_dev.e1_pass3_samples`. **Real-data parity and deployed-object checks remain `not_run`.**

| Sample | Asset | Tier | Target (`devin_dev.e1_pass3_samples`) | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| `S-001` | `sql-dw:view:report.vw_dailysalestrend` | `LOW` | `devin_dev.e1_pass3_samples.vw_daily_sales_trend` | **pass** (synthetic fixture parity only) | `samples/S-001_evidence.json` |
| `S-002` | `sql-dw:procedure:integration.usp_refreshaggregatedailysales` | `MEDIUM` | `devin_dev.e1_pass3_samples.agg_daily_sales_summary` | **pass** (synthetic fixture parity only) | `samples/S-002_evidence.json` |
| `S-003` | `sql-dw:procedure:integration.usp_migratestagedcustomerdatav2` | `HIGH` | `devin_dev.e1_pass3_samples.dim_customer` | **pass** (synthetic fixture parity only) | `samples/S-003_evidence.json` |
| `S-004` | `sql-dw:procedure:integration.usp_loadfactsale` | `VERY_HIGH` | `devin_dev.e1_pass3_samples.fact_sale` | **pass** (synthetic fixture parity only) | `samples/S-004_evidence.json` |

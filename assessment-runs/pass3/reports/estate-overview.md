# Estate Overview — WideWorldImporters Migration Assessment
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

## Executive Summary (5-Minute Read)
The in-scope WideWorldImporters estate contains **1334 canonical assets** across 8 legacy systems, connected by **2935 lineage edges** (2426 resolved, 509 unresolved) and **22 orchestration entries** (13 SQL Agent jobs + 9 SSIS master roots).

- **Production coverage**: **830 confirmed production objects** (827 assessed SQL objects + 3 `prod_only` unresolved objects) are reconciled from complete SQL Server catalogs and partial SQL Agent history. Overall `coverage.prod_objects` remains `null` (`provisional: true`) because live SSIS, SSAS, and Power BI production servers do not exist.
- **Dispositions**: **1280 Migrate**, **48 Refactor**, **2 Repoint**, **4 Undecided**, and **0 Retire** (no complete 90-day observed usage window exists).
- **Top risks**: (1) SSAS Multidimensional MDX cube (`NO_EQUIVALENT` critical blocker); (2) 30 `VERY_HIGH` and 63 `HIGH` complexity assets with cursors, loops, temp tables, dynamic SQL, and SSIS script tasks; (3) 5 prod-vs-nonprod drift items (`Q-005`); (4) Power BI embedded DataModels uninspected per safety policy (`Q-002`); (5) 3 calendar-sensitive SQL Agent jobs (`WWI - Month End`, `WWI - Finance Close`, `WWI - Calendar Close Verification`).
- **Waves & effort**: **6 dependency-ordered waves / 85 work packages** (planning range **331.9–759.1 ACU**; SQL tiers calibrated from `n=1` synthetic-fixture samples per tier, non-SQL tiers uncalibrated defaults).
- **Sample verification**: All 4 Gate 2 samples (`S-001`–`S-004`, spanning `LOW` to `VERY_HIGH`) **passed synthetic fixture parity** between local SQL Server non-prod and Databricks `devin_dev.e1_pass3_samples` (real-data parity `not_run` because Lakehouse Federation cannot reach VM-local SQL Server).

## Systems & Asset Kind Breakdown
| System | Assets |
| --- | ---: |
| `pbi-reports` | 2 |
| `sql-agent` | 13 |
| `sql-dw` | 328 |
| `sql-oltp` | 281 |
| `sql-security` | 13 |
| `sql-staging` | 266 |
| `ssas-md` | 11 |
| `ssis-legacy` | 420 |

| Asset Kind | Count |
| --- | ---: |
| `etl_job` | 13 |
| `etl_step` | 214 |
| `function` | 18 |
| `other` | 24 |
| `package` | 206 |
| `procedure` | 251 |
| `report` | 2 |
| `role` | 22 |
| `schema` | 36 |
| `semantic_model` | 1 |
| `sequence` | 67 |
| `table` | 410 |
| `view` | 70 |

## Complexity Tiers, Assessment Depth & Drift
- **Complexity tiers**: `LOW` 1069, `MEDIUM` 172, `HIGH` 63, `VERY_HIGH` 30.
- **Assessment depth**: `deep` 174, `parsed` 627, `inventory` 533.
- **Production drift**: `none` 343, `unknown` 986, `prod_only` 3, `nonprod_only` 1, `definition_differs` 1.

## Lineage & Orchestration Summary
- **Edges by type**: `calls`=586, `contains`=224, `depends_on`=585, `reads`=1102, `schedules`=15, `writes`=423.
- **Calendar-sensitive orchestration jobs (5)**: `sql-agent:etl_job:wwi%20-%20calendar%20close%20verification`, `sql-agent:etl_job:wwi%20-%20finance%20close`, `sql-agent:etl_job:wwi%20-%20month%20end`, `ssis-legacy:package:wwi_orchestration.master_finance_close`, `ssis-legacy:package:wwi_orchestration.master_month_end`.
- See `reports/prod-pack-reconciliation.md`, `reports/migration-plan.md`, `reports/open-questions.md`, and `reports/domains/*.md` for details.

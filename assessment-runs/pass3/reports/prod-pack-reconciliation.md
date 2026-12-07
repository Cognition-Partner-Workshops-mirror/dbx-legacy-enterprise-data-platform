# Production Pack Reconciliation Report
- **Run ID**: `e1-wwi-pass3`
- **Plugin**: `estate-assess@0.3.0` (`aaebf475edd50dea3b22458dbe0ae6b1065002ac`)
- **Estate Input Revision**: `Cognition-Partner-Workshops-mirror/dbx-legacy-enterprise-data-platform@137c0c044ae9f19e3e29f16dabe02a7a863d2fce`
- **Target Reference Revision**: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration@92f6e39d4fcefc6a6b02eaf8464949a89e1382c6`
- **Inventory Status**: Provisional (`provisional: true`; SQL Server + Agent prod fixture reconciled, SSIS/SSAS/Power BI live prod services unavailable)

## 1. Receipt & Integrity Verification
- Received 19 files (`manifest.json` + 18 CSVs; 4 additional manifest entries marked `unavailable`).
- **Checksum & row-count verification**: **18/18 received files matched** manifest SHA-256 and row counts with **0 mismatches**.
- Fixture-only transport note: ODBC 18 encrypted loopback with self-signed cert and fixture setup login (confined to fixture per `assess-prod-pack`).

## 2. Deployed Object Drift (Production vs Non-Prod)
| System | Prod Objects | Non-Prod Objects | Hash Match (`none`) | Null Digest (`unknown`) | `definition_differs` | `prod_only` | `nonprod_only` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `sql-oltp` (`WideWorldImporters`) | 257 | 256 | 100 | 155 | 0 | 2 | 1 |
| `sql-dw` (`WideWorldImportersDW`) | 312 | 312 | 146 | 165 | 1 | 0 | 0 |
| `sql-staging` (`WideWorldImportersStaging`) | 260 | 260 | 97 | 163 | 0 | 0 | 0 |
| `sql-agent` (`WWI - %` partial) | 1 | 0 (12 static in Git) | 0 | 0 | 0 | 1 | 0 |

### Specific Drift Findings
- **`prod_only` (3 assets, staged in `inventory/assets.json` at `inventory` depth, `Undecided`, `Q-005`)**:
  - `sql-oltp:procedure:sales.usp_getorderactivitycount` (DDL unavailable in non-prod)
  - `sql-oltp:view:sales.vw_orderactivitysummary` (DDL unavailable in non-prod)
  - `sql-agent:etl_job:wwi%20-%20calendar%20close%20verification` (calendar-sensitive fixture job; 0 runs in partial unverified window is NOT proof of zero use)
- **`definition_differs` (1 asset)**: `sql-dw:procedure:integration.getlastetlcutofftime` (`prod` SHA `DB22D4AC8A9C...` vs `nonprod` SHA `6698E3B4A877...`).
- **`nonprod_only` (1 asset)**: `sql-oltp:procedure:website.searchforstockitemsbytags` (absent from complete prod `WideWorldImporters` catalog; marked `Undecided` pending `Q-005`).

## 3. Usage, Grants & Completeness Boundaries
- **Observed Query Store usage**: `completeness: partial`, `coverage_days = 0` (~3–4 hours across all 3 DBs). Per `assess-prod-pack`, all assets keep `usage_tier = unknown` and `executions = null` (never zero).
- **Synthetic usage files**: `prod_WideWorldImporters_normalized-usage-synthetic.csv` (450 rows) and `prod_WideWorldImportersDW_normalized-usage-synthetic.csv` (360 rows) are labeled `synthetic_fixture` and are **strictly excluded** from observed usage, usage ranking, and retirement decisions.
- **Grants**: `completeness: partial` — explicit user-object grants to database roles only (returns only `public`); does NOT prove other roles lack effective permissions.
- **Unavailable services**: `prod_ssis_history_90d.csv`, `prod_ssas_usage.csv`, `prod_powerbi_usage.csv`, and `prod_WideWorldImportersStaging_normalized-usage-synthetic.csv` are marked `unavailable`.
- **Retirement safety**: **0 assets** are recommended for `Retire`.

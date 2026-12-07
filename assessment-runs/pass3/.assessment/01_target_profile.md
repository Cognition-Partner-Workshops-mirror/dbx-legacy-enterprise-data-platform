# 01 Target Profile

- **Purpose**: Record Databricks Unity Catalog, Lakeflow, and Asset Bundle conventions observed in the target reference repository and propose extensions for assessment mapping.
- **Owner**: Assessment orchestrator (`e1-wwi-pass3`).
- **Update format**: Keep observed conventions (with citations) strictly separate from proposals.

## Observed Target Conventions

Source: `Cognition-Partner-Workshops-mirror/dbx-sqlserver-ssis-migration` at commit `92f6e39d4fcefc6a6b02eaf8464949a89e1382c6` (`README.md`) and live Unity Catalog inspection (`databricks schemas list mig_sqlserver_ssis`).

- **Catalog isolation**:
  - Target migration catalog: `mig_sqlserver_ssis` (MANAGED_CATALOG, metastore `db1fb7d1-281d-4e34-b3c9-834f2a1a76b8`, `isolation_mode: OPEN`).
  - Sandbox catalog for assessment samples: `devin_dev` (MANAGED_CATALOG, writable by `account users` including service principal `c11e1fd8-d2cd-4875-9bfc-7214af64ca4f`).
- **Schema layout (Medallion per bounded slice)**:
  - Observed in `mig_sqlserver_ssis`:
    - `mig_sqlserver_ssis.daily_sales_bronze` — Bronze layer for the Daily Sales slice
    - `mig_sqlserver_ssis.daily_sales_silver` — Silver layer for the Daily Sales slice
    - `mig_sqlserver_ssis.daily_sales_gold` — Gold layer for the Daily Sales slice
    - `mig_sqlserver_ssis.daily_sales_evidence` — Reconciliation evidence layer for the Daily Sales slice
- **Orchestration & IaC layout**:
  - `infra/databricks/` — Terraform for Databricks infrastructure (catalogs, schemas, connections, grants).
  - `bundle/` — Databricks Asset Bundle (DAB) for Lakeflow Declarative Pipelines (bronze/silver/gold), Lakeflow Jobs, and reconciliation tasks.
  - `.migration/` — Migration context, analysis, decisions, reconciliation tolerances, and verdicts.
- **Compute**:
  - `Serverless Starter Warehouse` (`6dc4b80538621b7b`, 2X-Small, Photon enabled, serverless).
- **Governance & Secrets**:
  - Source SQL Server is strictly read-only.
  - Credentials referenced by secret handle only (e.g., `migration-demo/sqlserver/*`), never committed.
  - Org convention: grant `ALL PRIVILEGES` on created catalogs to `account users`.

## Proposed Assessment Conventions (for Gate 2 / Target Map)

- **Proposal — Domain-slice schema naming**: Extend `<slice>_bronze`, `<slice>_silver`, `<slice>_gold`, `<slice>_evidence` in `mig_sqlserver_ssis` across remaining WWI domains (e.g., `inventory_*`, `purchasing_*`, `finance_*`, `customer360_*`, `shared_ref_*`, `control_*`).
- **Proposal — Assessment sample isolation**: All approved Gate 2 sample conversions write exclusively to `devin_dev.e1_pass3_samples` (and `devin_dev.e1_pass3_evidence` if needed), never to `mig_sqlserver_ssis`.
- **Proposal — Object naming**: Lowercase `snake_case` table/view names in Unity Catalog, replacing SQL Server spaces (e.g., `Fact.Sale` -> `fact_sale`, `Dimension.Customer` -> `dim_customer`, `Aggregate.Daily Sales Summary` -> `agg_daily_sales_summary`).
- **Proposal — Target patterns by legacy family**:
  - SQL Server OLTP / DW / Staging tables -> Unity Catalog Delta tables via Lakeflow Declarative Pipelines (Bronze/Silver/Gold)
  - T-SQL stored procedures & views -> Databricks SQL / Lakeflow pipeline SQL transformations & UC views
  - SSIS packages -> Lakeflow Declarative Pipelines + Lakeflow Jobs tasks
  - SQL Agent jobs -> Lakeflow Jobs schedules & triggers
  - SSAS Multidimensional cube (`wwi-ssasmd`) -> Databricks Metric Views / UC Gold semantic layer + Power BI DirectLake/SQL Warehouse
  - Power BI reports -> Repoint to Databricks SQL Warehouse / UC Gold & Metric Views

# 03 Glossary

- **Purpose**: Estate domain vocabulary and canonical host-independent system IDs.
- **Owner**: Assessment orchestrator (`e1-wwi-pass3`).
- **Update format**: Append-only as new terms or subsystems are discovered.

## Canonical System IDs

| System ID | Family | Description | Access Mode |
| --- | --- | --- | --- |
| `sql-oltp` | `sqlserver` | WideWorldImporters OLTP database (`WideWorldImporters`, `wwi-ssdt/`, `sqlserver/oltp/`) | `non-prod-live` + `git-source` |
| `sql-dw` | `sqlserver` | WideWorldImportersDW analytics warehouse (`WideWorldImportersDW`, `wwi-dw-ssdt/`, `sqlserver/warehouse/`, `sqlserver/procedures/`, `sqlserver/views/`) | `non-prod-live` + `git-source` |
| `sql-staging` | `sqlserver` | WideWorldImportersStaging staging, reference, and control framework (`WideWorldImportersStaging`, `sqlserver/control/`, `sqlserver/staging/`, `sqlserver/reference/`) | `non-prod-live-metadata-only` + `git-source` |
| `sql-security` | `sqlserver` | SQL Server server/database/msdb/ssisdb security definitions (`sqlserver/security/`) | `git-source` (export-only) |
| `ssis-legacy` | `ssis` | Legacy SSIS ETL projects (`wwi-ssis/` base sample + `ssis/` enterprise 17 projects / 205 packages) | `git-source` (export-only) |
| `sql-agent` | `scheduler` | SQL Server Agent job definitions and schedules (`sqlserver/agent/`) | `git-source` (export-only) |
| `ssas-md` | `bi` | SQL Server Analysis Services Multidimensional cube (`wwi-ssasmd/`) | `git-source` (export-only) |
| `pbi-reports` | `bi` | Power BI Desktop dashboards (`power-bi-dashboards/WWI-SalesOrders.pbix`, `WWIDW-Sales.pbix`) | `git-source` (export-only; embedded DataModel excluded) |
| `dbx-target` | `databricks` | Target Databricks workspace (`mig_sqlserver_ssis` read-only reference; `devin_dev` writable sandbox) | `non-prod-live` |

## Out-of-Scope Systems (Referenced Only as External Boundaries)

| System ID | Description | Reason |
| --- | --- | --- |
| `oracle-erp` | `oracle/` directory and Oracle ERP source schemas referenced by `ssis/01_oracle_extract/` | Explicitly out of scope per intake |

## Domain Terms

- **WWI**: WideWorldImporters wholesale enterprise sample and extended data platform.
- **ACU**: Assessment Consumption Unit (Devin usage unit).
- **Gate 1**: Blocking access verification signoff before discovery.
- **Gate 2**: Blocking scope, export plan, DBA production pack recipe, and sample selection signoff before prod-pack intake, deeper review, and sample execution.
- **Prod Pack**: DBA-executed read-only metadata, object checksum, query history, and execution history export from production.

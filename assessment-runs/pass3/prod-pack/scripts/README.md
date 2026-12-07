# Production Metadata Pack — DBA Execution Guide (`e1-wwi-pass3`)

Run these read-only scripts in **production** after Gate 2 approval. Never export row data, raw Query Store SQL literals, parameters, credentials, personal identifiers, or error payloads.

## Scripts Included

| Script | Target Databases | Output CSV(s) | Non-Prod Dry-Run Status |
| --- | --- | --- | --- |
| `01_export_objects_and_digests.sql` | `WideWorldImporters`, `WideWorldImportersDW`, `WideWorldImportersStaging` | `prod_<db>_objects.csv` | **PASS** on `e1-wwi-nonprod` (`e1_metadata_reader`); NULL preserved for non-module objects |
| `02_export_safe_stats.sql` | `WideWorldImporters`, `WideWorldImportersDW`, `WideWorldImportersStaging` | `prod_<db>_stats.csv` | **PASS** on `e1-wwi-nonprod` (`sys.partitions` + `sys.allocation_units`) |
| `03_export_grants.sql` | `WideWorldImporters`, `WideWorldImportersDW`, `WideWorldImportersStaging` | `prod_<db>_grants.csv` | **PASS** on `e1-wwi-nonprod` (excludes `is_ms_shipped=1`) |
| `04_export_query_store_usage_90d.sql` | `WideWorldImporters`, `WideWorldImportersDW`, `WideWorldImportersStaging` | `prod_<db>_querystore_status.csv`, `prod_<db>_querystore_usage_90d.csv` | **Not runnable under `e1_metadata_reader`** (`Msg 262: VIEW DATABASE PERFORMANCE STATE` required; DBA runs in prod) |
| `05_export_agent_and_ssis_history_90d.sql` | `msdb` (+ `SSISDB` if present) | `prod_agent_history_90d.csv`, `prod_ssis_history_90d.csv` | **Not runnable on Linux non-prod** (no live SQL Agent / SSISDB; DBA runs in prod) |

## Manifest Requirements

Include a `manifest.json` or `manifest.md` listing for every returned file:
- File name, logical system (`sql-oltp`, `sql-dw`, `sql-staging`, `sql-agent`, `ssis-legacy`), environment (`prod`), UTC capture window (`start_utc` / `end_utc`), completeness (`complete` / `partial` / `unavailable`), exclusions or permission limits, row count, and exact file `SHA-256` digest.
- Also confirm whether SSAS (`wwi-ssasmd`) or Power BI (`power-bi-dashboards`) usage exports exist separately, or mark them unavailable.

## Safety & Delivery

- Review all outputs before sending; strip any literals, PII, or credentials.
- Send outputs back as attachments in this session; Devin will verify SHA-256 checksums and stage them under `assessment-runs/pass3/prod-pack/received/`.

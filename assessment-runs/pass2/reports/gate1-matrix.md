# Gate 1 access evidence

Run `e1-wwi-pass2`; scope and pins: [estate manifest](../estate.yaml) and [context](../.assessment/00_context.md). This matrix tests the intended read routes, not full metadata coverage or production parity. Probe owner: assessment operator. Access fixes and scope changes: technical owner (Mason Batchelor); workspace grant fixes, if any: Databricks administrator via the technical owner.

| System | Operation and expected evidence | Environment | Required | Result | UTC and evidence / fix |
| --- | --- | --- | --- | --- | --- |
| wwi-oltp | Confirm reader identity, metadata access and GetOrderUpdates definition | Non-prod | Yes | Pass | 2026-12-07T05:15:16Z; [SQL evidence](#sql-server-probes) |
| wwi-oltp | Compile zero-row SELECT on Sales.Orders | Non-prod | Yes | Pass | 2026-12-07T05:15:16Z; [SQL evidence](#sql-server-probes) |
| wwi-oltp | Read Sales.Orders constraint metadata | Non-prod | Yes | Pass | 2026-12-07T05:15:16Z; 14 visible constraints |
| wwi-oltp | Read dependencies for the GetOrderUpdates anchor | Non-prod | Yes | Pass | 2026-12-07T05:15:16Z; narrow reader route: 24 rows |
| wwi-dw | Confirm reader identity, metadata access and reporting view definition | Non-prod | Yes | Pass | 2026-12-07T05:15:16Z; [SQL evidence](#sql-server-probes) |
| wwi-dw | Compile zero-row SELECT on Fact.Sale | Non-prod | Yes | Pass | 2026-12-07T05:15:16Z; [SQL evidence](#sql-server-probes) |
| wwi-dw | Read Fact.Sale constraint metadata | Non-prod | Yes | Pass | 2026-12-07T05:15:16Z; 8 visible constraints |
| wwi-dw | Read dependencies for the DailySalesTrend anchor | Non-prod | Yes | Pass | 2026-12-07T05:15:16Z; narrow reader route: 28 rows |
| wwi-dw | Confirm that reader cannot update Fact.Sale or create tables | Non-prod | Yes | Pass | 2026-12-07T05:15:25Z; permission flags `1 1 0 0`, no write attempted |
| wwi-staging | Confirm reader identity, metadata access and CleanString definition | Non-prod | Yes | Pass | 2026-12-07T05:15:17Z; [SQL evidence](#sql-server-probes); table data is not granted |
| wwi-staging | Read dependencies for the CleanString anchor | Non-prod | Yes | Pass | 2026-12-07T05:15:17Z; narrow reader route returned 0 rows for the anchor |
| wwi-oltp, wwi-dw, wwi-staging | Bulk SQL dependency view for an anchor | Non-prod | No | Fail | 2026-12-07T05:15:16Z–05:15:17Z; SQL error 229, SELECT permission denied. Used narrower approved metadata check, not full bulk visibility. |
| wwi-oltp | Open the pinned SSDT project manifest | Export-only | Yes | Pass | 2026-12-07T05:12:34Z; [static evidence](#pinned-static-probes) |
| wwi-dw | Open the pinned SSDT project manifest | Export-only | Yes | Pass | 2026-12-07T05:12:34Z; [static evidence](#pinned-static-probes) |
| wwi-ssis | Parse reference project and executable package | Export-only | Yes | Pass | 2026-12-07T05:12:34Z; [static evidence](#pinned-static-probes) |
| wwi-ssis | Parse custom project and executable package | Export-only | Yes | Pass | 2026-12-07T05:12:34Z; [static evidence](#pinned-static-probes) |
| wwi-ssis | Parse custom orchestration plan | Export-only | Yes | Pass | 2026-12-07T05:12:34Z; [static evidence](#pinned-static-probes) |
| wwi-ssis | List deployed packages, environment bindings and run history | No live service | No | Fail | Not probed (unavailable); file exports only. Request sanitized history in DBA pack if it exists. |
| wwi-agent | Read the Daily ETL job, steps and declared schedule linkage | Export-only | Yes | Pass | 2026-12-07T05:12:48Z; [static evidence](#pinned-static-probes). Earlier assertion assumed the wrong variant of the schedule API; checked the named schedule and attachment in the actual definition. |
| wwi-agent | Retrieve job execution history | Export-only | No | Fail | No live Windows proxy/scheduler history; job definitions alone do not prove execution. DBA evidence needed for history. |
| wwi-ssas | Parse project and native non-machine-specific cube definition | Export-only | Yes | Pass | 2026-12-07T05:12:34Z; [static evidence](#pinned-static-probes) |
| wwi-ssas | Retrieve deployed model/refresh and query history | No live service | No | Fail | No live endpoint; project/cube source only. |
| wwi-pbi | Confirm pinned report containers and parse Report/Layout | Export-only | Yes | Pass | 2026-12-07T05:12:59Z; [static evidence](#pinned-static-probes) |
| wwi-pbi | Access safe semantic model definition | Export-only | No | Fail | 2026-12-07T05:12:48Z; both archives contain an embedded DataModel; no separate safe model export supplied. Did not open DataModel. |
| wwi-pbi | Retrieve usage/refresh history | No live service | No | Fail | No live endpoint or usage export. |
| dbx-target | Verify target reference pin and documented names | Export-only | Yes | Pass | [Context and target profile](../.assessment/01_target_profile.md); no live target query or write. |
| dbx-sandbox | Identify configured CLI principal | Non-prod | Yes | Pass | 2026-12-07T05:11:05Z; [Databricks evidence](#databricks-probes) |
| dbx-sandbox | Read approved dev catalog and namespace metadata | Non-prod | Yes | Pass | 2026-12-07T05:12:34Z; [Databricks evidence](#databricks-probes) |
| dbx-sandbox | List available compute | Non-prod | Yes | Pass | [Databricks evidence](#databricks-probes); sole visible SQL warehouse is serverless. |
| dbx-sandbox | Inspect effective grants for sandbox writes (no DDL) | Non-prod | Yes | Pass | 2026-12-07T05:12:34Z; [Databricks evidence](#databricks-probes). No sample object created. |
| dbx-sandbox | Execute SELECT 1 and verify returned value | Non-prod | Yes | Pass | 2026-12-07T05:12:48Z; [Databricks evidence](#databricks-probes). The first API variant failed; stable endpoint succeeded. |
| dbx-sandbox | Verify non-prod SQL Server via Lakehouse Federation | Non-prod | No | Fail | Not probed: VM endpoint is loopback-only from outside the workspace. No approved route; select alternate verification at Gate 2. |
| wwi-prod-pack | Confirm only the DBA attachment delivery route is in scope | File delivery only | Yes | Pass | Owner intake authorizes delivery after Gate 2; no files received or production connection attempted. |

## SQL Server probes

Rerun [the reader probe](../.assessment/gate1-sql-reader-probe.sh) from the private shell. It ran with the in-container ODBC 18 `sqlcmd` client, issuing only read-only SQL as `e1_metadata_reader`, never as the bootstrap administrator. All three databases matched the expected identity and `VIEW DEFINITION` returned 1. SQL Server reported `16.0.4315.2`. The first pre-connection attempt did not have the reader environment variable; the customer bootstrap retry restored access without broadening the grants.

| Exact anchor | Object type | Definition SHA-256 | Narrow dependency metadata |
| --- | --- | --- | --- |
| `WideWorldImporters.Integration.GetOrderUpdates` | Procedure (`P`) | `3DAA35BDE81192E153215762DF612740F309AE8891A3C9F6731FC3039078EAAC` | 24 rows |
| `WideWorldImportersDW.Report.vw_DailySalesTrend` | View (`V`) | `61858EB27335FACA09D59C68CCCCC29DA0892B12518E271D22A50B2189E26869` | 28 rows |
| `WideWorldImportersStaging.stg.ufn_CleanString` | Scalar function (`FN`) | `18479215CAD08E8EFF32F9E5E1F4814A55C85C2CBF16C0591CEF00E80C241182` | 0 rows |

All three bulk checks returned message 229: `The SELECT permission was denied on the object 'sql_expression_dependencies', database 'mssqlsystemresource', schema 'sys'.` The approved `sys.dm_sql_referenced_entities` fallback checked only the named objects. The zero-row `TOP (0)` queries compiled for `Sales.Orders` and `Fact.Sale`. The attached customer permission/aggregate probe on the refreshed fixture separately returned `meta sample_read sample_write create_table = 1 1 0 0` and `SELECT COUNT_BIG(*) FROM Fact.Sale` returned 228265.

## Pinned static probes

Each file was compared byte-for-byte to `git show 137c0c044ae9f19e3e29f16dabe02a7a863d2fce:<path>`. XML was parsed with Python ElementTree, and the SSIS plan was parsed as a JSON mapping. Agent SQL was checked for job, step, schedule creation and job schedule attachment declarations. PBIX ZIP members were listed; only `Report/Layout` was read, as UTF-16LE JSON, and it parsed to one section in each file. No report layout payload, raw row, connection properties or embedded model content was retained.

| Pinned path | Safe result | SHA-256 |
| --- | --- | --- |
| `wwi-ssdt/wwi-ssdt/WideWorldImporters.sqlproj` | Project | `02f4e2a7d0afbd038bb99ba0d4d9e82c07c940c14f25aeeb78f841dafd33c8c0` |
| `wwi-dw-ssdt/wwi-dw-ssdt/WideWorldImportersDW.sqlproj` | Project | `1a2a40e8fae0665db1e6d9412926a55b6df79706981eadbb59ef94ec1049db66` |
| `wwi-ssis/wwi-ssis/Daily ETL.dtproj` | Project | `8c25a1943167def401be8ebe805afb227c5dea547befe73c75bee3d13061bb10` |
| `wwi-ssis/wwi-ssis/DailyETLMain.dtsx` | Executable | `4d0512396698483f0d1f750e710582d5f8916e4e81b1d01d476ce0ee3851f039` |
| `ssis/00_orchestration/WWI_Orchestration.dtproj` | Project | `2bb052494c03511189d330ea0ff4d5f9161fc2b483088bd14883cb2fbd55936e` |
| `ssis/00_orchestration/Master_Daily_ETL.dtsx` | Executable | `321bb80e5cd65489dee118962cc7d798e4983aafae56c327c3a6b54718f24cba` |
| `ssis/orchestration-plan.json` | JSON object | `20eebcb2479963685bd47d840665fe6a0c2a460e1a65ed7ecc9bd6f254a84666` |
| `sqlserver/agent/10_job_WWI_Daily_ETL.sql` | `sp_add_job`, `sp_add_jobstep`, `sp_add_schedule`, `sp_attach_schedule` | `4420dff61c061b77ea34b545ecb876804a45b283fdff27f3d3dee297be7d8f42` |
| `wwi-ssasmd/wwi-ssasmd/WideWorldImportersMultidimensionalCube.dwproj` | Project | `ca053c71e3b74a842578cc80909203d50b632538ed5b32433c545fad3b290f84` |
| `wwi-ssasmd/wwi-ssasmd/Wide World Importers.cube` | Cube | `0132c51652a957ca0e3705347216a78cfb86be2bb4188b6aefd4a54fc84a0a29` |
| `power-bi-dashboards/WWI-SalesOrders.pbix` | Layout parsed, 1 section; DataModel present, unopened | `088140f45c2948246adbf8389f43c941e0b20bd4e22e35c40de8c1bf7aa33636` |
| `power-bi-dashboards/WWIDW-Sales.pbix` | Layout parsed, 1 section; DataModel present, unopened | `18b406c7392f6e747097b0660a3acaf29f9acf7b513608cdffdb415e6279742d` |

## Databricks probes

| CLI operation | Safe result |
| --- | --- |
| `databricks current-user me` | Display name Devin, configured active principal; principal identifier `c11e1fd8-d2cd-4875-9bfc-7214af64ca4f`; `users` and `account users` membership. |
| `databricks catalogs get devin_dev`; `databricks schemas list devin_dev` (filtered) | `MANAGED_CATALOG`; `default` and `information_schema` visible; no matching proposed run schema returned. |
| `databricks warehouses list` | Returned only `Serverless Starter Warehouse` (`6dc4b80538621b7b`), initially stopped. |
| `databricks grants get-effective catalog devin_dev --principal <configured-principal>`; same for `account users` | Effective assignment `account users: ALL_PRIVILEGES`; catalog grants support proposed schema creation, not tested through DDL. |
| `databricks statement-execution-v2 execute-statement <warehouse> 'SELECT 1 AS gate1_probe' --catalog devin_dev --schema default` | Failed: `Error: The warehouse type is not supported by this API.` |
| `databricks api post /api/2.0/sql/statements --json <constant-query-and-approved-warehouse>` | Statement `01f1f1fc-d89b-1adc-a36b-8c019514968e` returned `SUCCEEDED`, data `[["1"]]`. No writes. |

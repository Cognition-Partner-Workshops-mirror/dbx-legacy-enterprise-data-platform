# Gate 1 SQL Server non-prod evidence

Dedicated e1_metadata_reader used host ODBC Driver 18 on TCP loopback, not the bootstrap Docker admin path. The password was read from the private shell environment, not a file or command-line argument. Reproduce with `probe_sql.py` and pyodbc in that shell. All databases reported SQL Server 16.0.4315.2; no table rows or module text were output.

## First attempt, 2026-12-07T04:29:01Z (exit 1)

- OLTP: reader and DB matched; VIEW DEFINITION=1. Sales.Orders visible=1, 10 FKs. Initial etl.usp_StartBatch definition=0; stock deployment log identifies Returns.usp_AuthorizeReturn as a deployed OLTP module instead.
- DW: reader and DB matched; VIEW DEFINITION=1. Fact.Sale visible=1, 7 FKs. etl.usp_StartBatch definition=1.
- Sales.Orders and Fact.Sale: SELECT=1, UPDATE=0, CREATE TABLE=0; TOP (0) succeeded with no rows.
- Staging: reader and DB matched; VIEW DEFINITION=1. Dependency probe stopped on ODBC SQLSTATE 42000 before anchor/definition results were printed.

## Targeted retry, 2026-12-07T04:29:46Z (exit 0)

`python probe_sql.py sql-wwi-oltp:definition sql-wwi-dw:dependencies sql-wwi-staging`

- OLTP: Returns.usp_AuthorizeReturn definition=1.
- DW: sys.sql_expression_dependencies SELECT denied (229); sys.dm_sql_referenced_entities returned 12 dependency metadata rows for etl.usp_StartBatch.
- Staging: identity unchanged; stg.vw_OrderLineReadyForFact visible=1 and definition=1. sys.sql_expression_dependencies SELECT denied (229); sys.dm_sql_referenced_entities returned 42 dependency metadata rows for the anchor view.
- No grants changed. Targeted dependency visibility is demonstrated; bulk catalog visibility is not.

## Post-approval OLTP dependency addendum

2026-12-07T04:34:55Z (execution host): `python probe_sql.py sql-wwi-oltp:dependencies` under the same dedicated reader. The bulk `sys.sql_expression_dependencies` SELECT was denied (229); `sys.dm_sql_referenced_entities` returned 29 metadata rows for `Returns.usp_AuthorizeReturn`. No grant or Gate 1 approval scope changed.

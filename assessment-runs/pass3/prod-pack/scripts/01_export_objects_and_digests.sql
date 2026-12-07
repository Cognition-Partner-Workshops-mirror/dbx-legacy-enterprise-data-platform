-- 01_export_objects_and_digests.sql
-- Read-only DBA production pack script: deployed objects + SHA2_256 module digests
-- Run separately in each in-scope production database:
--   WideWorldImporters (sql-oltp)
--   WideWorldImportersDW (sql-dw)
--   WideWorldImportersStaging (sql-staging)
-- Export each result set as UTF-8 CSV (preserve NULL as empty/NULL; do NOT hash empty string).

SET NOCOUNT ON;

SELECT
    DB_NAME() AS database_name,
    s.name AS schema_name,
    o.name AS object_name,
    RTRIM(o.type) AS type_code,
    o.type_desc AS kind,
    CONVERT(char(64), HASHBYTES('SHA2_256', m.definition), 2) AS module_sha256,
    CONVERT(varchar(30), o.create_date, 126) AS create_date_utc,
    CONVERT(varchar(30), o.modify_date, 126) AS modify_date_utc
FROM sys.objects AS o
JOIN sys.schemas AS s ON s.schema_id = o.schema_id
LEFT JOIN sys.sql_modules AS m ON m.object_id = o.object_id
WHERE o.is_ms_shipped = 0
  AND o.type IN ('U','V','P','PC','FN','IF','TF','FS','FT','SN','SO','ET','TR')
ORDER BY s.name, o.name, o.type_desc;

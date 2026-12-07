-- E1 DBA collection: run once per approved SQL database via collect.py.
-- SQL Server 2022. No table rows, module definitions or raw query text.
SET NOCOUNT ON;

IF SESSION_CONTEXT(N'e1_expected_database') IS NULL
   OR DB_NAME() <> CONVERT(sysname, SESSION_CONTEXT(N'e1_expected_database'))
   OR DB_ID() <= 4
    THROW 51000, 'Select an owner-approved WWI database first.', 1;

SELECT DB_NAME() AS database_name, CONVERT(nvarchar(32), SERVERPROPERTY('ProductVersion')) AS product_version,
       compatibility_level, SYSUTCDATETIME() AS capture_utc, is_query_store_on AS query_store_enabled
FROM sys.databases
WHERE database_id = DB_ID();

SELECT s.name AS schema_name, o.name AS name, o.type AS type, o.type_desc AS type_description,
       CONVERT(char(64), HASHBYTES('SHA2_256', m.definition), 2) AS module_sha256
FROM sys.objects AS o
JOIN sys.schemas AS s ON s.schema_id = o.schema_id
LEFT JOIN sys.sql_modules AS m ON m.object_id = o.object_id
WHERE o.is_ms_shipped = 0
  AND o.type IN ('U','V','P','PC','FN','IF','TF','FS','FT','SN','SO','ET','TR')
ORDER BY s.name, o.name, o.type;

SELECT s.name AS schema_name, o.name AS name,
       SUM(CASE WHEN ps.index_id IN (0,1) THEN ps.row_count ELSE 0 END) AS estimated_rows,
       SUM(ps.reserved_page_count) * CAST(8192 AS bigint) AS reserved_bytes,
       SUM(CASE WHEN ps.index_id IN (0,1) THEN 1 ELSE 0 END) AS partition_count
FROM sys.dm_db_partition_stats AS ps
JOIN sys.objects AS o ON o.object_id = ps.object_id
JOIN sys.schemas AS s ON s.schema_id = o.schema_id
WHERE o.is_ms_shipped = 0 AND o.type = 'U'
GROUP BY s.name, o.name
ORDER BY s.name, o.name;

SELECT s.name AS schema_name, o.name AS name, i.name AS index_name, i.type_desc, i.is_primary_key, i.is_unique,
       c.name AS column_name, ic.key_ordinal, ic.partition_ordinal
FROM sys.indexes AS i
JOIN sys.objects AS o ON i.object_id = o.object_id
JOIN sys.schemas AS s ON o.schema_id = s.schema_id
JOIN sys.index_columns AS ic ON i.object_id = ic.object_id AND i.index_id = ic.index_id
JOIN sys.columns AS c ON c.object_id = ic.object_id AND c.column_id = ic.column_id
WHERE o.is_ms_shipped = 0 AND o.type = 'U' AND i.is_hypothetical = 0
ORDER BY s.name, o.name, i.name, ic.index_column_id;

SELECT p.name AS role_name, g.class_desc, g.permission_name, g.state_desc,
       CASE WHEN g.class = 1 THEN OBJECT_SCHEMA_NAME(g.major_id)
            WHEN g.class = 3 THEN SCHEMA_NAME(g.major_id) END AS schema_name,
       CASE WHEN g.class = 1 THEN OBJECT_NAME(g.major_id) END AS name, g.minor_id
FROM sys.database_permissions AS g
JOIN sys.database_principals AS p ON p.principal_id = g.grantee_principal_id
WHERE p.type = 'R' AND g.class IN (0,1,3)
ORDER BY p.name, g.class, g.major_id, g.minor_id, g.permission_name;

SELECT actual_state_desc, query_capture_mode_desc, stale_query_threshold_days, interval_length_minutes,
       (SELECT CONVERT(varchar(40), MIN(start_time) AT TIME ZONE 'UTC', 127)
        FROM sys.query_store_runtime_stats_interval) AS first_interval_utc,
       (SELECT CONVERT(varchar(40), MAX(end_time) AT TIME ZONE 'UTC', 127)
        FROM sys.query_store_runtime_stats_interval) AS last_interval_utc
FROM sys.database_query_store_options;

DECLARE @window_end_utc datetimeoffset(0) = TODATETIMEOFFSET(SYSUTCDATETIME(), '+00:00');
DECLARE @window_start_utc datetimeoffset(0) = DATEADD(DAY, -90, @window_end_utc);

-- Query Store reports statement executions, not full procedure invocations.
SELECT q.query_id, SCHEMA_NAME(o.schema_id) AS module_schema, o.name AS module_name,
       CONVERT(varchar(40), i.start_time AT TIME ZONE 'UTC', 127) AS interval_start_utc,
       CONVERT(varchar(40), i.end_time AT TIME ZONE 'UTC', 127) AS interval_end_utc, r.execution_type_desc,
       SUM(r.count_executions) AS executions,
       CAST(SUM(r.avg_duration * r.count_executions) / 1000.0 AS decimal(38,3)) AS total_duration_ms
FROM sys.query_store_runtime_stats AS r
JOIN sys.query_store_runtime_stats_interval AS i ON i.runtime_stats_interval_id = r.runtime_stats_interval_id
JOIN sys.query_store_plan AS p ON p.plan_id = r.plan_id
JOIN sys.query_store_query AS q ON q.query_id = p.query_id
LEFT JOIN sys.objects AS o ON o.object_id = q.object_id
WHERE i.start_time >= @window_start_utc AND i.end_time <= @window_end_utc
GROUP BY q.query_id, o.schema_id, o.name, i.start_time, i.end_time, r.execution_type_desc
ORDER BY q.query_id, i.start_time, r.execution_type_desc;

SELECT SCHEMA_NAME(o.schema_id) AS module_schema, o.name AS module_name,
       CONVERT(varchar(40), i.start_time AT TIME ZONE 'UTC', 127) AS interval_start_utc,
       CONVERT(varchar(40), i.end_time AT TIME ZONE 'UTC', 127) AS interval_end_utc, r.execution_type_desc,
       COUNT(DISTINCT q.query_id) AS observed_statement_queries,
       SUM(r.count_executions) AS statement_executions,
       CAST(SUM(r.avg_duration * r.count_executions) / 1000.0 AS decimal(38,3)) AS total_statement_duration_ms
FROM sys.query_store_runtime_stats AS r
JOIN sys.query_store_runtime_stats_interval AS i ON i.runtime_stats_interval_id = r.runtime_stats_interval_id
JOIN sys.query_store_plan AS p ON p.plan_id = r.plan_id
JOIN sys.query_store_query AS q ON q.query_id = p.query_id
JOIN sys.objects AS o ON o.object_id = q.object_id
WHERE i.start_time >= @window_start_utc AND i.end_time <= @window_end_utc
  AND o.is_ms_shipped = 0 AND o.type IN ('P','PC')
GROUP BY o.schema_id, o.name, i.start_time, i.end_time, r.execution_type_desc
ORDER BY module_schema, module_name, i.start_time, r.execution_type_desc;

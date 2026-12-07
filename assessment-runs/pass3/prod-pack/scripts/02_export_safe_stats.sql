-- 02_export_safe_stats.sql
-- Read-only DBA production pack script: safe table row counts & reserved bytes (NO row data / NO histograms)
-- Run separately in WideWorldImporters, WideWorldImportersDW, WideWorldImportersStaging.
-- Note: Uses sys.partitions + sys.allocation_units (works with VIEW DEFINITION without requiring VIEW DATABASE PERFORMANCE STATE).

SET NOCOUNT ON;

SELECT
    DB_NAME() AS database_name,
    s.name AS schema_name,
    o.name AS object_name,
    SUM(CASE WHEN p.index_id IN (0, 1) THEN p.rows ELSE 0 END) AS estimated_rows,
    SUM(au.total_pages) * CAST(8192 AS bigint) AS reserved_bytes,
    CONVERT(varchar(30), SYSUTCDATETIME(), 126) + 'Z' AS captured_at_utc
FROM sys.objects AS o
JOIN sys.schemas AS s ON s.schema_id = o.schema_id
JOIN sys.partitions AS p ON p.object_id = o.object_id
JOIN sys.allocation_units AS au ON au.container_id = p.partition_id
WHERE o.is_ms_shipped = 0
  AND o.type = 'U'
GROUP BY s.name, o.name
ORDER BY s.name, o.name;

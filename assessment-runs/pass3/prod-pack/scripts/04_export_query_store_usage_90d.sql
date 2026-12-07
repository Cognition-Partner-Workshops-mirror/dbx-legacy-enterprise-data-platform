-- 04_export_query_store_usage_90d.sql
-- Read-only DBA production pack script: 90-day Query Store aggregate usage (NO raw SQL literals or parameters!)
-- Run separately in WideWorldImporters, WideWorldImportersDW, WideWorldImportersStaging (when Query Store is enabled).
-- Only emits object-linked aggregates and query_hash digests; never exports query_sql_text.

SET NOCOUNT ON;

-- Result set 1: Query Store capture status & actual retention coverage
SELECT
    DB_NAME() AS database_name,
    actual_state_desc,
    desired_state_desc,
    stale_query_threshold_days,
    (SELECT MIN(start_time) FROM sys.query_store_runtime_stats_interval) AS earliest_interval_utc,
    (SELECT MAX(end_time) FROM sys.query_store_runtime_stats_interval) AS latest_interval_utc,
    DATEDIFF(day,
        (SELECT MIN(start_time) FROM sys.query_store_runtime_stats_interval),
        (SELECT MAX(end_time) FROM sys.query_store_runtime_stats_interval)) AS coverage_days
FROM sys.database_query_store_options;

-- Result set 2: Safe object-level & template-hash execution aggregates (last 90 days)
SELECT
    DB_NAME() AS database_name,
    OBJECT_SCHEMA_NAME(q.object_id) AS schema_name,
    OBJECT_NAME(q.object_id) AS object_name,
    CONVERT(varchar(66), q.query_hash, 1) AS query_template_hash,
    SUM(rs.count_executions) AS executions_90d,
    CAST(AVG(rs.avg_duration) / 1000.0 AS decimal(18,2)) AS avg_duration_ms,
    CAST(MAX(rs.max_duration) / 1000.0 AS decimal(18,2)) AS max_duration_ms,
    CONVERT(varchar(30), MIN(rsi.start_time), 126) AS first_seen_utc,
    CONVERT(varchar(30), MAX(rsi.end_time), 126) AS last_seen_utc
FROM sys.query_store_query AS q
JOIN sys.query_store_plan AS p ON p.query_id = q.query_id
JOIN sys.query_store_runtime_stats AS rs ON rs.plan_id = p.plan_id
JOIN sys.query_store_runtime_stats_interval AS rsi ON rsi.runtime_stats_interval_id = rs.runtime_stats_interval_id
WHERE rsi.start_time >= DATEADD(day, -90, SYSUTCDATETIME())
GROUP BY q.object_id, q.query_hash
ORDER BY executions_90d DESC, schema_name, object_name;

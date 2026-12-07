/* DBA only, after Gate 2. Production-side intermediate; DO NOT ATTACH this
   query-ID rollup by itself or any raw Query Store SQL. Inside the controlled
   environment join query_id to approved normalized templates as described in
   README.md, then remove query IDs and review the final normalized-usage CSV. */
SET NOCOUNT ON;
IF DB_NAME() NOT IN (N'WideWorldImporters', N'WideWorldImportersDW',
                     N'WideWorldImportersStaging', N'WideWorldImporters_Staging')
    THROW 50000, 'Not an approved WWI catalog; stop and confirm the alias.', 1;
DECLARE @through datetimeoffset = TODATETIMEOFFSET(CONVERT(datetime2, CONVERT(date, SYSUTCDATETIME())), '+00:00');
DECLARE @from datetimeoffset = DATEADD(day,-90,@through);

SELECT actual_state_desc, query_capture_mode_desc, stale_query_threshold_days
FROM sys.database_query_store_options;

SELECT p.query_id,CAST(i.start_time AT TIME ZONE 'UTC' AS date) AS utc_day,rs.execution_type_desc,
       SUM(CONVERT(bigint,rs.count_executions)) AS execution_count,
       SUM(CONVERT(float,rs.avg_duration)*rs.count_executions) AS total_duration_us,
       MIN(rs.first_execution_time AT TIME ZONE 'UTC') AS first_execution_utc,
       MAX(rs.last_execution_time AT TIME ZONE 'UTC') AS last_execution_utc
FROM sys.query_store_runtime_stats AS rs
JOIN sys.query_store_runtime_stats_interval AS i ON i.runtime_stats_interval_id=rs.runtime_stats_interval_id
JOIN sys.query_store_plan AS p ON p.plan_id=rs.plan_id
WHERE i.start_time>=@from AND i.end_time<=@through
GROUP BY p.query_id,CAST(i.start_time AT TIME ZONE 'UTC' AS date),rs.execution_type_desc
ORDER BY utc_day,p.query_id,rs.execution_type_desc;

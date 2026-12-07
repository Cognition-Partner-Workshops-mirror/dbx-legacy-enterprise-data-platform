-- 05_export_agent_and_ssis_history_90d.sql
-- Read-only DBA production pack script: 90-day SQL Agent (msdb) & SSISDB execution aggregates
-- Excludes job commands, connection parameters, and error message payloads.

SET NOCOUNT ON;

-- Result set 1: SQL Agent job run aggregates (msdb, last 90 days)
SELECT
    j.name AS job_name,
    COUNT(*) AS total_runs_90d,
    SUM(CASE WHEN h.run_status = 1 THEN 1 ELSE 0 END) AS succeeded_runs_90d,
    SUM(CASE WHEN h.run_status = 0 THEN 1 ELSE 0 END) AS failed_runs_90d,
    MAX(h.run_date) AS last_run_yyyymmdd,
    AVG((h.run_duration / 10000) * 3600 + ((h.run_duration % 10000) / 100) * 60 + (h.run_duration % 100)) AS avg_duration_sec,
    MAX((h.run_duration / 10000) * 3600 + ((h.run_duration % 10000) / 100) * 60 + (h.run_duration % 100)) AS max_duration_sec
FROM msdb.dbo.sysjobs AS j
LEFT JOIN msdb.dbo.sysjobhistory AS h
    ON h.job_id = j.job_id
   AND h.step_id = 0
   AND h.run_date >= CONVERT(int, CONVERT(char(8), DATEADD(day, -90, SYSUTCDATETIME()), 112))
GROUP BY j.name
ORDER BY j.name;

-- Result set 2: SSISDB package execution aggregates (run only if SSISDB exists)
IF DB_ID('SSISDB') IS NOT NULL
BEGIN
    SELECT
        folder_name,
        project_name,
        package_name,
        COUNT(*) AS total_runs_90d,
        SUM(CASE WHEN status = 7 THEN 1 ELSE 0 END) AS succeeded_runs_90d,
        SUM(CASE WHEN status = 4 THEN 1 ELSE 0 END) AS failed_runs_90d,
        CONVERT(varchar(30), MAX(start_time), 126) AS last_run_utc,
        AVG(DATEDIFF(second, start_time, end_time)) AS avg_duration_sec
    FROM SSISDB.catalog.executions
    WHERE start_time >= DATEADD(day, -90, SYSUTCDATETIME())
    GROUP BY folder_name, project_name, package_name
    ORDER BY folder_name, project_name, package_name;
END;

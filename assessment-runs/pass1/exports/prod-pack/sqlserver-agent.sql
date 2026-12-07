-- E1 DBA collection via collect.py, in the approved msdb.
-- Only approved job metadata and aggregate completed job history.
SET NOCOUNT ON;

DECLARE @source_windows_timezone sysname = CONVERT(sysname, SESSION_CONTEXT(N'e1_agent_timezone'));
DECLARE @job_pattern nvarchar(128) = CONVERT(nvarchar(128), SESSION_CONTEXT(N'e1_job_pattern'));
IF DB_NAME() <> N'msdb'
    THROW 51000, 'Select the approved instance msdb database first.', 1;
IF @source_windows_timezone IS NULL OR NOT EXISTS (
    SELECT 1 FROM sys.time_zone_info WHERE name = @source_windows_timezone
)
    THROW 51001, 'Set the approved Windows source timezone before collecting.', 1;
IF @job_pattern IS NULL OR @job_pattern = ''
    THROW 51002, 'Set a DBA-reviewed WWI Agent scope LIKE pattern.', 1;

DECLARE @window_end_utc datetime2(0) = SYSUTCDATETIME();
DECLARE @window_start_utc datetime2(0) = DATEADD(DAY, -90, @window_end_utc);

SELECT j.name AS job_name, j.job_id, j.enabled, s.name AS schedule_name, s.freq_type, s.freq_interval,
       s.freq_subday_type, s.freq_subday_interval, s.freq_relative_interval, s.freq_recurrence_factor,
       s.active_start_date, s.active_start_time, @source_windows_timezone AS source_timezone
FROM dbo.sysjobs AS j
LEFT JOIN dbo.sysjobschedules AS js ON js.job_id = j.job_id
LEFT JOIN dbo.sysschedules AS s ON s.schedule_id = js.schedule_id
WHERE j.name LIKE @job_pattern
ORDER BY j.name, s.name;

WITH completed AS (
    SELECT j.name AS job_name, j.job_id, h.run_status,
           CONVERT(datetime2(0), (dbo.agent_datetime(h.run_date, h.run_time)
               AT TIME ZONE @source_windows_timezone) AT TIME ZONE 'UTC') AS run_start_utc,
           CAST(h.run_duration / 10000 AS bigint) * 3600
               + (h.run_duration / 100 % 100) * 60 + h.run_duration % 100 AS duration_seconds
    FROM dbo.sysjobhistory AS h
    JOIN dbo.sysjobs AS j ON j.job_id = h.job_id
    WHERE j.name LIKE @job_pattern AND h.step_id = 0 AND h.run_date > 0 AND h.run_status IN (0,1,3)
)
SELECT job_name, job_id, @window_start_utc AS window_start_utc, @window_end_utc AS window_end_utc,
       COUNT_BIG(*) AS runs, SUM(CAST(CASE WHEN run_status=0 THEN 1 ELSE 0 END AS bigint)) AS failures,
       MAX(run_start_utc) AS last_run_utc, SUM(duration_seconds) AS total_duration_seconds
FROM completed
WHERE run_start_utc >= @window_start_utc AND run_start_utc < @window_end_utc
GROUP BY job_name, job_id
ORDER BY job_name;
